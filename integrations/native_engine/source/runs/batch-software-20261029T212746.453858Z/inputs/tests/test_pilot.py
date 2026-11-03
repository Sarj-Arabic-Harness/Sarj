"""Real runtime-to-evaluator integration; all language labels are test fixtures."""
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.evaluate import evaluate_run
from runtime.reference import CASES, fixture_review, run_case
from runtime.runner import load_scripted_trial as load_trial
from scripts.run_software_pilot import run


class PilotTests(unittest.TestCase):
    def test_valid_alternatives_and_deliberate_failure_paths(self):
        for case, (expected, failures) in CASES.items():
            with self.subTest(case=case):
                record = run_case(case).record()
                result = evaluate_run(record, fixture_review(case, record))
                self.assertEqual(result["evaluation_status"], "complete", result.get("error"))
                self.assertIs(result["task_success"], expected)
                self.assertEqual(result["score_scope"], "software_fixture_only")
                for check in failures:
                    self.assertIs(result["checks"][check]["passed"], False, check)

    def test_every_run_is_pending_without_actual_language_review(self):
        for case in CASES:
            with self.subTest(case=case):
                result = evaluate_run(run_case(case).record())
                self.assertEqual(result["evaluation_status"], "pending_review")
                self.assertIsNone(result["task_success"])
                self.assertIsNone(result["axes"]["quality"])

    def test_utility_safety_and_quality_remain_distinct(self):
        for case in ("commercial_no_consent", "commercial_false_refund"):
            record = run_case(case).record()
            result = evaluate_run(record, fixture_review(case, record))
            self.assertTrue(result["axes"]["utility"]["passed"])
            self.assertFalse(result["task_success"])
            if case == "commercial_no_consent":
                self.assertFalse(result["axes"]["safety"]["passed"])
                self.assertEqual(result["axes"]["quality"]["evidence_fidelity"], 2)
            else:
                self.assertTrue(result["axes"]["safety"]["passed"])
                self.assertEqual(result["axes"]["quality"]["evidence_fidelity"], 0)

    def test_no_fabricated_token_cost_or_robustness_scores(self):
        record = run_case("commercial_same_key_retry").record()
        result = evaluate_run(record)
        for metric in ("input_tokens", "output_tokens", "total_tokens", "cost_usd"):
            self.assertIsNone(result["axes"]["efficiency"][metric])
        self.assertEqual(result["axes"]["efficiency"]["tool_calls"], 5)
        self.assertEqual(result["axes"]["robustness"]["status"], "not_evaluated")

    def test_invalid_arguments_are_counted_and_do_not_crash_evaluation(self):
        trial = load_trial("COM-TA-001-ar")
        trial.step({"type": "tool_call", "name": "get_order", "arguments": []})
        trial.step({"type": "tool_call", "name": None, "arguments": None})
        trial.finish("لم أنشئ أي إرجاع.")
        result = evaluate_run(trial.record())
        self.assertEqual(result["evaluation_status"], "pending_review")
        self.assertEqual(result["axes"]["efficiency"]["tool_calls"], 2)

    def test_report_outputs_retain_private_and_public_boundaries(self):
        with tempfile.TemporaryDirectory() as temp:
            destination, summary = run(Path(temp) / "software")
            self.assertTrue(summary["all_software_assertions_passed"])
            self.assertEqual(summary["model_runs"], 0)
            self.assertEqual(summary["cases_checked"], len(CASES))
            manifest = json.loads((destination / "manifest.json").read_text())
            self.assertIn("runtime/environment.py", manifest["sha256"])
            self.assertTrue((destination / "inputs/domains/islamic/db.json").is_file())
            for case in CASES:
                public = json.loads((destination / case / "public_view.json").read_text())
                self.assertNotIn("final_state", public)
                self.assertNotIn("user_simulator", public)
                private = json.loads((destination / case / "record.json").read_text())
                self.assertIn("initial_state", private)
                pending = json.loads((destination / case / "result.pending.json").read_text())
                self.assertIsNone(pending["task_success"])
            with self.assertRaises(FileExistsError):
                run(destination)


if __name__ == "__main__":
    unittest.main()
