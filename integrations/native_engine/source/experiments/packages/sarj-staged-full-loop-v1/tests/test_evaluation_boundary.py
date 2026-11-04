"""A transport/recording fault must not become a model task score."""
import unittest
from unittest.mock import patch

from run_transaction import evaluate_record


class EvaluationBoundaryTests(unittest.TestCase):
    def test_missing_or_false_integrity_suppresses_original_evaluator(self):
        for record, summary in (({}, {}), ({"evaluation_eligible": True}, {}),
                                ({}, {"evaluation_eligible": True}),
                                ({"evaluation_eligible": False}, {"evaluation_eligible": True})):
            with self.subTest(record=record, summary=summary):
                with patch("evaluation.evaluate.evaluate_run") as evaluator:
                    result = evaluate_record(record, summary)
                evaluator.assert_not_called()
                self.assertEqual(result["evaluation_status"], "infrastructure_error")
                self.assertEqual(result["checks"], {})
                self.assertIsNone(result["task_success"])

    def test_eligible_record_passes_unchanged_without_human_review(self):
        record = {"evaluation_eligible": True, "trace": ["original"]}
        with patch("evaluation.evaluate.evaluate_run", return_value={"task_success": None}) as evaluator:
            result = evaluate_record(record, {"evaluation_eligible": True})
        evaluator.assert_called_once_with(record, review=None)
        self.assertIsNone(result["task_success"])


if __name__ == "__main__":
    unittest.main()
