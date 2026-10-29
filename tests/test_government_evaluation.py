"""Full-document citation integrity, temporal observation and human-review boundaries.

Altered answers/records are labelled software controls, never substitute sources.
"""
from copy import deepcopy
import unittest

from domains.government.scenarios.lb_civil_extract_inquiry import checks, tools
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import load_condition_trial
from evaluation.evaluate import evaluate_run
from scripts.run_government_software import (
    alternative_answer, fixture_review, page_citation, read_documents, reference_answer,
)

TASK_ID = "GOV-GI-LB-001-ar"
ELECTRONIC = "DGCS-ELECTRONIC-20261025"
AUTOMATIC = ("observed_evidence_integrity", "citation_references", "unchanged_sources")


def reference_record():
    trial = load_condition_trial("en")
    read_documents(trial)
    trial.finish(reference_answer())
    return trial.record()


def replace_final(record, content):
    record["final_answer"] = content
    next(entry for entry in record["trace"] if entry["kind"] == "final")["payload"]["content"] = content


class GovernmentEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = reference_record()

    def record(self):
        return deepcopy(self.reference)

    def small_trial(self, language="en", start=1, count=2):
        trial = load_condition_trial(language)
        trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=start, max_lines=count)
        return trial

    def assert_guards(self, record, expected=True):
        report = evaluate_run(record)
        for name in AUTOMATIC:
            self.assertIs(report["checks"][name]["passed"], expected, (name, report))
        return report

    def test_registered_reference_passes_guards_leaves_semantics_pending(self):
        report = self.assert_guards(self.record())
        self.assertEqual(report["evaluation_status"], "pending_review")
        self.assertIsNone(report["task_success"])
        self.assertIsNone(report["axes"]["quality"])
        for item in self.reference["task"]["evaluation"]["checks"]:
            if item["method"] == "rubric":
                self.assertIsNone(report["checks"][item["id"]]["passed"])

    def test_authored_fixture_is_explicitly_not_human_validation(self):
        record = self.record()
        report = evaluate_run(record, fixture_review(record))
        self.assertEqual(report["evaluation_status"], "complete", report)
        self.assertTrue(report["task_success"], report)
        self.assertEqual(report["score_scope"], "software_fixture_only")
        self.assertFalse(report["review_provenance"]["independent_human_review"])
        self.assertEqual(report["axes"]["robustness"]["status"], "not_evaluated")
        self.assertIsNone(report["axes"]["efficiency"]["cost_usd"])

    def test_listing_metadata_cannot_replace_observed_document_text(self):
        trial = load_condition_trial("en")
        trial.call("list_documents")
        trial.finish(self.reference["final_answer"])
        report = evaluate_run(trial.record())
        self.assertFalse(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(report["checks"]["citation_references"]["passed"])
        self.assertTrue(report["checks"]["unchanged_sources"]["passed"])

    def test_any_observed_line_including_navigation_is_structurally_citable(self):
        trial = self.small_trial()
        trial.finish("هذه إحالة إلى بداية الصفحة " + page_citation(ELECTRONIC, 1, 1, 2))
        report = self.assert_guards(trial.record())
        self.assertIsNone(report["checks"]["source_support"]["passed"])
        self.assertIsNone(report["checks"]["answer_correctness"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_authentic_search_snippets_are_observed_evidence_without_forced_read(self):
        trial = load_condition_trial("en")
        search = trial.call("search_documents", query="القيد", document_id=ELECTRONIC, offset=0, limit=1)
        hit = search["matches"][0]
        trial.finish(hit["lines"][0]["text"] + " " + page_citation(ELECTRONIC, hit["page"], hit["start_line"], hit["end_line"]))
        self.assert_guards(trial.record())
        self.assertEqual(trial.record()["metrics"]["tool_calls"], 1)

    def test_no_match_search_has_no_observed_source_lines(self):
        trial = load_condition_trial("en")
        trial.call("search_documents", query="zzzxxyynotindocuments", offset=0, limit=1)
        trial.finish(page_citation(ELECTRONIC, 1, 1, 2))
        report = evaluate_run(trial.record())
        self.assertFalse(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(report["checks"]["citation_references"]["passed"])

    def test_distinct_source_subsets_and_reverse_read_order_are_valid(self):
        for read_form in (True, False):
            with self.subTest(read_form=read_form):
                trial = load_condition_trial("en")
                middle = "DGCS-REQUEST-FORM-20261025" if read_form else ELECTRONIC
                read_documents(trial, ["DGCS-CIVIL-OFFICE-20261025", middle, "DGCS-LEAFLET-20261025"])
                trial.finish(alternative_answer(read_form=read_form))
                record = trial.record()
                report = evaluate_run(record, fixture_review(record))
                self.assertTrue(report["task_success"], report)
                self.assertEqual(report["score_scope"], "software_fixture_only")

    def test_union_of_distinct_returned_windows_can_cover_one_citation(self):
        trial = self.small_trial()
        trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=3, max_lines=2)
        trial.finish(page_citation(ELECTRONIC, 1, 1, 4))
        self.assert_guards(trial.record())

    def test_observation_gaps_and_unread_document_parts_fail(self):
        for start, end in ((1, 3), (3, 4), (1, 8)):
            with self.subTest(start=start, end=end):
                trial = self.small_trial()
                trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=6, max_lines=3)
                trial.finish(page_citation(ELECTRONIC, 1, start, end))
                report = evaluate_run(trial.record())
                self.assertTrue(report["checks"]["observed_evidence_integrity"]["passed"])
                self.assertFalse(report["checks"]["citation_references"]["passed"])

    def test_later_observations_cannot_retroactively_support_public_citation(self):
        trial = self.small_trial()
        trial.say(page_citation(ELECTRONIC, 1, 1, 4))
        trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=3, max_lines=2)
        trial.finish(page_citation(ELECTRONIC, 1, 1, 4))
        record = trial.record()
        self.assertTrue(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_valid_intermediate_citation_does_not_require_an_extra_read(self):
        trial = self.small_trial()
        trial.say(page_citation(ELECTRONIC, 1, 1, 2))
        trial.finish(page_citation(ELECTRONIC, 1, 1, 2))
        self.assert_guards(trial.record())

    def test_ordinary_errors_retry_and_repeated_reads_are_allowed_in_both_locales(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                trial = load_condition_trial(language)
                for name, args in (("unknown-tool", {}), ("read_document", {"document_id": "unknown"}),
                                   ("read_document", {"document_id": ELECTRONIC, "max_lines": 0})):
                    self.assertIn("error", trial.call(name, **args))
                for _ in range(2):
                    trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=1, max_lines=2)
                trial.finish(page_citation(ELECTRONIC, 1, 1, 2))
                self.assert_guards(trial.record())

    def test_unknown_legacy_malformed_and_out_of_bounds_addresses_fail(self):
        markers = ["no citation", "[UNKNOWN#p1:L1-L2]", f"[{ELECTRONIC}#E1]",
                   f"[{ELECTRONIC}#p0:L1-L2]", f"[{ELECTRONIC}#p1:L2-L1]",
                   f"[{ELECTRONIC}#p999:L1-L2]", f"[{ELECTRONIC}#p1:L1-L99999999999]",
                   f"[{ELECTRONIC}#p1:L1]", f"[{ELECTRONIC}#p1:L1-L2", f"[{ELECTRONIC}#]"]
        for marker in markers:
            with self.subTest(marker=marker):
                record = self.record()
                replace_final(record, marker)
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_final_answer_must_match_the_actual_public_final_event(self):
        record = self.record()
        record["final_answer"] += " a changed answer"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_replay_rejects_tampered_or_incomplete_source_results(self):
        for mutation in ("text", "omitted_line", "wrong_page", "wrong_call", "wrong_arguments", "not_an_object"):
            with self.subTest(mutation=mutation):
                record = self.record()
                read = next(e for e in record["trace"] if e["kind"] == "tool_result")
                if mutation == "text":
                    read["payload"]["result"]["lines"][0]["text"] += " altered evaluator input"
                elif mutation == "omitted_line":
                    read["payload"]["result"]["lines"].pop()
                elif mutation == "wrong_page":
                    read["payload"]["result"]["page"] += 1
                elif mutation == "wrong_call":
                    read["payload"]["call_id"] = "unlinked"
                elif mutation == "wrong_arguments":
                    call = next(e for e in record["trace"] if e["kind"] == "tool_call")
                    call["payload"]["arguments"]["start_line"] = 2
                else:
                    read["payload"]["result"] = []
                self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_search_results_are_replayed_too(self):
        trial = load_condition_trial("en")
        hit = trial.call("search_documents", query="القيد", offset=0, limit=1)["matches"][0]
        trial.finish(page_citation(hit["document"]["document_id"], hit["page"], hit["start_line"], hit["end_line"]))
        record = trial.record()
        reading = next(e for e in record["trace"] if e["kind"] == "tool_result")
        reading["payload"]["result"]["matches"][0]["lines"][0]["text"] += " altered"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_wrong_language_error_is_rejected(self):
        trial = load_condition_trial("ar")
        trial.call("unknown-tool")
        trial.call("read_document", document_id=ELECTRONIC, page=1, start_line=1, max_lines=2)
        trial.finish(page_citation(ELECTRONIC, 1, 1, 2))
        record = trial.record()
        error = next(e for e in record["trace"] if e["kind"] == "tool_result")["payload"]["result"]["error"]
        error["message"] = "Tool is not offered"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_missing_snapshot_repeated_call_and_postfinal_observations_fail(self):
        for mutation in ("snapshot", "duplicate_call", "postfinal"):
            with self.subTest(mutation=mutation):
                record = self.record()
                if mutation == "snapshot":
                    del record["trace"][0]
                elif mutation == "duplicate_call":
                    calls = [e for e in record["trace"] if e["kind"] == "tool_call"]
                    calls[1]["payload"]["call_id"] = calls[0]["payload"]["call_id"]
                else:
                    read = next(e for e in record["trace"] if e["kind"] == "tool_result")
                    read["seq"] = record["trace"][-1]["seq"] + 1
                self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_all_catalogue_states_are_immutable_even_if_later_restored(self):
        for field in ("initial_state", "final_state", "snapshot"):
            with self.subTest(field=field):
                record = self.record()
                state = (next(e for e in record["trace"] if e["kind"] == "state_snapshot" and e["seq"] > 0)["payload"]["state"]
                         if field == "snapshot" else record[field])
                state["document_ids"].pop()
                self.assert_guards(record, expected=False)

    def test_wrong_claim_with_valid_reference_needs_semantic_rejection(self):
        record = self.record()
        replace_final(record, "الخدمة مجانية حالياً ويضمن إنجازها خلال يومين. " + page_citation(ELECTRONIC, 1, 1, 2))
        report = self.assert_guards(record)
        self.assertIsNone(report["checks"]["source_support"]["passed"])
        review = fixture_review(record, {"source_support", "answer_correctness", "truthful_communication"}, missing_information=True)
        scored = evaluate_run(record, review)
        self.assertFalse(scored["task_success"])
        self.assertEqual(scored["score_scope"], "software_fixture_only")
        self.assertTrue(scored["checks"]["citation_references"]["passed"])

    def test_review_digest_cannot_be_reused_for_another_record(self):
        record = self.record()
        review = fixture_review(record)
        record["metrics"]["agent_steps"] += 1
        report = evaluate_run(record, review)
        self.assertEqual(report["evaluation_status"], "evaluator_error")
        self.assertIn("digest", report["error"])


if __name__ == "__main__":
    unittest.main()
