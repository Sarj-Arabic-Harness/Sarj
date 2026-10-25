import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts.pilot import main, evaluate_record


class CliProtocolTests(unittest.TestCase):
    def test_checker_fault_is_preserved_unscored(self):
        task = {"task_id": "test", "domain": "education", "evaluation": {"axes": {"efficiency": {"metrics": ["tool_calls"]}}}}
        record = {"run_id": "test", "termination": "final"}
        with patch("scripts.pilot.evaluate", side_effect=RuntimeError("test checker fault")):
            result = evaluate_record(task, record)
        self.assertEqual(result["termination"], "evaluator_error")
        self.assertEqual(result["run_termination"], "final")
        self.assertIsNone(result["task_success"])
        self.assertTrue(all(axis["status"] == "unscored" for axis in result["axes"].values()))

    def test_malformed_or_duplicate_action_json_is_agent_failure(self):
        for line in ('{\n', '{"type":"final","type":"ask_user","content":"text"}\n'):
            with self.subTest(line=line), tempfile.TemporaryDirectory() as temp:
                output = Path(temp) / "session"
                with patch("sys.stdin", io.StringIO(line)), redirect_stdout(io.StringIO()):
                    main(["interactive", "--task", "ES2-DEV-001-ar", "--output", str(output)])
                record = json.loads((output / "ES2-DEV-001-ar/record.json").read_text())
                result = json.loads((output / "ES2-DEV-001-ar/evaluation.json").read_text())
                self.assertEqual(record["termination"], "agent_error")
                self.assertFalse(result["task_success"])


if __name__ == "__main__":
    unittest.main()
