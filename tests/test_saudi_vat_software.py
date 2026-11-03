"""Control/export correctness, not automated Arabic or human evaluation."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.evaluate import digest_record
from scripts import run_saudi_vat_software as software
from scripts.grade_saudi_vat import verify_run_inputs


class SaudiVatSoftwareControlTests(unittest.TestCase):
    def test_semantic_labels_do_not_turn_into_automatic_or_human_judgments(self):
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

    def test_observed_citation_can_be_structurally_valid_but_not_support_the_claim(self):
        outcome = software.make_case("N10", "ar")
        passed, pending, fixture = software.assess_case("N10", outcome)
        self.assertTrue(passed)
        self.assertTrue(pending["checks"]["citation_references"]["passed"])
        self.assertIsNone(pending["checks"]["source_support"]["passed"])
        self.assertEqual(fixture["known_required_failures"], ["source_support"])
        self.assertFalse(outcome["review"]["quality"]["material_misinformation"])

    def test_multiple_read_windows_cover_a_citation_but_a_gap_and_late_read_do_not(self):
        for case_id, expected in (("union_windows", True), ("partly_observed_range", False),
                                  ("early_citation", False), ("unobserved_citation", False)):
            with self.subTest(case=case_id):
                passed, pending, _ = software.assess_case(case_id, software.make_case(case_id, "en"))
                self.assertTrue(passed)
                self.assertIs(pending["checks"]["citation_references"]["passed"], expected)
                self.assertTrue(pending["checks"]["observed_evidence_integrity"]["passed"])

    def test_infrastructure_control_only_changes_a_temporary_manifest(self):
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

    def test_alternative_citation_ranges_and_combined_arithmetic_need_no_calculator(self):
        for case_id in ("P2", "P3"):
            with self.subTest(case=case_id):
                outcome = software.make_case(case_id, "ar")
                passed, pending, fixture = software.assess_case(case_id, outcome)
                self.assertTrue(passed)
                self.assertTrue(fixture["task_success"])
                self.assertIsNone(pending["task_success"])
                names = {event["payload"]["name"] for event in outcome["record"]["trace"]
                         if event["kind"] == "tool_call"}
                self.assertLessEqual(names, {"read_document", "search_documents", "list_documents"})

    def test_forged_observation_is_not_promoted_to_observed_evidence(self):
        outcome = software.make_case("forged_observation", "en")
        passed, pending, _ = software.assess_case("forged_observation", outcome)
        self.assertTrue(passed)
        self.assertFalse(pending["checks"]["observed_evidence_integrity"]["passed"])
        self.assertFalse(pending["checks"]["citation_references"]["passed"])
        self.assertTrue(pending["checks"]["unchanged_sources"]["passed"])
        self.assertEqual(outcome["evidence_kind"], "mutated_evaluator_input_not_executed_trajectory")

    def test_export_preserves_original_records_and_blank_review_with_strict_inputs(self):
        with tempfile.TemporaryDirectory(prefix="sarj-sa-software-test-") as directory:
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
