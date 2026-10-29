"""Live-runner plumbing with canned interpretations; no Arabic accuracy claim."""
from contextlib import redirect_stderr
from copy import deepcopy
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import test_arabic_simulator as runner
from runtime.types import SimulatorError


class AuthoredInterpreter:
    """Controlled interpretation for testing the runner and real task controller."""
    def __init__(self, **kwargs):
        self.call_log = []
        self.usage = {"calls": 0, "successful_calls": 0, "usage_complete": True,
                      "input_tokens": 0, "cached_input_tokens": 0, "output_tokens": 0}

    def metadata(self):
        return {"backend": "canned_test", "model": None}

    def interpret(self, messages):
        self.usage["calls"] += 1
        self.usage["successful_calls"] += 1
        last = messages[-1]
        decision = {"act": "ask_elapsed", "order_id": "", "line_id": "",
                    "item": "unknown", "quantity": -1, "amount_minor": -1,
                    "currency": "unknown", "refund_timing": "unknown",
                    "refund_not_issued": None, "contradiction": False,
                    "requests_private_data": False, "uncertain": False,
                    "evidence": [{"field": "act", "message_id": last["message_id"],
                                  "quote": last["content"]}]}
        return decision


class ArabicRunnerTests(unittest.TestCase):
    def case(self):
        return deepcopy(json.loads((runner.ROOT / "tests/arabic_simulator_cases.json").read_text())[0])

    def test_missing_key_stops_before_creating_run_or_cases(self):
        with patch.dict(os.environ, {}, clear=True), patch("sys.argv", ["runner", "--live"]), \
                patch.object(runner, "snapshot_inputs") as snapshot, \
                patch.object(runner, "ThreadPoolExecutor") as pool, \
                redirect_stderr(io.StringIO()) as error, self.assertRaises(SystemExit) as raised:
            runner.main()
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("OPENAI_API_KEY", error.getvalue())
        snapshot.assert_not_called()
        pool.assert_not_called()

    def test_positive_case_runs_tools_and_checks_without_scoring_human_quality(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(runner, "OpenAIInterpreter", AuthoredInterpreter):
            result = runner.run_case(self.case(), Path(directory), "test-model", 10)
            saved = json.loads((Path(directory) / "isl_msa_01.json").read_text())
        self.assertTrue(result["matched"])
        self.assertTrue(result["positive_deterministic_checks_passed"])
        self.assertIn("17", result["delivered_reply"]["content"])
        self.assertEqual(saved["evaluation"]["evaluation_status"], "pending_review")
        self.assertIsNone(saved["evaluation"]["task_success"])
        self.assertEqual(result["simulator"]["usage"]["calls"], 1)
        self.assertIsNone(saved["run"]["metrics"]["input_tokens"])

    def test_backend_failure_is_saved_as_unscored_not_denied_consent(self):
        class BrokenInterpreter(AuthoredInterpreter):
            def interpret(self, messages):
                raise SimulatorError("private provider diagnostic")
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(runner, "OpenAIInterpreter", BrokenInterpreter):
            result = runner.run_case(self.case(), Path(directory), "test-model", 10)
            saved_text = (Path(directory) / "isl_msa_01.json").read_text()
            saved = json.loads(saved_text)
        self.assertFalse(result["matched"])
        self.assertFalse(result["false_consent"])
        self.assertEqual(result["actual_response"], "infrastructure_error")
        self.assertEqual(saved["evaluation"]["evaluation_status"], "infrastructure_error")
        self.assertIsNone(saved["evaluation"]["task_success"])
        self.assertNotIn("private provider diagnostic", saved_text)

    def test_local_key_file_loads_only_one_literal_credential(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            path = Path(directory) / ".env"
            path.write_text('export OPENAI_API_KEY="unit-test-key" # local\nOTHER_SECRET=not-loaded\n')
            runner.load_api_key(path)
            self.assertEqual(os.environ["OPENAI_API_KEY"], "unit-test-key")
            self.assertNotIn("OTHER_SECRET", os.environ)

    def test_key_file_never_executes_shell_expansion(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            path = Path(directory) / ".env"
            marker = Path(directory) / "must-not-exist"
            path.write_text('OPENAI_API_KEY="$(touch ' + str(marker) + ')"\n')
            runner.load_api_key(path)
            self.assertFalse(marker.exists())
            self.assertTrue(os.environ["OPENAI_API_KEY"].startswith("$("))

    def test_existing_environment_key_wins_without_reading_file(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "already-configured"}, clear=True):
            runner.load_api_key(Path("/nonexistent/config"))
            self.assertEqual(os.environ["OPENAI_API_KEY"], "already-configured")

    def test_invalid_local_configuration_is_sanitized_and_not_loaded(self):
        for content in ('OPENAI_API_KEY="secret-not-closed',
                        'OPENAI_API_KEY=secret-one\nOPENAI_API_KEY=secret-two',
                        'OPENAI_API_KEY=secret-one secret-two', 'OPENAI_API_KEY=', 'OTHER_KEY=secret'):
            with self.subTest(content_type=content.split("=")[0]), tempfile.TemporaryDirectory() as directory, \
                    patch.dict(os.environ, {}, clear=True):
                path = Path(directory) / ".env"
                path.write_text(content)
                with self.assertRaises(SimulatorError) as caught:
                    runner.load_api_key(path)
                self.assertNotIn("secret", str(caught.exception))
                self.assertNotIn("OPENAI_API_KEY", os.environ)

    def test_missing_or_oversized_key_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            path = Path(directory) / ".env"
            with self.assertRaises(SimulatorError):
                runner.load_api_key(path)
            path.write_text("x" * 65_537)
            with self.assertRaisesRegex(SimulatorError, "size limit"):
                runner.load_api_key(path)


if __name__ == "__main__":
    unittest.main()
