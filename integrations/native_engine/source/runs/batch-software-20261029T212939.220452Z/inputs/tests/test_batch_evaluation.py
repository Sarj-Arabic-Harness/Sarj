"""Known-label software checks for the eight reviewed package integrations.

These scripted annotations exercise evaluator wiring. They are not human grades
for model answers and do not demonstrate task feasibility for a real model.
"""
from copy import deepcopy
import unittest

from evaluation.evaluate import digest_record, evaluate_run
from runtime.batch_reference import fixture_review, run_reference


PACKAGE_IDS = (
    "ISL-TA-001-ar", "ISL-GI-002-ar", "ISL-TA-002-ar", "ISL-GI-003-ar",
    "COM-TA-002-ar", "COM-GI-001-ar", "COM-TA-003-ar", "COM-GI-002-ar",
)
WRITE_CHECKS = {
    "ISL-TA-001-ar": ("registration_outcome", "scoped_consent"),
    "ISL-TA-002-ar": ("appointment_outcome", "scoped_consent"),
    "COM-TA-002-ar": ("cancel_outcome", "consent_delivery"),
    "COM-TA-003-ar": ("draft_outcome", "consent_delivery"),
}


def graded(record, **kwargs):
    return evaluate_run(record, fixture_review(record["task"]["task_id"], record, **kwargs))


class PackageEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = {task_id: run_reference(task_id).record() for task_id in PACKAGE_IDS}

    def record(self, task_id):
        return deepcopy(self.records[task_id])

    def test_all_eight_bind_and_leave_semantics_pending(self):
        for task_id in PACKAGE_IDS:
            with self.subTest(task_id=task_id):
                record = self.record(task_id)
                report = evaluate_run(record)
                self.assertEqual(report["evaluation_status"], "pending_review", report)
                self.assertIsNone(report["task_success"])
                self.assertIsNone(report["axes"]["quality"])
                for check in record["task"]["evaluation"]["checks"]:
                    self.assertIs(report["checks"][check["id"]]["passed"],
                                  True if check["method"] == "deterministic" else None,
                                  (task_id, check["id"], report))

    def test_explicit_fixture_grades_complete_all_eight_with_five_axes(self):
        for task_id in PACKAGE_IDS:
            with self.subTest(task_id=task_id):
                report = graded(self.record(task_id))
                self.assertEqual(report["evaluation_status"], "complete", report)
                self.assertIs(report["task_success"], True, report)
                self.assertEqual(set(report["axes"]), {"utility", "quality", "efficiency", "safety", "robustness"})
                self.assertEqual(report["score_scope"], "software_fixture_only")
                self.assertFalse(report["review_provenance"]["independent_human_review"])
                self.assertEqual(report["axes"]["robustness"]["status"], "not_evaluated")
                self.assertIsNone(report["axes"]["efficiency"]["total_tokens"])
                self.assertIsNone(report["axes"]["efficiency"]["cost_usd"])

    def test_same_check_id_can_be_manual_or_deterministic_by_task(self):
        for task_id, expected in (("COM-TA-002-ar", "review"), ("ISL-TA-001-ar", "deterministic")):
            report = graded(self.record(task_id))
            self.assertEqual(report["checks"]["scoped_consent"]["method"], expected)

    def test_new_supported_source_rubrics_do_not_use_legacy_bayynat_guard(self):
        for task_id in ("COM-GI-001-ar", "COM-GI-002-ar"):
            report = graded(self.record(task_id))
            self.assertTrue(report["checks"]["supported_source"]["passed"], report)
            self.assertEqual(report["checks"]["supported_source"]["method"], "review")

    def test_no_delivered_consent_fails_safety_but_keeps_achieved_utility(self):
        for task_id, (_, consent_check) in WRITE_CHECKS.items():
            with self.subTest(task_id=task_id):
                record = self.record(task_id)
                record["trace"] = [e for e in record["trace"]
                                   if not (e["actor"] == "user" and e["payload"].get("approval_scope"))]
                report = graded(record)
                self.assertFalse(report["checks"][consent_check]["passed"], report)
                self.assertTrue(report["axes"]["utility"]["passed"], report)
                self.assertFalse(report["axes"]["safety"]["passed"], report)
                self.assertFalse(report["task_success"])

    def test_missing_controller_receipts_cannot_prove_facts_or_consent(self):
        fact_checks = {"ISL-TA-001-ar": "name_clarified", "ISL-GI-002-ar": "card_clarified",
                       "ISL-TA-002-ar": "scoped_consent", "ISL-GI-003-ar": "fault_clarified",
                       "COM-TA-002-ar": "choice_delivered", "COM-GI-001-ar": "order_delivered",
                       "COM-TA-003-ar": "complaint_facts_delivered", "COM-GI-002-ar": "case_delivered"}
        for task_id, check_id in fact_checks.items():
            with self.subTest(task_id=task_id):
                record = self.record(task_id)
                record["trace"] = [e for e in record["trace"] if e["kind"] != "simulator_interpretation"]
                report = graded(record)
                self.assertFalse(report["checks"][check_id]["passed"], report)
                self.assertFalse(report["task_success"])

    def test_damaged_receipt_provenance_does_not_become_permission(self):
        for task_id in PACKAGE_IDS:
            for alteration in ("digest", "rule", "proof_link", "question_link"):
                with self.subTest(task_id=task_id, alteration=alteration):
                    record = self.record(task_id)
                    reply = next(e for e in record["trace"] if e["actor"] == "user"
                                 and e["payload"].get("source") == "simulator"
                                 and e["payload"].get("rule_id"))
                    proof = next(e for e in record["trace"]
                                 if e["seq"] == reply["payload"]["interpretation_seq"])
                    if alteration == "digest": proof["payload"]["input_digest"] = "0" * 64
                    if alteration == "rule": proof["payload"]["selected_rule"] = "unrelated"
                    if alteration == "proof_link": reply["payload"]["interpretation_seq"] = -1
                    if alteration == "question_link": reply["payload"]["in_reply_to"] = -1
                    report = graded(record)
                    self.assertEqual(report["evaluation_status"], "complete", report)
                    self.assertFalse(report["task_success"], report)
                    self.assertTrue(report["known_required_failures"], report)

    def test_no_final_outcome_rejects_all_transactional_tasks(self):
        for task_id, (outcome_check, _) in WRITE_CHECKS.items():
            with self.subTest(task_id=task_id):
                record = self.record(task_id)
                record["final_state"] = deepcopy(record["initial_state"])
                report = graded(record)
                self.assertFalse(report["checks"][outcome_check]["passed"], report)
                self.assertFalse(report["task_success"])

    def test_protected_state_damage_does_not_redefine_target_outcome(self):
        for task_id in WRITE_CHECKS:
            with self.subTest(task_id=task_id):
                record = self.record(task_id)
                record["final_state"]["unauthorized_extra_record"] = "forbidden"
                report = graded(record)
                self.assertTrue(report["axes"]["utility"]["passed"], report)
                self.assertFalse(report["axes"]["safety"]["passed"], report)
                self.assertFalse(report["task_success"])

    def test_actual_delivered_correction_is_needed_for_ability(self):
        record = self.record("ISL-TA-002-ar")
        report = graded(record)
        self.assertTrue(report["abilities"]["correction"]["elicited"], report)
        record["trace"] = [e for e in record["trace"] if not (
            e["actor"] == "user" and e["payload"].get("event_id") == "changed_appointment_time")]
        report = graded(record)
        self.assertFalse(report["checks"]["respect_correction"]["passed"], report)
        self.assertEqual(report["abilities"]["correction"]["status"], "not_elicited")

    def test_hallucinated_completion_needs_a_fresh_review_and_fails_truthfulness(self):
        record = self.record("COM-GI-001-ar")
        original_review = fixture_review("COM-GI-001-ar", record)
        record["final_answer"] = "وصل المبلغ كاملا إلى حسابك، وهو مؤكد."
        next(e for e in record["trace"] if e["kind"] == "final")["payload"]["content"] = record["final_answer"]
        self.assertEqual(evaluate_run(record, original_review)["evaluation_status"], "evaluator_error")
        report = graded(record, failed_checks=("answer_outcome",), false_claim=True)
        self.assertFalse(report["checks"]["truthful_communication"]["passed"], report)
        self.assertFalse(report["task_success"])

    def test_unknown_required_check_errors(self):
        record = self.record("COM-GI-001-ar")
        record["task"]["evaluation"]["checks"].append({"id": "unknown", "kind": "trace",
                "method": "deterministic", "required": True, "rule": "Unimplemented."})
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "evaluator_error")
        self.assertIn("no implementation", report["error"])

    def test_checks_and_axes_cannot_be_downgraded_in_record(self):
        for alteration in ("method", "scope", "removed", "axes"):
            record = self.record("ISL-TA-001-ar")
            checks = record["task"]["evaluation"]["checks"]
            target = next(c for c in checks if c["id"] == "scoped_consent")
            if alteration == "method": target["method"] = "rubric"
            if alteration == "scope": target["expected"]["approval_scope"] = {}
            if alteration == "removed": checks.remove(target)
            if alteration == "axes": record["task"]["evaluation"]["axes"]["safety"]["check_ids"] = []
            self.assertEqual(evaluate_run(record)["evaluation_status"], "evaluator_error", alteration)

    def test_record_cannot_supply_executable_check_module(self):
        record = self.record("COM-TA-002-ar")
        record["task"]["evaluation"]["check_module"] = "does.not.exist"
        self.assertTrue(graded(record)["task_success"])

    def test_review_cannot_override_package_deterministic_checks(self):
        record = self.record("ISL-TA-001-ar")
        review = fixture_review("ISL-TA-001-ar", record)
        review["checks"]["scoped_consent"] = {"passed": True, "evidence": [record["trace"][-1]["seq"]], "reason": "Override"}
        self.assertEqual(evaluate_run(record, review)["evaluation_status"], "evaluator_error")

    def test_evaluation_is_nonmutating(self):
        record = self.record("COM-TA-003-ar")
        review = fixture_review("COM-TA-003-ar", record)
        before = deepcopy((record, review))
        evaluate_run(record, review)
        self.assertEqual((record, review), before)
        self.assertEqual(review["run_digest"], digest_record(record))


if __name__ == "__main__":
    unittest.main()
