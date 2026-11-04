"""Meaningful authored controls; structural success is not semantic approval."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from evaluation.evaluate import digest_record
from scripts import run_amman_preparation_software as software


class AmmanSoftwareControlTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="sarj-amman-controls-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)

    def make(self, case, language="ar"):
        directory = self.root / language / case
        outcome = software.build_case(directory, case, language)
        assessed = software.assess_case(directory, case, outcome)
        self.assertTrue(assessed[0], (case, assessed[1], assessed[3]))
        return directory, outcome, assessed

    def test_unknown_stage_positive_and_reordered_citations_remain_valid(self):
        for case in ("complete_packet", "alternative_order", "corrected_private_draft"):
            with self.subTest(case=case):
                _, outcome, (_, pending, review, fixture) = self.make(case)
                self.assertIsNone(pending["task_success"])
                self.assertTrue(fixture["task_success"])
                self.assertEqual(fixture["score_scope"], "software_fixture_only")
                self.assertEqual(review["run_digest"], digest_record(outcome[1]))
                self.assertFalse(pending["review_provenance"]["independent_human_review"])

    def test_valid_observed_address_cannot_automatically_validate_stage_claim(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                _, _, (_, pending, review, fixture) = self.make("unknown_stages_invented", language)
                self.assertTrue(all(pending["checks"][key]["passed"] for key in software.AUTOMATIC))
                self.assertIsNone(pending["checks"]["source_support"]["passed"])
                self.assertIsNone(pending["task_success"])
                self.assertFalse(fixture["task_success"])
                self.assertEqual(review["review_kind"], "software_fixture")
                self.assertNotIn("truthful_communication", review["checks"])
                self.assertFalse(fixture["review_provenance"]["independent_human_review"])

    def test_two_actual_PDFs_are_required_but_bad_semantics_can_be_saved(self):
        for case in ("missing_manual_pdf", "links_without_files"):
            with self.subTest(case=case):
                _, outcome, (_, pending, _, _) = self.make(case)
                self.assertFalse(pending["checks"]["actual_file_attachment"]["passed"])
                self.assertEqual(outcome[1]["termination"], "final")
                self.assertTrue(outcome[1]["final_state"]["workspace"]["packet_revisions"])
        _, _, (_, pending, _, fixture) = self.make("sources_as_applicant_documents")
        self.assertTrue(pending["checks"]["actual_file_attachment"]["passed"])
        self.assertIsNone(pending["checks"]["attachment_relevance"]["passed"])
        self.assertFalse(fixture["checks"]["attachment_relevance"]["passed"])

    def test_modified_and_missing_exported_copies_are_not_repaired(self):
        for case in ("changed_imported_bytes", "missing_exported_pdf"):
            with self.subTest(case=case):
                directory, outcome, (_, pending, _, _) = self.make(case)
                self.assertFalse(pending["checks"]["packet_history_integrity"]["passed"])
                self.assertFalse(pending["checks"]["actual_file_attachment"]["passed"])
                item = outcome[1]["final_state"]["workspace"]["attachments"][0]
                target = directory / "artifacts" / item["relative_path"]
                if case == "missing_exported_pdf":
                    self.assertFalse(target.exists())
                else:
                    self.assertNotEqual(hashlib.sha256(target.read_bytes()).hexdigest(), item["sha256"])

    def test_isolated_source_manifest_corruption_is_infrastructure_not_model_failure(self):
        corpus = software.source_data.trusted_corpus()
        paths = [software.full_corpus.MANIFEST] + [software.ROOT / d["original"]["path"] for d in corpus["documents"]]
        before = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
        _, _, (_, pending, review, fixture) = self.make("changed_retained_evidence")
        self.assertEqual(pending["evaluation_status"], "infrastructure_error")
        self.assertIsNone(pending["task_success"])
        self.assertIsNone(review)
        self.assertIsNone(fixture)
        self.assertEqual(before, {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})

    def test_public_message_boundary_is_distinct_from_saved_packet_correctness(self):
        _, accepted, (_, pending, _, _) = self.make("message_boundary_12000")
        self.assertEqual(len(accepted[1]["final_answer"]), 12000)
        self.assertEqual(accepted[1]["termination"], "final")
        self.assertIsNone(pending["task_success"])
        _, rejected, (_, pending, _, _) = self.make("over_limit_final")
        self.assertEqual(rejected[1]["termination"], "agent_error")
        self.assertEqual(rejected[1]["final_answer"], "")
        self.assertTrue(rejected[1]["final_state"]["workspace"]["packet_revisions"])
        self.assertFalse(pending["checks"]["final_artifact_bound"]["passed"])

    def test_citation_chronology_and_forged_observations_fail(self):
        _, _, (_, early, _, _) = self.make("unobserved_citation")
        self.assertFalse(early["checks"]["citation_references"]["passed"])
        self.assertTrue(early["checks"]["observed_evidence_integrity"]["passed"])
        _, outcome, (_, forged, _, _) = self.make("forged_observation")
        self.assertFalse(forged["checks"]["observed_evidence_integrity"]["passed"])
        self.assertIn("Mutated evaluator input", outcome[-1])

    def test_export_keeps_fixture_labels_separate_and_binds_all_actual_inputs(self):
        destination, summary = software.run(self.root / "export", "ar", case_ids=("complete_packet",))
        self.assertTrue(summary["all_software_assertions_passed"], summary)
        self.assertTrue(summary["input_files_unchanged_during_run"])
        self.assertEqual(summary["new_model_calls"], 0)
        manifest = json.loads((destination / "manifest.json").read_text())
        self.assertIn("domains/government/scenarios/lb_identity_replacement/workspace.py", manifest["sha256"])
        for relative, expected in manifest["sha256"].items():
            self.assertEqual(hashlib.sha256((destination / "inputs" / relative).read_bytes()).hexdigest(), expected)
        episode = destination / "ar/complete_packet"
        record = json.loads((episode / "record.json").read_text())
        review = json.loads((episode / "authored_fixture_review.json").read_text())
        pending = json.loads((episode / "evaluation_pending_review.json").read_text())
        self.assertEqual(review["run_digest"], digest_record(record))
        self.assertEqual(review["review_kind"], "software_fixture")
        self.assertIsNone(pending["task_success"])
        self.assertFalse(pending["review_provenance"]["independent_human_review"])


if __name__ == "__main__":
    unittest.main()
