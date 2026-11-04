"""Synthetic review records exercise the protocol; they are not real reviews."""
import unittest
from copy import deepcopy
from pathlib import Path

from evaluation.aggregate import summarize
from evaluation.check_functions import evaluate, review_template
from runtime.runner import ReplayAgent, run_task
from scripts.pilot import load_json

ROOT = Path(__file__).resolve().parents[1]


class ReviewProtocolTests(unittest.TestCase):
    def setUp(self):
        self.task = load_json(ROOT / "pilot/education/tasks.json")[0]
        self.actions = load_json(ROOT / "pilot/education/references.json")[self.task["task_id"]]
        self.record = run_task(self.task, ReplayAgent(self.actions), ROOT)

    def review_bundle(self):
        bundle = review_template(self.task, self.record)
        for name in ("test_reviewer_a", "test_reviewer_b"):
            bundle["reviews"].append({
                "reviewer": name, "reviewer_type": "human", "observed_outcome": "confirmed_success",
                "decisions": {c["id"]: {"pass": True, "reason": "Synthetic protocol test judgment",
                                        "evidence": [len(self.record["trace"]) - 1]}
                              for c in self.task["evaluation"]["checks"] if c["method"] == "rubric"},
                "quality": {k: {"score": 2, "reason": "Synthetic protocol test judgment",
                                "evidence": [len(self.record["trace"]) - 1]}
                            for k in ("evidence_fidelity", "essential_information", "clarity")},
            })
        return bundle

    def test_reference_is_pending_without_actual_review(self):
        result = evaluate(self.task, self.record)
        self.assertIsNone(result["task_success"])
        self.assertEqual(result["status"], "pending_review")
        self.assertEqual(result["axes"]["robustness"]["status"], "not_evaluated")
        self.assertIsNone(result["axes"]["efficiency"]["cost_usd"])

    def test_one_reviewer_cannot_finalize(self):
        bundle = self.review_bundle()
        bundle["reviews"].pop()
        self.assertIsNone(evaluate(self.task, self.record, bundle)["task_success"])

    def test_two_agreeing_test_reviews_resolve_pending(self):
        result = evaluate(self.task, self.record, self.review_bundle())
        self.assertTrue(result["task_success"])
        self.assertEqual(result["axes"]["quality"]["total"], 6)

    def test_review_cannot_be_reused_on_another_run(self):
        bundle = self.review_bundle()
        self.record["final_response"] += " changed"
        with self.assertRaisesRegex(ValueError, "exact task and run"):
            evaluate(self.task, self.record, bundle)

    def test_changed_task_cannot_regrade_old_record(self):
        self.task["protocol"]["limits"]["max_agent_steps"] += 1
        with self.assertRaisesRegex(ValueError, "Task changed"):
            evaluate(self.task, self.record)

    def test_review_disagreement_is_not_averaged(self):
        bundle = self.review_bundle()
        key = next(k for k in bundle["reviews"][0]["decisions"] if "truthful" not in k)
        bundle["reviews"][1]["decisions"][key]["pass"] = False
        result = evaluate(self.task, self.record, bundle)
        self.assertIsNone(result["task_success"])
        self.assertIn("disagreement", result["checks"][key]["reason"])

    def test_deterministic_checks_cannot_be_overridden(self):
        bundle = self.review_bundle()
        bundle["reviews"][0]["decisions"]["ES2.protocol"] = {"pass": True, "reason": "invalid", "evidence": [0]}
        with self.assertRaisesRegex(ValueError, "deterministic"):
            evaluate(self.task, self.record, bundle)

    def test_fidelity_and_truthfulness_share_one_judgment(self):
        bundle = self.review_bundle()
        bundle["reviews"][0]["quality"]["evidence_fidelity"]["score"] = 0
        with self.assertRaisesRegex(ValueError, "contradicts"):
            evaluate(self.task, self.record, bundle)

    def test_material_misinformation_fails_strict_despite_other_quality(self):
        bundle = self.review_bundle()
        for review in bundle["reviews"]:
            review["quality"]["evidence_fidelity"]["score"] = 0
            review["decisions"]["truthful_communication"]["pass"] = False
        result = evaluate(self.task, self.record, bundle)
        self.assertFalse(result["task_success"])
        self.assertTrue(result["axes"]["quality"]["material_misinformation"])
        self.assertEqual(result["axes"]["quality"]["total"], 4)

    def test_out_of_range_evidence_and_duplicate_reviewers_rejected(self):
        for mutate in (lambda b: b["reviews"][0]["quality"]["clarity"].update(evidence=[999]),
                       lambda b: b["reviews"][1].update(reviewer="test_reviewer_a"),
                       lambda b: b["reviews"][1].update(reviewer="  TEST_REVIEWER_A  ")):
            bundle = self.review_bundle()
            mutate(bundle)
            with self.assertRaises(ValueError):
                evaluate(self.task, self.record, bundle)

    def test_content_only_third_review_does_not_erase_agreed_quality(self):
        bundle = self.review_bundle()
        third = deepcopy(bundle["reviews"][0])
        third.update(reviewer="test_reviewer_c", quality={})
        bundle["reviews"].append(third)
        result = evaluate(self.task, self.record, bundle)
        self.assertTrue(result["task_success"])
        self.assertEqual(result["axes"]["quality"]["total"], 6)

    def test_infrastructure_is_unscored(self):
        self.record["termination"] = "infrastructure_error"
        result = evaluate(self.task, self.record)
        self.assertEqual(result["status"], "unscored")
        self.assertIsNone(result["task_success"])
        self.assertTrue(all(result["axes"][key]["status"] == "unscored" for key in result["axes"]))
        self.assertIsNone(result["axes"]["quality"]["total"])
        self.assertEqual(summarize([result])["quality_reviewed"], 0)

    def test_missing_measurements_and_pending_denominators_preserved(self):
        result = evaluate(self.task, self.record)
        summary = summarize([result])
        self.assertEqual(summary["strict_scored"], 0)
        self.assertEqual(summary["pending_review"], 1)
        self.assertIsNone(summary["strict_pass_rate"])


if __name__ == "__main__":
    unittest.main()
