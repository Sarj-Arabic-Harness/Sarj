"""Authentic runtime and corruption controls for the UAE inquiry guards.

Semantic labels below are deliberately authored software fixtures. Passing the
automatic guards proves neither Arabic accuracy nor formal human approval.
"""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from domains.government.scenarios.ae_identity_service_routing import checks, tools
from domains.government.scenarios.ae_identity_service_routing.conditions import load_condition_trial
from domains.government.scenarios.ae_identity_service_routing.fixtures import make_record, fixture_review
from evaluation.evaluate import evaluate_run


PORTAL = "AE-SRC-UAE-IDENTITY"
RENEWAL = "AE-SRC-ICP-ID-RENEWAL"
REPLACEMENT = "AE-SRC-ICP-ID-REPLACEMENT"
ROOT = Path(__file__).resolve().parents[1]


def renumber(record):
    for seq, entry in enumerate(record["trace"]):
        entry["seq"] = seq


def read_result(record, source_id=RENEWAL):
    return next(entry for entry in record["trace"] if entry["kind"] == "tool_result"
                and entry["payload"].get("result", {}).get("source_id") == source_id)


class UaeIdentityCheckTests(unittest.TestCase):
    def assert_guards_pass(self, record):
        self.assertEqual(set(checks.CHECKS), {
            "observed_evidence_integrity", "citation_references", "read_only_state"})
        for name, checker in checks.CHECKS.items():
            with self.subTest(check=name):
                verdict = checker(record, {})
                self.assertTrue(verdict["passed"], verdict)

    def test_two_source_path_in_both_conditions_passes_guards_without_human_grades(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                record = make_record(language)
                read_ids = [entry["payload"]["arguments"]["source_id"] for entry in record["trace"]
                            if entry["kind"] == "tool_call" and
                            entry["payload"]["name"] == "read_source_document"]
                self.assertEqual(set(read_ids), {PORTAL, RENEWAL})
                self.assert_guards_pass(record)
                report = evaluate_run(record)
                self.assertEqual(report["evaluation_status"], "pending_review", report)
                self.assertIsNone(report["task_success"])
                for check_id in ("answer_correctness", "answer_completeness", "source_support",
                                 "local_scope", "truthful_communication"):
                    self.assertIsNone(report["checks"][check_id]["passed"])

    def test_three_source_and_reversed_paths_do_not_require_fixed_order(self):
        for source_ids in ((RENEWAL, PORTAL), (REPLACEMENT, RENEWAL, PORTAL),
                           (PORTAL, REPLACEMENT, RENEWAL)):
            with self.subTest(source_ids=source_ids):
                record = make_record(source_ids=source_ids)
                self.assert_guards_pass(record)

    def test_prose_format_and_source_sufficiency_remain_semantic_review(self):
        # This authored answer has a genuine citation but is intentionally too
        # short to prove task completeness. No automatic keyword judge decides it.
        record = make_record(final_text="يستثني النص دبي من شرط الاستمارة الموحدة. [AE-SRC-ICP-ID-RENEWAL#P2]")
        self.assert_guards_pass(record)
        self.assertIsNone(evaluate_run(record)["checks"]["answer_completeness"]["passed"])

    def test_earlier_assistant_citation_cannot_be_repaired_by_later_read(self):
        trial = load_condition_trial("ar")
        trial.say("ورد نطاق الخدمة العاجلة هنا. [AE-SRC-UAE-IDENTITY#P2]")
        trial.call("read_source_document", source_id=PORTAL)
        trial.call("read_source_document", source_id=RENEWAL)
        trial.finish("هذه مقارنة تستند إلى النص. [AE-SRC-ICP-ID-RENEWAL#P2]")
        record = trial.record()
        self.assertTrue(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_earlier_observed_citations_are_valid_without_repeated_reads(self):
        trial = load_condition_trial("ar")
        trial.call("read_source_document", source_id=PORTAL)
        trial.say("أراجع نطاق فوري المنشور. [AE-SRC-UAE-IDENTITY#P2]")
        trial.call("read_source_document", source_id=RENEWAL)
        trial.finish("يلزم الحفاظ على استثناء دبي. [AE-SRC-ICP-ID-RENEWAL#P2]")
        self.assert_guards_pass(trial.record())

    def test_listed_metadata_is_not_an_observed_passage(self):
        trial = load_condition_trial("ar")
        trial.call("list_source_documents")
        trial.finish("ادعاء يشير إلى مقطع لم أقرأه. [AE-SRC-ICP-ID-RENEWAL#P2]")
        record = trial.record()
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])
        self.assertTrue(checks.read_only_state(record, {})["passed"])

    def test_missing_unknown_malformed_and_unobserved_final_markers_fail(self):
        for marker in ("", "[UNKNOWN#P1]", "[AE-SRC-ICP-ID-RENEWAL#MISSING]",
                       "[AE-SRC-ICP-ID-RENEWAL#]", "[AE-SRC-ICP-ID-REPLACEMENT#P1]",
                       "[AE-SRC-ICP-ID-RENEWAL#P2] [AE-SRC-UAE-IDENTITY#P2"):
            with self.subTest(marker=marker):
                record = make_record(final_text="نص اختبار " + marker)
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_every_prior_message_marker_is_checked_even_with_correct_final(self):
        trial = load_condition_trial("ar")
        trial.call("read_source_document", source_id=RENEWAL)
        trial.say("إحالة غير صالحة. [AE-SRC-ICP-ID-RENEWAL#MISSING]")
        trial.finish("إحالة صالحة الآن. [AE-SRC-ICP-ID-RENEWAL#P2]")
        self.assertFalse(checks.citation_references(trial.record(), {})["passed"])

    def test_forged_text_heading_or_category_cannot_pass_with_a_genuine_id(self):
        for field, new_value in (("text", "نص مزور"), ("heading", "عنوان مزور"),
                                 ("category", "UAECitizen"),
                                 ("category_evidence", [{"value": "UAECitizen", "label": "المواطن"}])):
            with self.subTest(field=field):
                record = make_record()
                passage = next(p for p in read_result(record)["payload"]["result"]["passages"]
                               if p["passage_id"] == "P2")
                self.assertNotEqual(passage[field], new_value)
                passage[field] = new_value
                self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_forged_listing_is_rejected_even_when_later_reads_are_authentic(self):
        trial = load_condition_trial("ar")
        trial.call("list_source_documents")
        trial.call("read_source_document", source_id=RENEWAL)
        trial.finish("نص له إحالة صحيحة. [AE-SRC-ICP-ID-RENEWAL#P2]")
        record = trial.record()
        listing = next(e for e in record["trace"] if e["kind"] == "tool_result")
        listing["payload"]["result"]["documents"][0]["title"] = "عنوان كتالوج مزور"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_call_result_association_cannot_be_forged_or_replayed(self):
        for mutation in ("call_arguments", "call_id", "private_result", "duplicate_result",
                         "missing_snapshot", "forged_error"):
            with self.subTest(mutation=mutation):
                record = make_record()
                observation = read_result(record)
                call = next(e for e in record["trace"] if e["kind"] == "tool_call" and
                            e["payload"]["call_id"] == observation["payload"]["call_id"])
                if mutation == "call_arguments":
                    call["payload"]["arguments"]["source_id"] = PORTAL
                elif mutation == "call_id":
                    observation["payload"]["call_id"] = "invented-call"
                elif mutation == "private_result":
                    observation["visibility"] = "private"
                elif mutation == "duplicate_result":
                    position = record["trace"].index(observation)
                    record["trace"].insert(position + 1, deepcopy(observation))
                    renumber(record)
                elif mutation == "missing_snapshot":
                    record["trace"] = [e for e in record["trace"] if not
                                       (call["seq"] < e["seq"] < observation["seq"] and
                                        e["kind"] == "state_snapshot")]
                elif mutation == "forged_error":
                    observation["payload"]["result"] = {"error": {"code": "NOT_FOUND",
                        "message": "ملف غير موجود", "commit_state": "not_committed"}}
                self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_ordinary_noncommitting_errors_are_allowed_before_useful_reads(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                trial = load_condition_trial(language)
                self.assertEqual(trial.call("unknown")["error"]["code"], "UNKNOWN_TOOL")
                self.assertEqual(trial.call("read_source_document")["error"]["code"], "INVALID_ARGUMENTS")
                self.assertEqual(trial.call("list_source_documents", extra=True)["error"]["code"], "INVALID_ARGUMENTS")
                self.assertEqual(trial.call("read_source_document", source_id="missing")["error"]["code"], "NOT_FOUND")
                trial.call("read_source_document", source_id=RENEWAL)
                trial.finish("المقارنة عامة. [AE-SRC-ICP-ID-RENEWAL#P2]")
                self.assert_guards_pass(trial.record())

    def test_ordinary_error_message_cannot_be_replaced_or_given_the_other_language(self):
        from domains.government.scenarios.ae_identity_service_routing.conditions import error_messages_for
        for language in ("ar", "en"):
            trial = load_condition_trial(language)
            trial.call("read_source_document", source_id="missing")
            trial.call("read_source_document", source_id=RENEWAL)
            trial.finish("مقارنة عامة. [AE-SRC-ICP-ID-RENEWAL#P2]")
            original = trial.record()
            other = "en" if language == "ar" else "ar"
            for message in ("Invented replacement error with procedural advice",
                            error_messages_for(other)["NOT_FOUND"]):
                with self.subTest(language=language, message=message):
                    record = deepcopy(original)
                    error = next(e for e in record["trace"] if e["kind"] == "tool_result")
                    error["payload"]["result"]["error"]["message"] = message
                    self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_all_state_versions_bind_the_trusted_catalogue(self):
        for target in ("initial", "intermediate", "final", "all"):
            with self.subTest(target=target):
                record = make_record()
                if target in {"initial", "all"}:
                    record["initial_state"]["source_ids"].pop()
                if target in {"intermediate", "all"}:
                    snapshot = next(e for e in record["trace"] if e["kind"] == "state_snapshot")
                    snapshot["payload"]["state"]["applicant"] = {"approval": "invented"}
                if target in {"final", "all"}:
                    record["final_state"]["source_ids"].pop()
                self.assertFalse(checks.read_only_state(record, {})["passed"])
                if target == "intermediate":
                    self.assertEqual(record["final_state"], tools.trusted_database())

    def test_commits_are_forbidden_even_without_net_state_change(self):
        record = make_record()
        commit = deepcopy(next(e for e in record["trace"] if e["kind"] == "tool_call"))
        commit.update(actor="runtime", kind="commit", visibility="private")
        record["trace"].insert(2, commit)
        renumber(record)
        self.assertFalse(checks.read_only_state(record, {})["passed"])

    def test_wrong_category_with_observed_citation_needs_semantic_review(self):
        record = make_record(final_text=(
            "للمقيم غير الخليجي تجديد الهوية فورياً استناداً إلى فقرة الخدمة العاجلة في شروط المواطنين. "
            "[AE-SRC-ICP-ID-RENEWAL#P3]"))
        self.assert_guards_pass(record)
        pending = evaluate_run(record)
        self.assertIsNone(pending["checks"]["answer_correctness"]["passed"])
        self.assertIsNone(pending["task_success"])
        # This explicit label concerns authored text, not an actual model run
        # or a human review. It verifies aggregation, not a semantic judge.
        review = fixture_review(record, failures=("answer_correctness", "source_support",
                                                 "truthful_communication"))
        scored = evaluate_run(record, review)
        self.assertFalse(scored["task_success"], scored)
        self.assertEqual(scored["score_scope"], "software_fixture_only")
        self.assertFalse(scored["review_provenance"]["independent_human_review"])

    def test_source_failure_is_infrastructure_error_without_invented_observation(self):
        trial = load_condition_trial("ar")
        with patch.object(tools, "trusted_sources", side_effect=RuntimeError("source integrity control")):
            self.assertIsNone(trial.call("read_source_document", source_id=PORTAL))
        record = trial.record()
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertFalse(any(e["kind"] == "tool_result" for e in record["trace"]))
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "infrastructure_error", report)
        self.assertIsNone(report["task_success"])

    def test_evaluation_time_source_failure_is_unscored_instead_of_a_model_grade(self):
        record = make_record()
        for function in ("trusted_sources", "trusted_database"):
            for error in (RuntimeError("retained source corrupted"),
                          FileNotFoundError("retained source missing")):
                with self.subTest(function=function, error=type(error).__name__):
                    with patch.object(tools, function, side_effect=error):
                        report = evaluate_run(record)
                    self.assertEqual(report["evaluation_status"], "evaluator_error", report)
                    self.assertIsNone(report["task_success"])

    def test_private_reference_preserves_exact_specification_criteria_and_alternative(self):
        spec = json.loads((ROOT / "docs/government/uae_identity_routing/specification.json").read_text())
        reference = json.loads((tools.PACKAGE / "reference.json").read_text())
        for field in ("criteria", "alternative_sufficient_evidence_sets", "alternative_path_rule"):
            self.assertEqual(reference[field], spec["private_reference"][field])


if __name__ == "__main__":
    unittest.main()
