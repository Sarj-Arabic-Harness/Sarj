"""Offline regression checks; never touch a real GPU or process."""
import importlib.util
import io
import itertools
import json
from pathlib import Path
import tempfile
import unittest
from contextlib import ExitStack
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("qwen_setup", Path(__file__).resolve().parents[1] / "colab_qwen3_setup.py")
setup = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(setup)

COMMAND = ["/content/sarj-staged/venv/bin/python", "-u", "-m", "vllm.entrypoints.openai.api_server",
           "--model", "humain-ai/ALLaM-7B-Instruct-preview"]
IDLE = {"name": "NVIDIA A100-SXM4-40GB", "total_mib": 40960, "used_mib": 0,
        "free_mib": 40960, "driver_version": "580", "compute_processes": ""}


class ShutdownTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.launch = self.root / "servers/previous/launch.json"
        self.launch.parent.mkdir(parents=True)
        self.record = {"pid": 101, "timestamp_utc": "20261025T120000.000000Z", "command": COMMAND}
        self.launch.write_text(json.dumps(self.record))
        self.parent = {"pid": 101, "ppid": 1, "start_ticks": 500,
                       "create_time": 1792929601, "command": COMMAND}
        self.child = {"pid": 102, "ppid": 101, "start_ticks": 600,
                      "create_time": 1792929602, "command": ["worker"]}

    def tearDown(self):
        self.temp.cleanup()

    def stop(self, proc):
        with patch.object(setup, "_qwen_proc", return_value=proc), \
             patch.object(setup, "_qwen_gpu", return_value=IDLE), \
             patch.object(setup, "_qwen_port_open", return_value=False), \
             patch.object(setup, "_qwen_descendants", return_value=[self.parent, self.child]), \
             patch.object(setup, "_qwen_same_process", side_effect=itertools.chain([True, True], itertools.repeat(False))), \
             patch.object(setup.os, "kill") as kill:
            result = setup._qwen_stop_recorded_allam(self.root)
        return result, kill

    def test_matching_record_stops_only_recorded_tree(self):
        result, kill = self.stop(self.parent)
        self.assertEqual([call.args[0] for call in kill.call_args_list], [101, 102])
        self.assertTrue(result["gpu_released"])
        self.assertTrue(result["port_8000_closed"])

    def test_reused_pid_with_other_command_is_not_signalled(self):
        proc = dict(self.parent, command=["other-server"])
        result, kill = self.stop(proc)
        kill.assert_not_called()
        self.assertEqual(result["servers"], [])

    def test_reused_pid_with_different_start_ticks_is_not_signalled(self):
        self.record["process_start_ticks"] = 450
        self.launch.write_text(json.dumps(self.record))
        result, kill = self.stop(self.parent)
        kill.assert_not_called()

    def test_missing_record_does_not_guess_a_pid(self):
        self.launch.unlink()
        _, kill = self.stop(self.parent)
        kill.assert_not_called()

    def test_old_record_time_rejects_same_command_pid(self):
        proc = dict(self.parent, create_time=self.parent["create_time"] + 10000)
        _, kill = self.stop(proc)
        kill.assert_not_called()

    def test_malformed_command_and_timestamp_are_ignored(self):
        for bad in (["--model"], ["--model", 1], ["--model", "x", "--model", "y"], None):
            self.record["command"] = bad
            self.launch.write_text(json.dumps(self.record))
            _, kill = self.stop(self.parent)
            kill.assert_not_called()
        self.record.update(command=COMMAND, timestamp_utc="not-a-date")
        self.launch.write_text(json.dumps(self.record))
        _, kill = self.stop(self.parent)
        kill.assert_not_called()

    def test_failure_cleanup_never_signals_reused_identity(self):
        with patch.object(setup, "_qwen_same_process", return_value=False), \
             patch.object(setup.os, "kill") as kill:
            result = setup._qwen_stop_owned([self.parent, self.child], wait_seconds=0)
        kill.assert_not_called()
        self.assertEqual(result["still_running"], [])

    def test_gpu_or_port_occupied_refuses_launch(self):
        with patch.object(setup, "_qwen_gpu", return_value=dict(IDLE, compute_processes="999, python, 2000")):
            with self.assertRaisesRegex(RuntimeError, "unrelated process"):
                setup._qwen_idle_gpu()
        with patch.object(setup, "_qwen_gpu", return_value=IDLE), \
             patch.object(setup, "_qwen_port_open", return_value=True):
            with self.assertRaisesRegex(RuntimeError, "Port 8000"):
                setup._qwen_idle_gpu()

    def test_wrong_gpu_refuses_unquantized_launch(self):
        with patch.object(setup, "_qwen_gpu", return_value=dict(IDLE, name="Tesla T4", total_mib=15360)):
            with self.assertRaisesRegex(RuntimeError, "A100"):
                setup._qwen_idle_gpu()


