"""Authored-control integrity and export, not automated Arabic/legal scoring."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.evaluate import digest_record
from scripts import run_morocco_silence_software as software
from scripts.grade_morocco_silence import verify_run_inputs


class MoroccoSilenceSoftwareTests(unittest.TestCase):
    def test_search_window_is_sufficient_observation_but_not_a_complete_answer(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                outcome = software.make_case("search_only_observation", language)
                passed, pending, fixture = software.assess_case("search_only_observation", outcome)
                self.assertTrue(passed)
                self.assertTrue(pending["checks"]["observed_evidence_integrity"]["passed"])
                self.assertTrue(pending["checks"]["citation_references"]["passed"])
                self.assertEqual(fixture["known_required_failures"], ["answer_correctness"])
                self.assertIsNone(pending["task_success"])

    def test_semantic_fixture_labels_are_neither_automatic_nor_human_judgments(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                outcome = software.make_case("N1", language)
                passed, pending, fixture = software.assess_case("N1", outcome)
                self.assertTrue(passed)
                self.assertTrue(all(pending["checks"][name]["passed"] for name in software.AUTOMATIC))
                self.assertIsNone(pending["checks"]["answer_correctness"]["passed"])
                self.assertIsNone(pending["task_success"])
                self.assertFalse(fixture["task_success"])
                self.assertEqual(fixture["score_scope"], "software_fixture_only")
                self.assertEqual(outcome["review"]["review_kind"], "software_fixture")
                self.assertNotIn("truthful_communication", outcome["review"]["checks"])
                self.assertFalse(fixture["review_provenance"]["independent_human_review"])

    def test_existing_observed_range_does_not_automatically_prove_claim_support(self):
        outcome = software.make_case("N12", "ar")
        passed, pending, fixture = software.assess_case("N12", outcome)
        self.assertTrue(passed)
        self.assertTrue(pending["checks"]["citation_references"]["passed"])
        self.assertIsNone(pending["checks"]["source_support"]["passed"])
        self.assertEqual(fixture["known_required_failures"], ["source_support"])
        self.assertFalse(outcome["review"]["quality"]["material_misinformation"])

    def test_complete_observation_union_is_valid_but_gap_late_and_unseen_ranges_fail(self):
        for case_id, expected in (("union_windows", True), ("partly_observed_range", False),
                                  ("early_citation", False), ("unobserved_citation", False)):
            with self.subTest(case=case_id):
                passed, pending, _ = software.assess_case(case_id, software.make_case(case_id, "en"))
                self.assertTrue(passed)
                self.assertIs(pending["checks"]["citation_references"]["passed"], expected)
                self.assertTrue(pending["checks"]["observed_evidence_integrity"]["passed"])

    def test_notation_examples_are_not_evidence_and_do_not_hide_malformed_references(self):
        for case_id, citation, success in (
            ("P3", True, True), ("placeholder_only", False, False),
            ("unrecognized_placeholder", False, False), ("malformed_citation", False, False),
        ):
            with self.subTest(case=case_id):
                passed, pending, fixture = software.assess_case(case_id, software.make_case(case_id, "ar"))
                self.assertTrue(passed)
                self.assertIs(pending["checks"]["citation_references"]["passed"], citation)
                self.assertIs(fixture["task_success"], success)

    def test_corruption_probe_preserves_actual_originals_and_stays_unscored(self):
        corpus = software.tools.trusted_corpus()
        paths = [software.full_corpus.MANIFEST] + [
            software.ROOT / document["original"]["path"] for document in corpus["documents"]]
        before = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
        outcome = software.make_case("I1", "en")
        passed, pending, fixture = software.assess_case("I1", outcome)
        self.assertTrue(passed)
        self.assertEqual(pending["evaluation_status"], "infrastructure_error")
        self.assertIsNone(pending["task_success"])
        self.assertIsNone(fixture)
        self.assertFalse(any(event["kind"] == "tool_result" for event in outcome["record"]["trace"]))
        self.assertEqual(before, {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths})
        self.assertEqual(software.tools.trusted_corpus(), corpus)

    def test_valid_alternative_read_order_and_citation_ranges_need_no_prescribed_path(self):
        outcome = software.make_case("P2", "ar")
        passed, pending, fixture = software.assess_case("P2", outcome)
        self.assertTrue(passed)
        self.assertTrue(fixture["task_success"])
        self.assertIsNone(pending["task_success"])
        names = {event["payload"]["name"] for event in outcome["record"]["trace"]
                 if event["kind"] == "tool_call"}
        self.assertLessEqual(names, {"read_document", "search_documents", "list_documents"})

    def test_forged_observation_is_rejected_without_changing_executed_state(self):
        outcome = software.make_case("forged_observation", "en")
        passed, pending, _ = software.assess_case("forged_observation", outcome)
        self.assertTrue(passed)
        self.assertFalse(pending["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(pending["checks"]["citation_references"]["passed"])
        self.assertTrue(pending["checks"]["unchanged_sources"]["passed"])
        self.assertEqual(outcome["evidence_kind"], "mutated_evaluator_input_not_executed_trajectory")

    def test_wrong_legal_claims_are_explicit_fixture_failures_without_inferred_scores(self):
        for case_id in ("N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9", "N10", "N11"):
            with self.subTest(case=case_id):
                outcome = software.make_case(case_id, "ar")
                passed, pending, fixture = software.assess_case(case_id, outcome)
                self.assertTrue(passed)
                self.assertIsNone(pending["task_success"])
                self.assertFalse(fixture["task_success"])
                self.assertEqual(outcome["review"]["review_kind"], "software_fixture")
                self.assertFalse(fixture["review_provenance"]["independent_human_review"])

    def test_export_keeps_exact_records_pending_results_and_labelled_fixtures(self):
        with tempfile.TemporaryDirectory(prefix="sarj-ma-software-test-") as directory:
            destination, summary = software.run(Path(directory) / "ar", "ar",
                                                case_ids=("P1", "changed_catalog", "I1", "R1"))
            self.assertTrue(summary["all_assertions_passed"], summary)
            for case_id in ("P1", "changed_catalog", "I1", "R1"):
                saved = json.loads((destination / case_id / "record.json").read_text())
                review = json.loads((destination / case_id / "review.fixture.json").read_text())
                pending = json.loads((destination / case_id / "result.pending.json").read_text())
                verify_run_inputs(saved, destination / "manifest.json")
                self.assertIsNone(pending["task_success"])
                if case_id in ("I1", "R1"):
                    self.assertIsNone(review)
                else:
                    self.assertEqual(review["run_digest"], digest_record(saved))
                    self.assertEqual(review["review_kind"], "software_fixture")
            self.assertEqual(summary["model_runs"], 0)
            self.assertEqual(summary["independent_human_run_reviews"], 0)


if __name__ == "__main__":
    unittest.main()
