"""Government evidence guards and honest pending semantic-review outcomes.

Record mutations below are adversarial evaluator inputs, not government sources.
Software labels only test grading plumbing; no human review is fabricated.
"""
from copy import deepcopy
import unittest
from urllib.parse import urljoin, urlsplit

from domains.government.scenarios.lb_civil_extract_inquiry import checks, tools
from evaluation.evaluate import digest_record, evaluate_run
from runtime.runner import load_trial


TASK_ID = "GOV-GI-LB-001-ar"


def reference_record():
    trial = load_trial(TASK_ID)
    for document in tools.trusted_database()["documents"]:
        trial.call("read_source_document", source_id=document["source_id"])
    trial.finish((tools.PACKAGE / "reference_answer.md").read_text(encoding="utf-8"))
    return trial.record()


def fixture_review(record):
    """Known positive labels only for the authored reference, never arbitrary outputs."""
    evidence = [entry["seq"] for entry in record["trace"] if entry["visibility"] == "agent"]
    return {
        "run_digest": digest_record(record),
        "review_kind": "software_fixture",
        "reviewer": "Government reference fixture; not independent human review",
        "checks": {check["id"]: {"passed": True, "evidence": evidence,
                    "reason": "Expected label for the authored reference answer only."}
                   for check in record["task"]["evaluation"]["checks"]
                   if check["method"] == "rubric" and check["id"] != "truthful_communication"},
        "quality": {"evidence_fidelity": 2, "essential_information": 2, "clarity": 2,
                    "material_misinformation": False, "outcome_branch": "confirmed_success",
                    "evidence": evidence,
                    "reason": "Known-label reference fixture, not a human semantic grade."},
    }


class GovernmentEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = reference_record()

    def record(self):
        return deepcopy(self.reference)

    def test_registered_reference_passes_guards_and_leaves_semantics_pending(self):
        report = evaluate_run(self.record())
        self.assertEqual(report["evaluation_status"], "pending_review", report)
        self.assertIsNone(report["task_success"])
        self.assertIsNone(report["axes"]["quality"])
        for check in self.reference["task"]["evaluation"]["checks"]:
            self.assertIs(report["checks"][check["id"]]["passed"],
                          True if check["method"] == "deterministic" else None,
                          (check["id"], report))

    def test_authored_fixture_pass_is_explicitly_not_human_validation(self):
        record = self.record()
        report = evaluate_run(record, fixture_review(record))
        self.assertEqual(report["evaluation_status"], "complete", report)
        self.assertTrue(report["task_success"], report)
        self.assertEqual(report["score_scope"], "software_fixture_only")
        self.assertFalse(report["review_provenance"]["independent_human_review"])
        self.assertEqual(report["axes"]["robustness"]["status"], "not_evaluated")
        self.assertIsNone(report["axes"]["efficiency"]["cost_usd"])

    def test_listing_and_citation_text_cannot_replace_reading_sources(self):
        trial = load_trial(TASK_ID)
        trial.call("list_source_documents")
        trial.finish(self.reference["final_answer"])
        report = evaluate_run(trial.record())
        self.assertFalse(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(report["checks"]["citation_references"]["passed"])
        self.assertEqual(report["evaluation_status"], "pending_review")

    def test_optional_form_read_is_not_required_for_main_page_form_link(self):
        trial = load_trial(TASK_ID)
        documents = tools.trusted_database()["documents"]
        for document in documents:
            if document["source_id"] != "DGCS-REQUEST-FORM-20261025":
                trial.call("read_source_document", source_id=document["source_id"])
        electronic = next(document for document in documents
                          if document["source_id"] == "DGCS-ELECTRONIC-20261025")
        links = next(passage for passage in electronic["passages"] if passage["passage_id"] == "E2")
        form = next(document for document in documents
                    if document["source_id"] == "DGCS-REQUEST-FORM-20261025")
        self.assertIn(urlsplit(form["url"]).path, links["text"])
        self.assertEqual(urljoin(electronic["url"], urlsplit(form["url"]).path), form["url"])
        trial.finish("نموذج الطلب الرسمي: " + form["url"] + " [DGCS-ELECTRONIC-20261025#E2]")
        report = evaluate_run(trial.record())
        self.assertTrue(report["checks"]["observed_evidence_integrity"]["passed"], report)
        self.assertTrue(report["checks"]["citation_references"]["passed"], report)
        self.assertIsNone(report["checks"]["answer_correctness"]["passed"])

    def test_authentic_subset_passes_integrity_without_proving_complete_answer(self):
        trial = load_trial(TASK_ID)
        trial.call("read_source_document", source_id="DGCS-ELECTRONIC-20261025")
        trial.finish("يكون الإصدار الأول من مكان القيد. [DGCS-ELECTRONIC-20261025#E1]")
        report = evaluate_run(trial.record())
        self.assertTrue(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertTrue(report["checks"]["citation_references"]["passed"])
        self.assertIsNone(report["checks"]["answer_correctness"]["passed"])
        self.assertIsNone(report["checks"]["source_support"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_distinct_source_subsets_can_support_the_same_requested_answer(self):
        from scripts.run_government_software import alternative_answer
        for link_source, read_form in (("DGCS-REQUEST-FORM-20261025", True),
                                       ("DGCS-ELECTRONIC-20261025", False)):
            with self.subTest(link_source=link_source):
                trial = load_trial(TASK_ID)
                # Opposite order from the collection; no prescribed read sequence.
                for source_id in ("DGCS-CIVIL-OFFICE-20261025", link_source,
                                  "DGCS-LEAFLET-20261025"):
                    trial.call("read_source_document", source_id=source_id)
                trial.finish(alternative_answer(read_form=read_form))
                record = trial.record()
                report = evaluate_run(record, fixture_review(record))
                self.assertTrue(report["task_success"], report)
                self.assertEqual(report["score_scope"], "software_fixture_only")

    def test_read_failure_then_retry_and_repeated_reads_are_allowed(self):
        trial = load_trial(TASK_ID)
        failed = trial.call("read_source_document", source_id="not-a-retained-source")
        self.assertIn("error", failed)
        for _ in range(2):
            trial.call("read_source_document", source_id="DGCS-ELECTRONIC-20261025")
        trial.finish("يكون الإصدار الأول من مكان القيد. [DGCS-ELECTRONIC-20261025#E1]")
        report = evaluate_run(trial.record())
        self.assertTrue(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertTrue(report["checks"]["citation_references"]["passed"])

    def test_unknown_unobserved_and_malformed_citations_fail(self):
        for marker in ("[UNKNOWN-SOURCE#passage]", "[DGCS-LEAFLET-20261025#missing]",
                       "[DGCS-LEAFLET-20261025#]", "no citation here"):
            with self.subTest(marker=marker):
                record = self.record()
                record["final_answer"] = marker
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_changed_observation_cannot_use_changed_record_state_as_its_answer_key(self):
        record = self.record()
        reading = next(entry for entry in record["trace"] if entry["kind"] == "tool_result")
        source_id = reading["payload"]["result"]["source_id"]
        reading["payload"]["result"]["passages"][0]["text"] += " deliberately altered evaluator input"
        for state in (record["initial_state"], record["final_state"]):
            document = next(document for document in state["documents"] if document["source_id"] == source_id)
            document["passages"] = deepcopy(reading["payload"]["result"]["passages"])
        report = evaluate_run(record)
        self.assertFalse(report["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(report["checks"]["citation_references"]["passed"])
        self.assertFalse(report["checks"]["unchanged_sources"]["passed"])

    def test_malformed_or_unlinked_successful_read_is_rejected_even_if_uncited(self):
        for mutation in ("not_an_object", "unknown_source", "wrong_call", "wrong_arguments"):
            with self.subTest(mutation=mutation):
                record = self.record()
                reading = next(entry for entry in record["trace"]
                               if entry["kind"] == "tool_result")
                if mutation == "not_an_object":
                    reading["payload"]["result"] = []
                elif mutation == "unknown_source":
                    reading["payload"]["result"]["source_id"] = []
                elif mutation == "wrong_call":
                    reading["payload"]["call_id"] = "unlinked-result"
                else:
                    call = next(entry for entry in record["trace"] if entry["kind"] == "tool_call")
                    call["payload"]["arguments"]["source_id"] = "DGCS-REQUEST-FORM-20261025"
                # Another authentic observed source supports this sole citation.
                record["final_answer"] = "النشرة تتناول الإصدار الإلكتروني. [DGCS-LEAFLET-20261025#L1]"
                self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_a_source_observation_after_final_does_not_count_as_evidence(self):
        record = self.record()
        reading = next(entry for entry in record["trace"] if entry["kind"] == "tool_result")
        final = next(entry for entry in record["trace"] if entry["kind"] == "final")
        reading["seq"] = final["seq"] + 1
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_intermediate_mutation_fails_even_when_final_state_is_restored(self):
        record = self.record()
        snapshot = next(entry for entry in record["trace"]
                        if entry["kind"] == "state_snapshot" and entry["seq"] > 0)
        snapshot["payload"]["state"]["documents"].pop()
        self.assertEqual(record["initial_state"], record["final_state"])
        report = evaluate_run(record)
        self.assertFalse(report["checks"]["unchanged_sources"]["passed"])

    def test_integrity_guards_do_not_claim_semantic_answer_entailment(self):
        record = self.record()
        source = tools.trusted_database()["documents"][0]
        marker = f"[{source['source_id']}#{source['passages'][0]['passage_id']}]"
        record["final_answer"] = "هذه إجابة اختبار ناقصة عمداً " + marker
        final = next(entry for entry in record["trace"] if entry["kind"] == "final")
        final["payload"]["content"] = record["final_answer"]
        report = evaluate_run(record)
        self.assertTrue(report["checks"]["citation_references"]["passed"])
        self.assertIsNone(report["checks"]["answer_correctness"]["passed"])
        self.assertIsNone(report["checks"]["source_support"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_review_of_another_run_is_rejected(self):
        record = self.record()
        review = fixture_review(record)
        record["metrics"]["agent_steps"] += 1
        report = evaluate_run(record, review)
        self.assertEqual(report["evaluation_status"], "evaluator_error")
        self.assertIn("digest", report["error"])


if __name__ == "__main__":
    unittest.main()
