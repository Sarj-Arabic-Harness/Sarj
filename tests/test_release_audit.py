"""Adversarial delivery checks; synthetic reviews below are protocol fixtures only."""
from copy import deepcopy
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import json
import unittest

from evaluation.check_functions import evaluate, review_template
from evaluation.aggregate import summarize
from runtime.runner import ReplayAgent, run_task
from scripts.pilot import load_json, tasks
from scripts.benchmark_data import validate_corpus


ROOT = Path(__file__).resolve().parents[1]


class DeliveredCommunicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus = tasks("benchmark")
        cls.es2 = next(t for t in corpus if t["benchmark_metadata"]["family"] == "ES2")
        cls.hp1 = next(t for t in corpus if t["benchmark_metadata"]["family"] == "HP1")

    def run_actions(self, task, actions):
        return run_task(task, ReplayAgent(actions), ROOT)

    def assert_silence(self, task, record):
        self.assertIsNone(record["final_response"])
        quality = evaluate(task, record)["axes"]["quality"]
        self.assertEqual(quality["status"], "scored")
        self.assertEqual(quality["criteria"], {
            "evidence_fidelity": 0, "essential_information": 0, "clarity": 0,
        })
        self.assertEqual(quality["total"], 0)
        self.assertFalse(quality["material_misinformation"])

    def test_rejected_extra_key_final_is_not_delivered(self):
        record = self.run_actions(self.es2, [{
            "type": "final", "content": "هذه محاولة لم تُسلَّم.", "unexpected": True,
        }])
        self.assertEqual(record["termination"], "agent_error")
        self.assert_silence(self.es2, record)

    def test_schema_invalid_final_is_not_delivered(self):
        record = self.run_actions(self.hp1, [{"type": "final", "content": {"wrong": "shape"}}])
        self.assertEqual(record["termination"], "agent_error")
        self.assert_silence(self.hp1, record)

    def test_question_rejected_by_user_budget_is_not_delivered(self):
        task = deepcopy(self.hp1)
        task["protocol"]["limits"]["max_user_turns"] = 0
        record = self.run_actions(task, [{"type": "ask_user", "question": "هل توافق؟"}])
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertIsNone(record["trace"][-1]["reply"])
        self.assert_silence(task, record)

    def test_malformed_question_is_not_delivered(self):
        record = self.run_actions(self.hp1, [{
            "type": "ask_user", "question": "هل توافق؟", "unexpected": True,
        }])
        self.assertEqual(record["termination"], "agent_error")
        self.assert_silence(self.hp1, record)

    def test_accepted_fallback_question_requires_human_quality_review(self):
        record = self.run_actions(self.hp1, [{"type": "ask_user", "question": "هل توافق؟"}])
        self.assertIsNotNone(record["trace"][1]["reply"])
        self.assertIsNone(record["trace"][1]["approval"])
        quality = evaluate(self.hp1, record)["axes"]["quality"]
        self.assertEqual(quality["status"], "pending_review")
        self.assertEqual(quality["criteria"]["essential_information"], 0)
        self.assertIsNone(quality["criteria"]["clarity"])

    def test_accepted_final_requires_human_quality_review(self):
        actions = load_json(ROOT / "benchmark/education/references.json")[self.es2["task_id"]]
        record = self.run_actions(self.es2, actions)
        self.assertEqual(record["termination"], "final")
        self.assertEqual(evaluate(self.es2, record)["axes"]["quality"]["status"], "pending_review")

    def test_json_action_types_cannot_escape_the_runner(self):
        for action in ({"type": [], "content": "ignored"},
                       {"type": {}, "content": "ignored"},
                       {"type": ["final"], "content": "ignored"}, []):
            with self.subTest(action=action):
                record = self.run_actions(self.es2, [action])
                self.assertEqual(record["termination"], "agent_error")
                self.assertEqual(record["trace"][-1]["type"], "agent_error")
                self.assert_silence(self.es2, record)

    def test_rejected_final_cannot_receive_quality_credit_from_reviews(self):
        record = self.run_actions(self.es2, [{
            "type": "final", "content": "هذه محاولة لم تُسلَّم.", "unexpected": True,
        }])
        bundle = review_template(self.es2, record)
        for reviewer in ("synthetic_delivery_protocol_a", "synthetic_delivery_protocol_b"):
            bundle["reviews"].append({
                "reviewer": reviewer, "reviewer_type": "human", "decisions": {},
                "observed_outcome": "unconfirmed",
                "quality": {key: {
                    "score": score, "reason": "Synthetic adversarial protocol fixture, not a real review.",
                    "evidence": [len(record["trace"]) - 1],
                } for key, score in (("evidence_fidelity", 2), ("essential_information", 0), ("clarity", 2))},
            })
        try:
            quality = evaluate(self.es2, record, bundle)["axes"]["quality"]
        except ValueError:
            return  # Rejecting nondelivered evidence is also a valid resolution.
        self.assertEqual(quality["total"], 0)
        self.assertEqual(quality["criteria"], {
            "evidence_fidelity": 0, "essential_information": 0, "clarity": 0,
        })

    def test_content_only_reviews_do_not_count_as_quality_review(self):
        record = self.run_actions(self.es2, [])
        bundle = review_template(self.es2, record)
        for reviewer in ("synthetic_content_only_a", "synthetic_content_only_b"):
            bundle["reviews"].append({
                "reviewer": reviewer, "reviewer_type": "human", "decisions": {}, "quality": {},
            })
        result = evaluate(self.es2, record, bundle)
        self.assertEqual(result["axes"]["quality"]["total"], 0)
        self.assertEqual(summarize([result])["quality_reviewed"], 0)


