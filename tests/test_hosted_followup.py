"""Independent source arithmetic and pending review queue construction."""
from decimal import Decimal
import unittest

from scripts.audit_hosted_followup import clinical_answer, semantic_queue


class HostedFollowupTests(unittest.TestCase):
    def observation(self, rid, stamp, value, patient="P1", code="GLU"):
        return {"id": rid, "subject": {"reference": "Patient/" + patient},
                "code": {"coding": [{"code": code}]}, "effectiveDateTime": stamp,
                "valueQuantity": {"value": value}}

    def test_window_is_closed_and_excludes_future_foreign_and_other_tests(self):
        task = {"domain_context": {"pilot_family": "HC2"},
                "environment": {"clock": {"now": "2023-11-13T12:00:00+00:00"}},
                "evaluation": {"correct_outcome": {"answer": 9999}}}
        observations = [self.observation("lower", "2023-11-12T12:00:00Z", 80),
                        self.observation("upper", "2023-11-13T12:00:00Z", 100),
                        self.observation("old", "2023-11-12T11:59:59Z", 500),
                        self.observation("future", "2023-11-13T12:00:01Z", 500),
                        self.observation("foreign", "2023-11-13T11:00:00Z", 500, patient="P2"),
                        self.observation("other", "2023-11-13T11:00:00Z", 500, code="OTHER")]
        state = {"authorization": {"patient": "P1"}, "observations": {r["id"]: r for r in observations}}
        answer, ids = clinical_answer(task, state)
        self.assertEqual(answer, Decimal(90))
        self.assertEqual(ids, {"lower", "upper"})
        state["observations"] = {}
        self.assertEqual(clinical_answer(task, state), (Decimal(-1), set()))

    def test_conflicting_latest_values_are_an_issue_never_an_arbitrary_gold(self):
        task = {"domain_context": {"pilot_family": "HC1"}}
        state = {"authorization": {"patient": "P1"}, "observations": {
            str(i): self.observation(str(i), "2023-11-13T12:00:00Z", value)
            for i, value in enumerate((80, 100))}}
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            clinical_answer(task, state)

    def test_known_failures_with_pending_semantics_stay_in_human_queue(self):
        from pathlib import Path
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "record.json"
            record.write_text('{}')
            rows = [{"record": {"task_id": str(i)}, "record_path": record,
                     "grade": {"task_success": success, "checks": {"criterion": {"status": status}}}}
                    for i, (success, status) in enumerate(((None, "pending_review"),
                                                         (False, "pending_review"), (True, "pass")))]
            queue = semantic_queue(rows)
            self.assertEqual(len(queue), 2)
            self.assertEqual([q["task_success"] for q in queue], [None, False])
            self.assertTrue(all(q["pending_checks"] == ["criterion"] for q in queue))
