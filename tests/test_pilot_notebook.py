"""Portable notebook acceptance gates and retained diagnostics, without models."""
from contextlib import redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import zipfile

from scripts import notebook_support
from scripts.notebook_support import (
    NotebookState, model_settings, package_results, run_logged,
    validate_control_audit, validate_software_report, verify_export,
)


class NotebookSupportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-notebook-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve() / "export"
        self.root.mkdir()
        self.put("scripts/fixture.py", "# Portable source fixture\n")
        self.manifest = {
            "schema_version": "sarj-portable-export-v1",
            "full_pilot_data_ready": True,
            "files": {"scripts/fixture.py": self.digest(self.root / "scripts/fixture.py")},
        }
        self.save_manifest()

    def put(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not isinstance(value, str):
            value = json.dumps(value)
        path.write_text(value, encoding="utf-8")
        return path

    @staticmethod
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def save_manifest(self):
        self.put("PORTABLE_EXPORT.json", self.manifest)

    def ready_state(self):
        state = NotebookState(self.root)
        for name in ("readiness", "software", "controls"):
            evidence = self.put(f"runs/notebook/{name}.json", {"fixture": name, "passed": True})
            state.mark(name, [evidence])
        return state

    def test_valid_export_rejects_missing_or_changed_source(self):
        expected = self.digest(self.root / "PORTABLE_EXPORT.json")
        self.assertEqual(verify_export(self.root), expected)
        source = self.root / "scripts/fixture.py"
        source.write_text("# changed\n")
        with self.assertRaisesRegex(RuntimeError, "missing or changed"):
            verify_export(self.root)
        source.unlink()
        with self.assertRaisesRegex(RuntimeError, "missing or changed"):
            verify_export(self.root)

    def test_incomplete_export_cannot_be_accepted_as_full_pilot(self):
        self.manifest["full_pilot_data_ready"] = False
        self.save_manifest()
        with self.assertRaisesRegex(RuntimeError, "complete prepared"):
            NotebookState(self.root)

    def test_manifest_paths_cannot_escape_or_use_ambiguous_components(self):
        outside = self.root.parent / "outside.py"
        outside.write_text("outside")
        for ref in ("../outside.py", str(outside), "scripts/../scripts/fixture.py",
                    "scripts//fixture.py", "./scripts/fixture.py", "scripts\\fixture.py", ""):
            with self.subTest(path=ref):
                self.manifest["files"] = {ref: self.digest(outside)}
                self.save_manifest()
                with self.assertRaises((RuntimeError, ValueError)):
                    verify_export(self.root)

    def test_manifest_symlink_file_and_directory_are_rejected(self):
        target = self.root / "scripts/fixture.py"
        (self.root / "linked.py").symlink_to(target)
        (self.root / "linked-directory").symlink_to(self.root / "scripts", target_is_directory=True)
        for ref in ("linked.py", "linked-directory/fixture.py"):
            with self.subTest(path=ref):
                self.manifest["files"] = {ref: self.digest(target)}
                self.save_manifest()
                with self.assertRaises((RuntimeError, ValueError)):
                    verify_export(self.root)

    def test_successful_command_streams_and_retains_stdout_and_stderr(self):
        display = io.StringIO()
        with redirect_stdout(display):
            result = run_logged([sys.executable, "-c", "import sys; print('Arabic: مرحباً'); print('diagnostic', file=sys.stderr)"],
                                root=self.root, label="success")
        self.assertEqual(result["returncode"], 0)
        log = Path(result["log"]).read_text(encoding="utf-8")
        for message in ("Arabic: مرحباً", "diagnostic"):
            self.assertIn(message, log)
            self.assertIn(message, display.getvalue())

    def test_failed_command_stops_and_keeps_its_actual_error_output(self):
        display = io.StringIO()
        with redirect_stdout(display), self.assertRaisesRegex(RuntimeError, "exit 7"):
            run_logged([sys.executable, "-c", "import sys; print('specific failure', file=sys.stderr); sys.exit(7)"],
                       root=self.root, label="failure")
        logs = list((self.root / "runs/notebook/logs").glob("*-failure.log"))
        self.assertEqual(len(logs), 1)
        self.assertIn("specific failure", logs[0].read_text())
        self.assertIn("specific failure", display.getvalue())

    def test_nonraising_command_still_returns_nonzero_and_a_saved_log(self):
        with redirect_stdout(io.StringIO()):
            result = run_logged([sys.executable, "-c", "print('known failure'); raise SystemExit(3)"],
                                root=self.root, label="allowed-failure", check=False)
        self.assertEqual(result["returncode"], 3)
        self.assertIn("known failure", Path(result["log"]).read_text())

    def test_child_process_cannot_import_another_checkout_from_host_environment(self):
        code = "import os; print(os.getcwd()); print('PATH_LEAK' if 'PYTHONPATH' in os.environ or 'PYTHONHOME' in os.environ else 'CLEAN')"
        with patch.dict(os.environ, {"PYTHONPATH": "/unrelated/source", "PYTHONHOME": "/unrelated/python"}), redirect_stdout(io.StringIO()):
            result = run_logged([sys.executable, "-c", code], root=self.root, label="environment")
        text = Path(result["log"]).read_text()
        self.assertIn(str(self.root), text)
        self.assertIn("CLEAN", text)
        self.assertNotIn("PATH_LEAK", text)

    def test_silent_longer_command_displays_progress_instead_of_looking_stuck(self):
        progress = self.put("runs/progress.json", {"completed_trials": 17})
        display = io.StringIO()
        with redirect_stdout(display):
            result = run_logged([sys.executable, "-c", "import time; time.sleep(0.15); print('finished')"],
                                root=self.root, label="progress", progress_file=progress, heartbeat_seconds=0.02)
        self.assertEqual(result["returncode"], 0)
        self.assertIn("completed trials: 17", display.getvalue())
        self.assertIn("finished", Path(result["log"]).read_text())

    def test_inference_requires_all_three_offline_gates(self):
        state = NotebookState(self.root)
        with self.assertRaisesRegex(RuntimeError, "readiness, software, controls"):
            state.require_ready()
        state = self.ready_state()
        state.require_ready()
        state.invalidate("controls")
        with self.assertRaisesRegex(RuntimeError, "controls"):
            state.require_ready()

    def test_missing_or_altered_report_invalidates_cached_pass(self):
        state = self.ready_state()
        state = NotebookState(self.root)  # Exercise persistent state after a kernel restart.
        self.assertTrue(state.passed("software"))
        report = self.root / "runs/notebook/software.json"
        report.write_text('{"passed": false}')
        self.assertFalse(state.passed("software"))
        with self.assertRaisesRegex(RuntimeError, "software"):
            state.require_ready()
        report.unlink()
        self.assertFalse(state.passed("software"))

    def test_new_export_invalidates_old_gates_even_when_reports_are_unchanged(self):
        state = self.ready_state()
        self.put("scripts/fixture.py", "# New source version\n")
        self.manifest["files"]["scripts/fixture.py"] = self.digest(self.root / "scripts/fixture.py")
        self.save_manifest()
        with self.assertRaisesRegex(RuntimeError, "Export changed"):
            state.require_ready()
        replacement = NotebookState(self.root)
        self.assertFalse(replacement.passed("software"))
        with self.assertRaisesRegex(RuntimeError, "readiness"):
            replacement.require_ready()

    def test_check_evidence_must_exist_inside_export_and_be_nonempty(self):
        state = NotebookState(self.root)
        outside = self.root.parent / "outside.json"
        outside.write_text("{}")
        with self.assertRaises(ValueError):
            state.mark("software", [outside])
        with self.assertRaises(ValueError):
            state.mark("software", [])
        with self.assertRaises(OSError):
            state.mark("software", [self.root / "absent.json"])

    def test_failed_partial_or_paid_software_report_never_unlocks_inference(self):
        good = {"successful": True, "full_pilot_requested": True, "failures": [],
                "errors": [], "skipped": [], "paid_model_calls": 0, "tests": 234}
        path = self.put("runs/notebook/software-report.json", good)
        self.assertEqual(validate_software_report(path), good)
        for change in ({"successful": False}, {"full_pilot_requested": False}, {"tests": 233},
                       {"failures": ["failed"]}, {"errors": ["errored"]}, {"skipped": ["missing data"]},
                       {"paid_model_calls": 1}):
            with self.subTest(change=change):
                self.put("runs/notebook/software-report.json", {**good, **change})
                with self.assertRaises(RuntimeError):
                    validate_software_report(path)

    def test_controls_must_cover_exactly100_and_not_claim_model_performance(self):
        good = {"status": "passed", "task_count": 100, "finalized_reference_attempts": 100,
                "automatic_checks_failed": 0, "model_performance_measured": False}
        path = self.put("runs/notebook/control-audit.json", good)
        self.assertEqual(validate_control_audit(path), good)
        for change in ({"status": "failed"}, {"task_count": 60}, {"finalized_reference_attempts": 99},
                       {"automatic_checks_failed": 1}, {"model_performance_measured": True}):
            with self.subTest(change=change):
                self.put("runs/notebook/control-audit.json", {**good, **change})
                with self.assertRaises(RuntimeError):
                    validate_control_audit(path)

    def test_explicit_model_provider_and_interpreter_settings_are_validated(self):
        self.assertEqual(model_settings("openai", "openai/example", "openai/interpreter", "", "pilot-01"),
                         ("openai", "openai/example", "openai/interpreter", ""))
        self.assertEqual(model_settings("vllm", "vllm/served", "openai/interpreter", "http://localhost:8000/v1", "pilot-02")[0], "vllm")
        for args in (("vllm", "openai/example", "openai/interpreter", "http://localhost/v1", "test"),
                     ("openai", "openai/", "openai/interpreter", "", "test"),
                     ("openai", "openai/example", "", "", "test"),
                     ("openai", "openai/example", "vllm/interpreter", "", "test"),
                     ("openai", "openai/example", "openai/interpreter", "", "../other")):
            with self.subTest(settings=args), self.assertRaises(ValueError):
                model_settings(*args)

    def test_model_server_url_cannot_hide_credentials_or_non_http_destinations(self):
        for endpoint in ("file:///tmp/server", "http://user:password@localhost/v1",
                         "https://localhost/v1?api_key=secret", "https://localhost/v1#secret", "localhost:8000/v1"):
            with self.subTest(endpoint=endpoint), self.assertRaises(ValueError):
                model_settings("vllm", "vllm/served", "openai/interpreter", endpoint, "pilot")

    def test_results_contain_only_selected_run_and_notebook_diagnostics(self):
        self.put("runs/notebook/logs/check.log", "diagnostic")
        selected = self.put("runs/selected/record.json", {"task": "fixture"}).parent
        for name in (".env", "runs/pilot100-data/private.json", "runs/other-model/record.json",
                     "domains/private-db.json"):
            self.put(name, "secret marker")
        with redirect_stdout(io.StringIO()):
            archive_path = package_results(self.root, selected)
        with zipfile.ZipFile(archive_path) as archive:
            self.assertEqual(set(archive.namelist()), {
                "sarj-results/runs/notebook/logs/check.log", "sarj-results/runs/selected/record.json"})
            self.assertNotIn(b"secret marker", b"".join(archive.read(name) for name in archive.namelist()))

    def test_obvious_credential_files_inside_results_block_packaging(self):
        selected = self.put("runs/selected/record.json", "{}").parent
        for name in (".env", "credentials.json", "secrets.json", "private.key"):
            with self.subTest(name=name):
                secret = self.put("runs/selected/" + name, "secret marker")
                with self.assertRaises(ValueError):
                    package_results(self.root, selected)
                self.assertEqual(list(self.root.parent.glob("sarj-results-*.zip")), [])
                secret.unlink()

    def test_result_symlink_cannot_read_another_run_or_private_file(self):
        selected = self.root / "runs/selected"
        selected.mkdir(parents=True)
        private = self.put("runs/other/private.json", "private")
        (selected / "linked.json").symlink_to(private)
        with self.assertRaisesRegex(ValueError, "symlink"):
            package_results(self.root, selected)
        self.assertEqual(list(self.root.parent.glob("sarj-results-*.zip")), [])

    def test_selected_run_root_must_not_be_a_symlink(self):
        actual = self.put("runs/actual/record.json", "{}").parent
        linked = self.root / "runs/linked"
        linked.symlink_to(actual, target_is_directory=True)
        with self.assertRaises(ValueError):
            package_results(self.root, linked)

    def test_notebook_diagnostic_root_must_not_be_a_symlink(self):
        actual = self.put("runs/other/private.json", "private").parent
        (self.root / "runs/notebook").symlink_to(actual, target_is_directory=True)
        with self.assertRaises(ValueError):
            package_results(self.root)

    def test_results_cannot_package_project_or_all_runs(self):
        (self.root / "runs").mkdir()
        for selected in (self.root, self.root / "runs", self.root.parent):
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                package_results(self.root, selected)

    @staticmethod
    def notebook_cells():
        path = Path(__file__).resolve().parents[1] / "notebooks/pilot100.ipynb"
        return json.loads(path.read_text(encoding="utf-8"))["cells"]

    def execute_cell(self, cell_id, namespace):
        cell = next(cell for cell in self.notebook_cells() if cell["id"] == cell_id)
        with redirect_stdout(io.StringIO()):
            exec(compile("".join(cell["source"]), "notebook:" + cell_id, "exec"), namespace)

    def model_namespace(self, *, enabled=True, resume=True, returncode=0):
        state = SimpleNamespace(require_ready=Mock())
        calls = []
        output = self.root / "runs/model-example"

        def runner(command, label, **kwargs):
            calls.append((list(command), label, kwargs))
            output.mkdir(parents=True, exist_ok=True)
            (output / "record.json").write_text('{"saved":true}')
            return {"returncode": returncode, "log": "fixture-model.log"}

        return {"__name__": "__main__", "Path": Path, "os": os, "json": json,
                "nb": notebook_support, "REPO": self.root, "PYTHON": sys.executable,
                "RUN_MODELS": enabled, "RUN_LABEL": "model-example", "MODEL_OUTPUT": output,
                "CONTROL_OUTPUT": self.root / "runs/control-example",
                "INFERENCE_READY": True, "RESUME_MODELS": resume, "DOWNLOAD_RESULTS": False,
                "PROVIDER": "openai", "MODEL": "openai/example", "USER_MODEL": "openai/interpreter",
                "BASE_URL": "", "STATE": state, "run": runner, "recorded_commands": calls}

    def test_actual_default_notebook_code_compiles_and_contains_no_saved_outputs(self):
        cells = self.notebook_cells()
        code = [cell for cell in cells if cell["cell_type"] == "code"]
        self.assertTrue(code)
        for cell in code:
            with self.subTest(cell=cell["id"]):
                compile("".join(cell["source"]), "notebook:" + cell["id"], "exec")
                self.assertIsNone(cell.get("execution_count"))
                self.assertEqual(cell.get("outputs"), [])
        self.assertIn("RUN_MODELS = False", "".join(code[0]["source"]))

    def test_actual_disabled_credentials_cell_never_prompts_or_prepares_inference(self):
        namespace = self.model_namespace(enabled=False)
        namespace["nb"] = Mock()
        before = dict(os.environ)
        with patch("getpass.getpass", side_effect=AssertionError("Offline mode cannot request credentials")) as prompt:
            self.execute_cell("credentials", namespace)
        prompt.assert_not_called()
        namespace["STATE"].require_ready.assert_not_called()
        namespace["nb"].model_settings.assert_not_called()
        self.assertFalse(namespace["INFERENCE_READY"])
        self.assertEqual(namespace["recorded_commands"], [])
        self.assertEqual(dict(os.environ), before)

    def test_actual_disabled_model_cell_makes_no_runner_call(self):
        namespace = self.model_namespace(enabled=False)
        self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["recorded_commands"], [])
        namespace["STATE"].require_ready.assert_not_called()
        self.assertIsNone(namespace["MODEL_EXIT_CODE"])

    def test_actual_model_cell_runs_unfiltered100_and_only_resumes_existing_experiment(self):
        namespace = self.model_namespace()
        self.execute_cell("model-run", namespace)
        namespace["STATE"].require_ready.assert_called_once_with()
        command, label, kwargs = namespace["recorded_commands"][0]
        self.assertEqual(command, [sys.executable, "scripts/pilot.py", "run", "--config",
                                  "configs/pilot100/openai.json", "--output", str(namespace["MODEL_OUTPUT"])])
        self.assertEqual(label, "model-100")
        self.assertIs(kwargs["check"], False)
        self.assertEqual(kwargs["progress_file"], namespace["MODEL_OUTPUT"] / "progress.json")
        self.assertNotIn("--task", command)
        self.assertNotIn("--domain", command)
        # The directory exists now, but no experiment does: a bare directory
        # must not be mistaken for a retained run that can safely resume.
        self.execute_cell("model-run", namespace)
        self.assertNotIn("--resume", namespace["recorded_commands"][-1][0])
        (namespace["MODEL_OUTPUT"] / "experiment.json").write_text("{}")
        self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["recorded_commands"][-1][0], command + ["--resume"])

    def test_actual_model_cell_refuses_existing_run_when_resume_is_disabled(self):
        namespace = self.model_namespace(resume=False)
        namespace["MODEL_OUTPUT"].mkdir(parents=True)
        (namespace["MODEL_OUTPUT"] / "experiment.json").write_text("{}")
        with self.assertRaisesRegex(RuntimeError, "RUN_LABEL already exists"):
            self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["recorded_commands"], [])

    def test_actual_model_cell_blocks_before_runner_when_offline_or_credentials_are_not_ready(self):
        namespace = self.model_namespace()
        namespace["STATE"].require_ready.side_effect = RuntimeError("Offline checks pending")
        with self.assertRaisesRegex(RuntimeError, "Offline checks pending"):
            self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["recorded_commands"], [])
        namespace["STATE"].require_ready.side_effect = None
        namespace["INFERENCE_READY"] = False
        with self.assertRaisesRegex(RuntimeError, "credential/configuration"):
            self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["recorded_commands"], [])

    def test_actual_nonzero_model_run_still_packages_retained_results(self):
        namespace = self.model_namespace(returncode=2)
        self.execute_cell("model-run", namespace)
        self.assertEqual(namespace["MODEL_EXIT_CODE"], 2)
        self.execute_cell("results", namespace)
        archive_path = namespace["RESULTS_ZIP"]
        self.assertTrue(archive_path.is_file())
        with zipfile.ZipFile(archive_path) as archive:
            self.assertIn("sarj-results/runs/model-example/record.json", archive.namelist())
            self.assertEqual(json.loads(archive.read("sarj-results/runs/model-example/record.json")), {"saved": True})
        self.assertEqual(len(namespace["recorded_commands"]), 1)


if __name__ == "__main__":
    unittest.main()
