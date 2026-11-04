"""Offline notebook workflow checks; no subprocess, model, or API is executed."""
from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
import zipfile


ROOT = Path(__file__).resolve().parents[1]


class ColabWorkflowTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="sarj-colab-workflow-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        # Fail before any accidental process launch or network request.
        for target in ("subprocess.Popen", "urllib.request.OpenerDirector.open", "socket.socket.connect"):
            guard = patch(target, side_effect=AssertionError("Offline workflow test: no real process or network"))
            guard.start()
            self.addCleanup(guard.stop)
        spec = importlib.util.spec_from_file_location("sarj_colab_workflow_fixture", ROOT / "colab_runner.py")
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        self.package = self.root / "package"
        self.package.mkdir()
        self.write(self.package / "README.md", "Original fixture source\n")
        self.write(self.package / "snapshot/runtime/runner.py", "# Frozen original runtime fixture\n")
        self.write(self.package / "run_batch.py", "# No executable calls in this fixture\n")
        self.refresh_manifest()
        m = self.module
        m.SARJ_ROOT = self.root
        m.SARJ_FULL_DIR = self.package
        m.SARJ_PYTHON = "/no-process/python"
        m.SARJ_FULL_CHECKS_DIR = self.root / "checks"
        m.SARJ_ALLAM_SETUP_DIR = self.root / "model-setup"
        m.SARJ_SERVER_DIR = self.root / "server"
        m.SARJ_ALLAM_SMOKE_DIR = self.root / "smoke"
        m.SARJ_MODEL_CONFIG = m.SARJ_ALLAM_SETUP_DIR / "model_config.json"
        self.metadata = {"model_id": "humain-ai/ALLaM-7B-Instruct-preview", "revision": "a" * 40, "context_length": 4096}
        self.launch = {"pid": 10101, "process_start_ticks": 54321, "ready": True}
        self.write_json(m.SARJ_MODEL_CONFIG, self.metadata)
        self.write_json(m.SARJ_SERVER_DIR / "launch.json", self.launch)
        self.write_json(m.SARJ_ALLAM_SMOKE_DIR / "summary.json", {"software_smoke_passed": True})
        self.write_json(m.SARJ_ALLAM_SMOKE_DIR / "model_config.json", self.metadata)
        self.write_json(m.SARJ_ALLAM_SMOKE_DIR / "server_launch.json", self.launch)
        self.write_check_summary()
        m._allam_environment = Mock(return_value={
            "OPENAI_API_KEY": "SYNTHETIC-API-SECRET-CANARY",
            "HF_TOKEN": "SYNTHETIC-HF-SECRET-CANARY",
        })
        m._allam_same_process = Mock(return_value=True)
        m._full_stamp = Mock(return_value="offline-fixture")
        self.real_command = m._full_command
        m._full_command = Mock(side_effect=AssertionError("Each test must explicitly fake its process result"))

    @staticmethod
    def write(path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def write_json(self, path, content):
        self.write(path, json.dumps(content))

    def refresh_manifest(self):
        manifest = {str(p.relative_to(self.package)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in self.package.rglob("*") if p.is_file() and p.name != "MANIFEST.json"}
        self.write_json(self.package / "MANIFEST.json", manifest)

    def write_check_summary(self):
        self.write_json(self.module.SARJ_FULL_CHECKS_DIR / "summary.json", {
            "software_tests_passed": True,
            "package_manifest_sha256": hashlib.sha256((self.package / "MANIFEST.json").read_bytes()).hexdigest(),
        })

    def command(self, preflight=0, live=0):
        def fake(label, args, log_path, env):
            target = Path(args[args.index("--output-root") + 1])
            target.mkdir(parents=True)
            self.write(log_path, "Synthetic process output; no model was called.\n")
            self.write_json(target / "batch.json", {"mode": "live" if "--run" in args else "offline_preflight"})
            if "--run" in args:
                self.write_json(target / "ISL-GI-001-ar/steps/step-001/response.raw.json",
                                {"model": "synthetic", "raw_evidence": "preserve this exactly"})
                return live
            return preflight
        self.module._full_command.side_effect = fake

    def test_manifest_rejects_modified_added_and_missing_files(self):
        original = (self.package / "README.md").read_text()
        self.module.verify_full_loop_package()
        self.write(self.package / "README.md", "Changed source")
        with self.assertRaisesRegex(RuntimeError, "hash mismatch"):
            self.module.verify_full_loop_package()
        self.write(self.package / "README.md", original)
        self.write(self.package / "unexpected.py", "# untracked")
        with self.assertRaisesRegex(RuntimeError, "file list changed"):
            self.module.verify_full_loop_package()
        (self.package / "unexpected.py").unlink()
        (self.package / "README.md").unlink()
        with self.assertRaisesRegex(RuntimeError, "file list changed"):
            self.module.verify_full_loop_package()
        self.module._full_command.assert_not_called()

    def test_old_software_pass_does_not_authorize_a_changed_package(self):
        self.write(self.package / "README.md", "A different self-consistent package")
        self.refresh_manifest()
        self.module.verify_full_loop_package()
        with self.assertRaises(RuntimeError):
            self.module.run_all_ten()
        self.module._full_command.assert_not_called()
        self.assertFalse(hasattr(self.module, "SARJ_LAST_BATCH_ROOT"))

    def test_export_keeps_raw_records_and_source_but_excludes_secrets_caches_and_weights(self):
        m = self.module
        m.SARJ_LAST_BATCH_ROOT = self.root / "batch"
        raw = '{"output":"Arabic user reply: نعم","kept_exactly":true}\n'
        self.write(m.SARJ_LAST_BATCH_ROOT / "live/task/steps/response.raw.json", raw)
        self.write(m.SARJ_LAST_BATCH_ROOT / "live/task/private/state_final.json", '{"fictional_state":true}')
        excluded = [".env", ".env.local", "model.safetensors", "pytorch_model.bin", "previous.zip",
                    "__pycache__/module.pyc", "module.pyc", ".cache/huggingface/token",
                    ".pytest_cache/v/cache/nodeids"]
        for name in excluded:
            self.write(m.SARJ_ALLAM_SETUP_DIR / name, "SYNTHETIC-HF-SECRET-CANARY")
        outside = self.root / "not-for-export.txt"
        self.write(outside, "SYNTHETIC-API-SECRET-CANARY")
        (m.SARJ_LAST_BATCH_ROOT / "symlink.txt").symlink_to(outside)
        with redirect_stdout(io.StringIO()):
            output = m.export_allam_results()
        with zipfile.ZipFile(output) as archive:
            names = archive.namelist()
            self.assertEqual(archive.read("batch/live/task/steps/response.raw.json").decode(), raw)
            self.assertIn("batch/live/task/private/state_final.json", names)
            self.assertIn("package/snapshot/runtime/runner.py", names)
            self.assertIn("package/MANIFEST.json", names)
            self.assertNotIn("batch/symlink.txt", names)
            for name in excluded:
                self.assertNotIn("model-setup/" + name, names)
            combined = b"\n".join(archive.read(name) for name in names)
            self.assertNotIn(b"SYNTHETIC-API-SECRET-CANARY", combined)
            self.assertNotIn(b"SYNTHETIC-HF-SECRET-CANARY", combined)
            manifest = json.loads(archive.read("EXPORT_MANIFEST.json"))
            self.assertEqual(manifest["human_review"], "pending")
            self.assertEqual(set(manifest["files"]), set(names) - {"EXPORT_MANIFEST.json"})
            for name, digest in manifest["files"].items():
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), digest)

    def test_nonzero_live_batch_still_exports_without_claiming_success(self):
        self.command(live=2)
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            batch_root = self.module.run_all_ten()
        calls = self.module._full_command.call_args_list
        self.assertEqual(len(calls), 2)
        self.assertNotIn("--run", calls[0].args[1])
        self.assertIn("--run", calls[1].args[1])
        self.assertEqual(batch_root, self.module.SARJ_LAST_BATCH_ROOT)
        self.assertIn("Batch process exit code: 2", stdout.getvalue())
        self.assertIn("review remains pending", stdout.getvalue())
        self.assertNotIn("success", stdout.getvalue().lower())
        with zipfile.ZipFile(self.module.SARJ_ALLAM_RESULTS_ZIP) as archive:
            self.assertIn("batch/live/ISL-GI-001-ar/steps/step-001/response.raw.json", archive.namelist())

    def test_preflight_failure_exports_diagnostics_without_a_live_call(self):
        self.command(preflight=3)
        with redirect_stdout(io.StringIO()), patch.object(self.module.getpass, "getpass", side_effect=AssertionError("No key needed")):
            with self.assertRaisesRegex(RuntimeError, "Preflight failed"):
                self.module.run_all_ten()
        self.assertEqual(self.module._full_command.call_count, 1)
        self.assertNotIn("--run", self.module._full_command.call_args.args[1])
        with zipfile.ZipFile(self.module.SARJ_ALLAM_RESULTS_ZIP) as archive:
            self.assertIn("batch/preflight-console.log", archive.namelist())
            self.assertFalse(any(name.startswith("batch/live/") for name in archive.namelist()))

    def test_failed_smoke_or_changed_model_or_server_blocks_batch(self):
        m = self.module
        cases = [
            (m.SARJ_ALLAM_SMOKE_DIR / "summary.json", {"software_smoke_passed": False}),
            (m.SARJ_MODEL_CONFIG, {**self.metadata, "revision": "b" * 40}),
            (m.SARJ_SERVER_DIR / "launch.json", {**self.launch, "pid": 20202}),
        ]
        for path, changed in cases:
            with self.subTest(file=str(path)):
                previous = path.read_text()
                self.write_json(path, changed)
                with self.assertRaises(RuntimeError):
                    m.run_all_ten()
                self.write(path, previous)
                m._full_command.assert_not_called()
                self.assertFalse(hasattr(m, "SARJ_LAST_BATCH_ROOT"))
        m._allam_same_process.return_value = False
        with self.assertRaisesRegex(RuntimeError, "no longer running"):
            m.run_all_ten()
        m._full_command.assert_not_called()

    def test_software_checks_record_only_software_result_and_bind_manifest(self):
        self.module._full_command.side_effect = None
        self.module._full_command.return_value = 0
        with redirect_stdout(io.StringIO()):
            self.module.check_full_loop_package()
        summary = json.loads((self.module.SARJ_FULL_CHECKS_DIR / "summary.json").read_text())
        self.assertTrue(summary["software_tests_passed"])
        self.assertEqual(summary["model_calls"], 0)
        self.assertEqual(summary["interpreter_api_calls"], 0)
        self.assertEqual(summary["package_manifest_sha256"], hashlib.sha256((self.package / "MANIFEST.json").read_bytes()).hexdigest())
        self.assertNotIn("--run", self.module._full_command.call_args.args[1])

    def test_command_redacts_credentials_and_claims_its_own_process_group(self):
        env = self.module._allam_environment()
        child = Mock(pid=424242, stdout=["key=" + env["OPENAI_API_KEY"] + " token=" + env["HF_TOKEN"] + "\n"])
        child.wait.return_value = 0
        stdout = io.StringIO()
        log = self.root / "redaction.log"
        with patch.object(self.module.subprocess, "Popen", return_value=child) as launch, redirect_stdout(stdout):
            result = self.real_command("synthetic", ["/never-run"], log, env)
        self.assertEqual(result, 0)
        self.assertTrue(launch.call_args.kwargs["start_new_session"])
        for output in (stdout.getvalue(), log.read_text()):
            self.assertIn("[REDACTED]", output)
            for secret in env.values():
                self.assertNotIn(secret, output)

    def test_interrupt_stops_owned_process_group_and_preserves_the_interrupt(self):
        def interrupted_output():
            yield "Synthetic output before notebook interruption.\n"
            raise KeyboardInterrupt
        child = Mock(pid=424242, stdout=interrupted_output())
        child.wait.return_value = 0
        with patch.object(self.module.subprocess, "Popen", return_value=child), \
             patch.object(self.module.os, "killpg") as signal_group, redirect_stdout(io.StringIO()):
            with self.assertRaises(KeyboardInterrupt):
                self.real_command("synthetic", ["/never-run"], self.root / "interrupt.log", {})
        signal_group.assert_called_once_with(child.pid, self.module.signal.SIGTERM)
        child.wait.assert_called_once_with(timeout=10)
        self.assertIn("before notebook interruption", (self.root / "interrupt.log").read_text())


if __name__ == "__main__":
    unittest.main()