class SourceTests(unittest.TestCase):
    def test_embedded_python_probe_is_valid(self):
        import ast
        tree = ast.parse(Path(setup.__file__).read_text())
        probes = [node.value for node in ast.walk(tree) if isinstance(node, ast.Constant)
                  and isinstance(node.value, str) and "snapshot_download(model_id" in node.value]
        self.assertEqual(len(probes), 1)
        compile(probes[0], "qwen_download_probe", "exec")

    def test_import_starts_no_process(self):
        with patch.object(setup.subprocess, "Popen") as process:
            copy = importlib.util.module_from_spec(SPEC)
            SPEC.loader.exec_module(copy)
        process.assert_not_called()

    def test_download_progress_redacts_token_before_logging(self):
        class Process:
            def __init__(self):
                self.stdout = io.StringIO("Downloading hf_secret_token\nDone\n")
            def wait(self, timeout=None):
                return 0
            def poll(self):
                return 0
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "download.log"
            with patch.object(setup, "SARJ_PYTHON", "/fake/python", create=True), \
                 patch.object(setup.subprocess, "Popen", return_value=Process()), \
                 patch("sys.stdout", new_callable=io.StringIO) as console:
                setup._qwen_subprocess("pass", [], {"HF_TOKEN": "hf_secret_token"}, log)
                displayed = console.getvalue()
            self.assertIn("[REDACTED]", log.read_text())
            self.assertNotIn("hf_secret_token", log.read_text() + displayed)

    def test_revision_is_fixed_in_download_probe(self):
        source = Path(setup.__file__).read_text()
        self.assertIn('revision = "b968826d9c46dd6066d109eabc6255188de91218"', source)
        self.assertIn('model_info(model_id, revision=revision', source)


class StartupFailureTests(unittest.TestCase):
    def test_early_process_exit_is_recorded_without_identity_crash(self):
        class Process:
            pid = 1001
            def poll(self):
                return 1
        with tempfile.TemporaryDirectory() as folder, ExitStack() as stack:
            root = Path(folder)
            config = root / "model.json"
            config.write_text(json.dumps({"model_id": setup.QWEN_MODEL, "revision": setup.QWEN_REVISION,
                                          "versions": {}}))
            stack.enter_context(patch.object(setup, "SARJ_ROOT", root, create=True))
            stack.enter_context(patch.object(setup, "SARJ_PYTHON", "/fake/python", create=True))
            stack.enter_context(patch.object(setup, "SARJ_MODEL_CONFIG", config, create=True))
            stack.enter_context(patch.object(setup, "_qwen_environment", return_value={}))
            stack.enter_context(patch.object(setup, "_qwen_idle_gpu", return_value=IDLE))
            stack.enter_context(patch.object(setup, "_qwen_gpu", return_value=IDLE))
            stack.enter_context(patch.object(setup, "_qwen_port_open", return_value=False))
            stack.enter_context(patch.object(setup, "_qwen_proc", return_value=None))
            stack.enter_context(patch.object(setup.subprocess, "Popen", return_value=Process()))
            stop = stack.enter_context(patch.object(setup, "_qwen_stop_owned", return_value={}))
            stack.enter_context(patch("sys.stdout", new_callable=io.StringIO))
            with self.assertRaisesRegex(RuntimeError, "exited before"):
                setup.start_qwen3()
            launch = json.loads(next((root / "servers").glob("*/launch.json")).read_text())
            self.assertEqual(launch["status"], "startup_failed")
            stop.assert_called_once_with([])

    def test_timeout_cleans_only_verified_new_server_tree(self):
        command = []
        class Process:
            pid = 1001
            def poll(self):
                return None
        def launch(args, **kwargs):
            command[:] = args
            return Process()
        identity = {"pid": 1001, "ppid": 1, "start_ticks": 500, "create_time": 100,
                    "command": command}
        child = {"pid": 1002, "ppid": 1001, "start_ticks": 501, "create_time": 101,
                 "command": ["worker"]}
        with tempfile.TemporaryDirectory() as folder, ExitStack() as stack:
            root = Path(folder)
            config = root / "model.json"
            config.write_text(json.dumps({"model_id": setup.QWEN_MODEL, "revision": setup.QWEN_REVISION,
                                          "versions": {}}))
            for name, value in (("SARJ_ROOT", root), ("SARJ_PYTHON", "/fake/python"), ("SARJ_MODEL_CONFIG", config)):
                stack.enter_context(patch.object(setup, name, value, create=True))
            stack.enter_context(patch.object(setup, "_qwen_environment", return_value={}))
            stack.enter_context(patch.object(setup, "_qwen_idle_gpu", return_value=IDLE))
            stack.enter_context(patch.object(setup, "_qwen_gpu", return_value=IDLE))
            stack.enter_context(patch.object(setup, "_qwen_port_open", return_value=False))
            stack.enter_context(patch.object(setup, "_qwen_proc", return_value=identity))
            stack.enter_context(patch.object(setup, "_qwen_same_process", return_value=True))
            stack.enter_context(patch.object(setup, "_qwen_descendants", return_value=[identity, child]))
            stack.enter_context(patch.object(setup.subprocess, "Popen", side_effect=launch))
            stack.enter_context(patch.object(setup.os, "getpgid", return_value=1001))
            stack.enter_context(patch.object(setup.time, "monotonic", side_effect=[0, 701]))
            stop = stack.enter_context(patch.object(setup, "_qwen_stop_owned", return_value={}))
            stack.enter_context(patch("sys.stdout", new_callable=io.StringIO))
            with self.assertRaisesRegex(TimeoutError, "600 seconds"):
                setup.start_qwen3()
            self.assertEqual([item["pid"] for item in stop.call_args.args[0]], [1001, 1002])
            launch_record = json.loads(next((root / "servers").glob("*/launch.json")).read_text())
            self.assertEqual(launch_record["status"], "startup_failed")


if __name__ == "__main__":
    unittest.main()