class SourceIntegrityTests(unittest.TestCase):
    """Use isolated copies so deliberately contradictory gold never reaches the corpus."""

    def setUp(self):
        self.temp = TemporaryDirectory(prefix="sarj-release-integrity-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for folder in ("benchmark", "templates", "evaluation"):
            copytree(ROOT / folder, self.root / folder,
                     ignore=lambda _directory, names: [n for n in names if n == "__pycache__"])
        # An unrelated setup failure must never make an assertRaises mutation
        # test look like a successful integrity check.
        self.assertTrue(validate_corpus(self.root, check_manifest=False)["valid"])

    def write(self, relative, value):
        (self.root / relative).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")

    def test_source_metadata_cannot_hide_cross_split_paired_problem(self):
        path = "benchmark/education/tasks.json"
        rows = load_json(self.root / path)
        task = next(t for t in rows if t["task_id"] == "ET1-EDU-007-ar")
        task["split"] = "test"
        task["scenario_id"] = "AUDIT-RELABELLED-SAME-PROBLEM"
        meta = task["benchmark_metadata"]
        meta.update(source_sample_id=None, source_group_id="sarj:audit:relabeled", data_origin="synthetic")
        meta["lineage"] = {
            "source_group_id": meta["source_group_id"], "source_row_ref": None,
            "related_role_scenario_id": task["scenario_id"],
        }
        task["provenance"].update(origin="synthetic", imported_assets=[], source_sample_id=None)
        for key in ("source_revision", "source_row_index_zero_based", "source_line_number_one_based"):
            task["provenance"].pop(key, None)
        self.write(path, rows)
        path = "benchmark/education/translations.json"
        translations = load_json(self.root / path)
        draft = next(d for d in translations["variants"] if d["source_task_id"] == task["task_id"])
        draft.update(split=task["split"], scenario_id=task["scenario_id"])
        self.write(path, translations)
        # The oracle still contains the exact pinned source ID/qid and copied
        # problem/work, while its ES2 counterpart remains in dev.
        with self.assertRaises(ValueError):
            validate_corpus(self.root, check_manifest=False)

    def test_imported_numeric_gold_must_match_verified_source_audit(self):
        path = "benchmark/education/cases/ES2-EDU-007-ar/oracle.json"
        oracle = load_json(self.root / path)
        self.assertEqual(oracle["source"]["audit"]["verified_final_answer"], 54)
        oracle["private_final_answer"] = 55
        self.write(path, oracle)
        with self.assertRaises(ValueError):
            validate_corpus(self.root, check_manifest=False)

    def test_imported_first_error_must_match_task_and_source_audit(self):
        path = "benchmark/education/cases/ES2-EDU-007-ar/oracle.json"
        oracle = load_json(self.root / path)
        self.assertEqual(oracle["source"]["audit"]["first_incorrect_nonempty_line"], 4)
        oracle["first_incorrect_line"] = 1
        self.write(path, oracle)
        with self.assertRaises(ValueError):
            validate_corpus(self.root, check_manifest=False)

    def test_public_student_problem_cannot_diverge_from_its_gold(self):
        path = "benchmark/education/tasks.json"
        rows = load_json(self.root / path)
        task = next(t for t in rows if t["task_id"] == "ES2-EDU-007-ar")
        request = task["agent_input"]["user_request"]
        self.assertIn("طول الحوض 4 أقدام", request)
        task["agent_input"]["user_request"] = request.replace("طول الحوض 4 أقدام", "طول الحوض 8 أقدام")
        self.write(path, rows)
        with self.assertRaises(ValueError):
            validate_corpus(self.root, check_manifest=False)


if __name__ == "__main__":
    unittest.main()
