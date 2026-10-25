"""Offline notebook safeguards; these tests never send an API request."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import colab_workflow as cw


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / "package"
        self.package.mkdir()
        (self.package / "sample.py").write_text("value = 1\n")
        cw.write_json(self.package / "MANIFEST.json", {"sample.py": cw.sha256(self.package / "sample.py")})
        self.workflow = cw.ColabWorkflow(self.package, self.root / "session",
                                        ledger_path=self.root / "cost-ledger.json", python_path=sys.executable)

    def archive(self, extra=()):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in self.package.iterdir():
                archive.writestr(cw.PACKAGE_ROOT_NAME + "/" + path.name, path.read_bytes())
            for name, value in extra:
                archive.writestr(name, value)
        data = stream.getvalue()
        return data, hashlib.sha256(data).hexdigest()

    def ready(self, smoke=False):
        cw.write_json(self.workflow.setup / "software-checks.json", {
            "software_tests_passed": True, "preflight_passed": True,
            "manifest_sha256": cw.sha256(self.package / "MANIFEST.json"),
        })
        if smoke:
            cw.write_json(self.workflow.setup / "smoke-checks.json", {
                "passed": True, "manifest_sha256": cw.sha256(self.package / "MANIFEST.json"),
            })

    def test_extract_exact_package(self):
        data, digest = self.archive()
        package = cw.extract_package(data, self.root / "extract", digest)
        self.assertEqual(cw.verify_package(package), cw.read_json(self.package / "MANIFEST.json"))

    def test_v2_rejects_v1_archive_root(self):
        self.assertEqual(cw.PACKAGE_ROOT_NAME, "sarj-openai-api-v2")
        data, digest = self.archive([("sarj-openai-api-v1/old.py", "old")])
        with self.assertRaises(ValueError):
            cw.extract_package(data, self.root / "extract", digest)

    def test_wrong_zip_hash_writes_nothing(self):
        data, _ = self.archive()
        with self.assertRaises(ValueError):
            cw.extract_package(data, self.root / "extract", "0" * 64)
        self.assertFalse((self.root / "extract").exists())

    def test_unsafe_archive_paths_and_duplicates_rejected(self):
        paths = ["../outside", "/outside", "sarj-openai-api-v2/../outside", "sarj-openai-api-v2\\outside",
                 "sarj-openai-api-v2//outside", "other/outside", "sarj-openai-api-v2/sample.py"]
        for i, name in enumerate(paths):
            with self.subTest(name=name):
                with patch("warnings.warn"):
                    data, digest = self.archive([(name, "bad")])
                with self.assertRaises(ValueError):
                    cw.extract_package(data, self.root / ("extract" + str(i)), digest)

    def test_zip_symlink_rejected(self):
        entry = zipfile.ZipInfo(cw.PACKAGE_ROOT_NAME + "/link")
        entry.create_system = 3
        entry.external_attr = (stat.S_IFLNK | 0o777) << 16
        data, digest = self.archive([(entry, "outside")])
        with self.assertRaises(ValueError):
            cw.extract_package(data, self.root / "extract", digest)

    def test_zip_size_limit(self):
        data, digest = self.archive()
        with patch.object(cw, "MAX_ENTRY_BYTES", 2), self.assertRaises(ValueError):
            cw.extract_package(data, self.root / "extract", digest)

    def test_existing_destination_rejected(self):
        data, digest = self.archive()
        with self.assertRaises(ValueError):
            cw.extract_package(data, self.root, digest)

    def test_manifest_hash_and_extra_files_rejected(self):
        (self.package / "sample.py").write_text("changed")
        with self.assertRaises(ValueError):
            cw.verify_package(self.package)
        (self.package / "sample.py").write_text("value = 1\n")
        (self.package / "unexpected.py").write_text("x")
        with self.assertRaises(ValueError):
            cw.verify_package(self.package)

    def test_manifest_unsafe_path_rejected(self):
        cw.write_json(self.package / "MANIFEST.json", {"../outside": "0" * 64})
        with self.assertRaises(ValueError):
            cw.verify_package(self.package)

    def test_package_symlink_rejected_but_bytecode_ignored(self):
        (self.package / "__pycache__").mkdir()
        (self.package / "__pycache__/sample.pyc").write_bytes(b"compiled")
        cw.verify_package(self.package)
        (self.package / "link").symlink_to(self.package / "sample.py")
        with self.assertRaises(ValueError):
            cw.verify_package(self.package)

    def test_key_fallback_never_prints_value(self):
        output = io.StringIO()
        with patch.dict(sys.modules, {"google.colab": None}), patch.object(cw.getpass, "getpass", return_value="sk-test-secret"), contextlib.redirect_stdout(output):
            key = cw.read_api_key()
        self.assertEqual(key, "sk-test-secret")
        self.assertNotIn(key, output.getvalue())

    def test_child_env_notebook_secrets_not_inherited_without_key(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "old", "HF_TOKEN": "hf", "HUGGING_FACE_HUB_TOKEN": "hf2"}):
            clean = cw.child_environment()
            self.assertNotIn("OPENAI_API_KEY", clean)
            self.assertNotIn("HF_TOKEN", clean)
            self.assertNotIn("HUGGING_FACE_HUB_TOKEN", clean)
            self.assertEqual(cw.child_environment("new")["OPENAI_API_KEY"], "new")
            self.assertEqual(os.environ["OPENAI_API_KEY"], "old")

    def test_command_logging_redacts_key(self):
        log = self.root / "run.log"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = cw.run_logged("test", [sys.executable, "-c", "import os; print(os.environ['OPENAI_API_KEY'])"],
                                 cwd=self.root, log_path=log, env=cw.child_environment("sk-test-secret"))
        self.assertEqual(code, 0)
        self.assertIn("[REDACTED]", log.read_text())
        self.assertNotIn("sk-test-secret", log.read_text() + output.getvalue())

    def test_prepare_only_installs_jsonschema_and_runs_offline_checks(self):
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.workflow.prepare()
        commands = [call.args for call in run.call_args_list]
        self.assertEqual([args[0] for args in commands], ["install-jsonschema", "software-tests", "offline-preflight"])
        self.assertIn("jsonschema==4.25.1", commands[0][1])
        self.assertEqual(commands[0][1][:6], [sys.executable, "-m", "pip", "--python", self.workflow.python, "install"])
        self.assertEqual(cw.read_json(self.workflow.setup / "software-checks.json")["paid_api_calls"], 0)
        self.assertTrue(all(len(args) == 2 for args in commands))

    def test_create_environment_does_not_require_ensurepip(self):
        self.workflow.python = str(self.root / "new-venv/bin/python")
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.workflow.prepare()
        command = run.call_args_list[0].args[1]
        self.assertEqual(command, [sys.executable, "-m", "venv", "--without-pip", str(self.root / "new-venv")])

    def test_reuse_keeps_existing_python_and_ledger_without_install(self):
        cw.write_json(self.workflow.ledger, {"previous_cost": 0.1})
        previous_ledger_bytes = self.workflow.ledger.read_bytes()
        original_python = self.workflow.python
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.workflow.prepare(reuse_environment=True)
        commands = [call.args for call in run.call_args_list]
        self.assertEqual([args[0] for args in commands], ["check-existing-environment", "software-tests", "offline-preflight"])
        self.assertTrue(all(args[1][0] == original_python for args in commands))
        self.assertFalse(any("pip" in args[1] or "venv" in args[1] for args in commands))
        self.assertEqual(previous_ledger_bytes, self.workflow.ledger.read_bytes())
        self.assertTrue(cw.read_json(self.workflow.setup / "software-checks.json")["reused_environment"])
        self.assertFalse((self.workflow.setup / "smoke-started.json").exists())
        self.assertFalse((self.workflow.setup / "batch-started.json").exists())

    def test_reuse_missing_environment_does_not_install(self):
        self.workflow.python = str(self.root / "missing/bin/python")
        with patch.object(self.workflow, "_run") as run, self.assertRaises(RuntimeError):
            self.workflow.prepare(reuse_environment=True)
        run.assert_not_called()

    def test_reuse_wrong_dependency_stops_before_tests(self):
        with patch.object(self.workflow, "_run", return_value=1) as run, self.assertRaises(RuntimeError):
            self.workflow.prepare(reuse_environment=True)
        self.assertEqual(run.call_count, 1)

    def test_previous_response_replay_has_no_key_and_no_action_dispatch(self):
        self.ready()
        previous = self.root / "old-runs/batch/gpt-6-luna/ISL-TA-001-ar"
        previous.mkdir(parents=True)
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.assertEqual(self.workflow.audit_previous_response(previous), 0)
        self.assertEqual(len(run.call_args.args), 2)
        self.assertEqual(run.call_args.args[1], [self.workflow.python, "-u", "audit_saved_response.py",
            "--run-dir", str(previous.resolve()), "--output-root", str(self.workflow.setup / "phase-replay")])

    def test_previous_response_missing_skips_without_invoking_program(self):
        self.ready()
        with patch.object(self.workflow, "_run") as run:
            self.assertIsNone(self.workflow.audit_previous_response(self.root / "missing"))
        run.assert_not_called()

    def test_tests_failure_prevents_preflight(self):
        with patch.object(self.workflow, "_run", side_effect=[0, 1]) as run, self.assertRaises(RuntimeError):
            self.workflow.prepare()
        self.assertEqual(run.call_count, 2)
        self.assertFalse((self.workflow.setup / "software-checks.json").exists())

    def test_smoke_requires_offline_checks(self):
        with patch.object(self.workflow, "_run") as run, self.assertRaises(FileNotFoundError):
            self.workflow.smoke("secret")
        run.assert_not_called()

    def test_smoke_success_shared_ledger_and_no_duplicate(self):
        self.ready()
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.workflow.smoke("secret")
            command = run.call_args.args[1]
            self.assertIn(str(self.workflow.ledger), command)
            self.assertNotIn("secret", command)
            with self.assertRaises(RuntimeError):
                self.workflow.smoke("secret")
        self.assertTrue(cw.read_json(self.workflow.setup / "smoke-checks.json")["passed"])
        self.assertTrue(self.workflow.last_export.is_file())

    def test_failed_smoke_prevents_batch_and_exports(self):
        self.ready()
        with patch.object(self.workflow, "_run", return_value=2), self.assertRaises(RuntimeError):
            self.workflow.smoke("secret")
        with patch.object(self.workflow, "_run") as run, self.assertRaises(RuntimeError):
            self.workflow.run_models("secret")
        run.assert_not_called()
        self.assertTrue(self.workflow.last_export.is_file())

    def test_batch_both_models_shared_ledger_and_duplicate_guard(self):
        self.ready(smoke=True)
        with patch.object(self.workflow, "_run", return_value=0) as run:
            self.assertEqual(self.workflow.run_models("secret"), 0)
            command = run.call_args.args[1]
            self.assertEqual(command[-3:], ["--models", "gpt-6-luna", "gpt-6.1-sol"])
            self.assertIn(str(self.workflow.ledger), command)
            with self.assertRaises(RuntimeError):
                self.workflow.run_models("secret")
        self.assertTrue(self.workflow.last_export.is_file())

    def test_interrupted_batch_preserves_partial_records(self):
        self.ready(smoke=True)
        (self.workflow.runs / "partial.json").write_text('{"partial": true}')
        with patch.object(self.workflow, "_run", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.workflow.run_models("secret")
        self.assertIsNone(cw.read_json(self.workflow.setup / "batch-completion.json")["exit_code"])
        with zipfile.ZipFile(self.workflow.last_export) as archive:
            self.assertIn("runs/partial.json", archive.namelist())

    def test_export_scope_and_hashes_exclude_hidden_and_environment(self):
        (self.workflow.runs / "raw.json").write_text('{"response": "test"}')
        (self.workflow.runs / ".env").write_text("secret")
        (self.workflow.root / "venv").mkdir()
        (self.workflow.root / "venv/secret.txt").write_text("secret")
        (self.workflow.runs / "linked").symlink_to(self.workflow.root / "venv/secret.txt")
        cw.write_json(self.workflow.ledger, {"spent": 0.01})
        with zipfile.ZipFile(self.workflow.export_results()) as archive:
            names = archive.namelist()
            self.assertIn("cost-ledger.json", names)
            self.assertIn("runs/raw.json", names)
            self.assertIn("package/sample.py", names)
            self.assertFalse(any("secret" in name or ".env" in name or "linked" in name for name in names))
            manifest = json.loads(archive.read("EXPORT_MANIFEST.json"))
            for name, digest in manifest["files"].items():
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), digest)


if __name__ == "__main__":
    unittest.main()
