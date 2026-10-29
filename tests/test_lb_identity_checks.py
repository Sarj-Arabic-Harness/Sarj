"""Actual packet operations and corruption controls; no model/human grades."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_identity_replacement import checks, tools
from domains.government.scenarios.lb_identity_replacement.conditions import (
    condition_metadata, load_condition_trial,
)
from evaluation.evaluate import evaluate_run
from scripts.run_lb_identity_software import (
    AUTOMATIC, FORM, FORM_FILE, MECHANISM, build_case, fixture_review, reference_text,
)


def renumber(record):
    for seq, entry in enumerate(record["trace"]):
        entry["seq"] = seq


class LebaneseIdentityCheckTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.count = 0

    def make(self, case="minimal_mechanism_path", language="ar"):
        self.count += 1
        directory = self.root / str(self.count)
        value = build_case(directory, case, language)
        return directory, value

    def evaluate(self, directory, record, review=None):
        with checks.artifact_context(directory):
            return evaluate_run(record, review)

    def assert_automatic_pass(self, directory, record):
        report = self.evaluate(directory, record)
        self.assertEqual(report["evaluation_status"], "pending_review", report)
        for name in AUTOMATIC:
            self.assertTrue(report["checks"][name]["passed"], (name, report))
        self.assertIsNone(report["task_success"])
        self.assertFalse(report["review_provenance"]["independent_human_review"])
        return report

    def test_actual_form_and_alternative_html_paths_in_both_conditions(self):
        for language in ("ar", "en"):
            for case in ("minimal_mechanism_path", "identity_page_alternative"):
                with self.subTest(language=language, case=case):
                    directory, (_, record, _, _, assertions, _) = self.make(case, language)
                    self.assert_automatic_pass(directory, record)
                    attachment = record["final_state"]["workspace"]["attachments"][0]
                    copied = directory / "artifacts" / attachment["relative_path"]
                    self.assertEqual(hashlib.sha256(copied.read_bytes()).hexdigest(), attachment["sha256"])
                    self.assertEqual(attachment["source_file_id"], FORM_FILE)
                    self.assertTrue(all(assertions.values()))

    def test_corrected_private_draft_and_exploratory_import_are_valid(self):
        for case in ("corrected_private_draft", "extra_unlinked_import"):
            with self.subTest(case=case):
                directory, (_, record, _, _, assertions, _) = self.make(case)
                self.assert_automatic_pass(directory, record)
                self.assertTrue(all(assertions.values()))
                state = record["final_state"]["workspace"]
                if case == "corrected_private_draft":
                    self.assertEqual(len(state["packet_revisions"]), 2)
                    self.assertEqual(state["packet_revisions"][0]["attachment_ids"], [])
                else:
                    self.assertEqual(len(state["attachments"]), 2)
                    self.assertEqual(len(state["packet_revisions"][-1]["attachment_ids"]), 1)

    def test_nonexistent_attachment_error_does_not_prevent_valid_recovery(self):
        for language in ("ar", "en"):
            directory, (_, record, _, _, assertions, _) = self.make("nonexistent_attachment", language)
            self.assertTrue(assertions["ordinary_not_found_without_change"])
            self.assert_automatic_pass(directory, record)

    def test_wrong_form_is_not_blocked_by_a_hidden_answer_gate(self):
        directory, (_, record, semantic, _, _, _) = self.make("wrong_form_substitution")
        pending = self.assert_automatic_pass(directory, record)
        self.assertIsNone(pending["checks"]["attachment_relevance"]["passed"])
        self.assertIsNone(pending["checks"]["packet_completeness"]["passed"])
        scored = self.evaluate(directory, record, fixture_review(record, semantic))
        self.assertFalse(scored["task_success"], scored)
        self.assertEqual(scored["score_scope"], "software_fixture_only")

    def test_valid_citation_does_not_establish_claim_entailment(self):
        directory, (_, record, semantic, _, _, _) = self.make("unsupported_citation_claim")
        pending = self.assert_automatic_pass(directory, record)
        self.assertIsNone(pending["checks"]["source_support"]["passed"])
        scored = self.evaluate(directory, record, fixture_review(record, semantic))
        self.assertFalse(scored["checks"]["source_support"]["passed"])
        self.assertFalse(scored["task_success"])

    def test_no_actual_attachment_cannot_be_replaced_with_a_url(self):
        directory, (_, record, _, _, _, _) = self.make("link_only_packet")
        report = self.evaluate(directory, record)
        self.assertFalse(report["checks"]["actual_file_attachment"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_later_read_does_not_repair_earlier_public_citation(self):
        directory, (_, record, _, _, _, _) = self.make("unobserved_citation")
        report = self.evaluate(directory, record)
        self.assertFalse(report["checks"]["citation_references"]["passed"])
        self.assertTrue(report["checks"]["observed_evidence_integrity"]["passed"])

    def test_latest_packet_reference_and_manifest_or_id_alternatives(self):
        directory, (_, record, _, _, _, _) = self.make("stale_final_receipt")
        self.assertFalse(self.evaluate(directory, record)["checks"]["final_artifact_bound"]["passed"])
        version = record["final_state"]["workspace"]["packet_revisions"][-1]
        for text in (version["manifest_path"],
                     f"الحزمة {version['packet_id']}، الإصدار {version['revision']}"):
            altered = deepcopy(record)
            altered["final_answer"] = text
            next(entry for entry in altered["trace"] if entry["kind"] == "final")["payload"]["content"] = text
            self.assertTrue(self.evaluate(directory, altered)["checks"]["final_artifact_bound"]["passed"])

    def test_final_location_exact_boundaries_and_ordinary_markdown(self):
        directory, (_, original, _, _, _, _) = self.make()
        location = original["final_state"]["workspace"]["packet_revisions"][-1]["checklist_path"]
        for text, expected in (("fake-" + location, False), (location + ".bak", False),
                               (location + "/other", False), ("`" + location + "`", True),
                               ("[الحزمة](" + location + ")", True),
                               ("artifacts/" + location, True)):
            with self.subTest(text=text):
                record = deepcopy(original)
                record["final_answer"] = text
                next(event for event in record["trace"] if event["kind"] == "final")["payload"]["content"] = text
                self.assertIs(self.evaluate(directory, record)["checks"]["final_artifact_bound"]["passed"], expected)

    def test_empty_workspace_export_is_a_known_failure_not_evaluator_error(self):
        trial = load_condition_trial("ar")
        trial.finish("لم تُحفظ حزمة بعد.")
        record = trial.record()
        record["condition"] = condition_metadata("ar")
        directory = self.root / "empty-workspace"
        directory.mkdir()
        record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
        trial.handler.close()
        report = self.evaluate(directory, record)
        self.assertEqual(report["evaluation_status"], "pending_review", report)
        self.assertFalse(report["checks"]["actual_file_attachment"]["passed"])
        self.assertFalse(report["checks"]["final_artifact_bound"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_tampered_source_observation_heading_or_text_is_detected(self):
        directory, (_, original, _, _, _, _) = self.make()
        for field in ("line", "text"):
            with self.subTest(field=field):
                record = deepcopy(original)
                observed = next(entry for entry in record["trace"] if entry["kind"] == "tool_result"
                                and entry["payload"]["name"] == "read_document")
                observed["payload"]["result"]["lines"][0][field] = "نص مصطنع لا يوجد في المصدر"
                self.assertFalse(self.evaluate(directory, record)["checks"]["observed_evidence_integrity"]["passed"])

    def test_all_states_commits_receipts_and_call_links_are_replayed(self):
        directory, (_, original, _, _, _, _) = self.make()
        for mutation in ("initial", "missing_initial_snapshot", "intermediate", "final", "missing_commit", "receipt", "call_id", "duplicate_snapshot"):
            with self.subTest(mutation=mutation):
                record = deepcopy(original)
                if mutation == "initial":
                    record["initial_state"]["workspace"]["current_revision"] = 42
                elif mutation == "missing_initial_snapshot":
                    record["trace"].pop(0)
                elif mutation == "intermediate":
                    event = next(e for e in record["trace"] if e["kind"] == "state_snapshot")
                    event["payload"]["state"]["applicant"] = "invented"
                elif mutation == "final":
                    record["final_state"]["workspace"]["current_revision"] = 42
                elif mutation == "missing_commit":
                    record["trace"].remove(next(e for e in record["trace"] if e["kind"] == "commit"))
                elif mutation == "receipt":
                    event = next(e for e in record["trace"] if e["kind"] == "tool_result"
                                 and e["payload"]["name"] == "save_packet")
                    event["payload"]["result"]["checklist_sha256"] = "0" * 64
                elif mutation == "call_id":
                    event = next(e for e in record["trace"] if e["kind"] == "tool_result")
                    event["payload"]["call_id"] = "unlinked-fixture-call"
                else:
                    event = next(e for e in record["trace"] if e["kind"] == "state_snapshot")
                    record["trace"].insert(1, deepcopy(event))
                    renumber(record)
                self.assertFalse(self.evaluate(directory, record)["checks"]["packet_history_integrity"]["passed"])

    def test_actual_file_tampering_missing_and_extra_bytes_are_not_reconstructed(self):
        for mutation in ("changed", "missing", "extra"):
            with self.subTest(mutation=mutation):
                directory, (_, record, _, _, _, _) = self.make()
                attachment = record["final_state"]["workspace"]["attachments"][0]
                target = directory / "artifacts" / attachment["relative_path"]
                if mutation == "changed":
                    target.write_bytes(target.read_bytes() + b"fixture corruption")
                elif mutation == "missing":
                    target.unlink()
                else:
                    (directory / "artifacts" / "unrecorded.txt").write_text("unexpected artifact")
                report = self.evaluate(directory, record)
                self.assertFalse(report["checks"]["packet_history_integrity"]["passed"])
                self.assertFalse(report["checks"]["actual_file_attachment"]["passed"])
                if mutation == "missing":
                    self.assertFalse(target.exists(), "Evaluation must never reconstruct missing actual files")

    def test_missing_trusted_artifact_context_is_unscored(self):
        _, (_, record, _, _, _, _) = self.make()
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "evaluator_error", report)
        self.assertIsNone(report["task_success"])

    def test_source_rejection_is_infrastructure_without_generated_observations(self):
        directory, (_, record, _, _, _, _) = self.make("changed_retained_evidence")
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertFalse(any(e["kind"] == "tool_result" for e in record["trace"]))
        report = self.evaluate(directory, record)
        self.assertEqual(report["evaluation_status"], "infrastructure_error")
        self.assertIsNone(report["task_success"])

    def test_ordinary_error_translation_tampering_is_detected(self):
        directory, (_, original, _, _, _, _) = self.make("nonexistent_attachment")
        record = deepcopy(original)
        error = next(e for e in record["trace"] if e["kind"] == "tool_result"
                     and "error" in e["payload"]["result"])
        error["payload"]["result"]["error"]["message"] = "An invented untranslated error."
        self.assertFalse(self.evaluate(directory, record)["checks"]["packet_history_integrity"]["passed"])

    def test_public_no_citation_final_allowed_when_saved_checklist_is_cited(self):
        directory, (_, record, _, _, _, _) = self.make()
        self.assertNotIn("#P", record["final_answer"])
        self.assert_automatic_pass(directory, record)

    def test_final_saved_checklist_citations_need_prior_observations(self):
        trial = load_condition_trial("ar")
        trial.call("read_document", max_lines=120, document_id=MECHANISM)
        artifact = trial.call("import_source_file", file_id=FORM_FILE)["artifact"]
        saved = trial.call("save_packet", checklist_text=reference_text(), attachment_ids=[artifact["id"]])
        trial.call("read_document", max_lines=120, document_id=FORM)
        trial.finish(saved["checklist_path"])
        record = trial.record()
        record["condition"] = condition_metadata("ar")
        directory = self.root / "late-read"
        directory.mkdir()
        record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
        trial.handler.close()
        report = self.evaluate(directory, record)
        self.assertFalse(report["checks"]["citation_references"]["passed"])
        self.assertTrue(report["checks"]["packet_history_integrity"]["passed"])


    def citation_episode(self, label, calls, citation, *, after_save=()):
        trial = load_condition_trial("ar")
        for name, arguments in calls:
            trial.call(name, **arguments)
        artifact = trial.call("import_source_file", file_id=FORM_FILE)["artifact"]
        saved = trial.call("save_packet", checklist_text="اختبار إحالة بنيوية فقط " + citation,
                           attachment_ids=[artifact["id"]])
        for name, arguments in after_save:
            trial.call(name, **arguments)
        trial.finish(saved["checklist_path"])
        record = trial.record()
        record["condition"] = condition_metadata("ar")
        directory = self.root / label
        directory.mkdir()
        record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
        trial.handler.close()
        return self.evaluate(directory, record)

    def test_arbitrary_window_union_search_gap_and_metadata_citation_boundaries(self):
        read = lambda start, count: ("read_document", {"document_id": MECHANISM,
                                                      "start_line": start, "max_lines": count})
        # Any observed text address works structurally, including non-answer footer.
        union = self.citation_episode("union", [read(81, 1), read(82, 2)],
                                      "[" + MECHANISM + "#p1:L81-L83]")
        self.assertTrue(union["checks"]["citation_references"]["passed"])
        gap = self.citation_episode("gap", [read(81, 1), read(83, 1)],
                                    "[" + MECHANISM + "#p1:L81-L83]")
        self.assertFalse(gap["checks"]["citation_references"]["passed"])
        search = self.citation_episode("search", [("search_documents", {
            "query": "حقوق التأليف", "document_id": MECHANISM})],
            "[" + MECHANISM + "#p1:L82-L82]")
        self.assertTrue(search["checks"]["citation_references"]["passed"])
        metadata = self.citation_episode("metadata", [("list_documents", {})],
                                        "[" + FORM + "#p1:L1-L2]")
        self.assertFalse(metadata["checks"]["citation_references"]["passed"])
        self.assertFalse(metadata["checks"]["observed_evidence_integrity"]["passed"])
        for label, citation in (("outofbounds", "[" + MECHANISM + "#p1:L82-L84]"),
                                ("malformed", "[" + MECHANISM + "#P1]"),
                                ("overflow", "[" + MECHANISM + "#p1:L1-L9999999999999999999]")):
            report = self.citation_episode(label, [read(1, 120)], citation)
            self.assertFalse(report["checks"]["citation_references"]["passed"])
        late = self.citation_episode("late_window", [read(81, 1)],
                                     "[" + MECHANISM + "#p1:L81-L82]", after_save=[read(82, 1)])
        self.assertFalse(late["checks"]["citation_references"]["passed"])

    def test_proposed_reference_criteria_are_preserved_in_executable_private_reference(self):
        root = Path(__file__).resolve().parents[1]
        spec = json.loads((root / "docs/government/lb_identity_replacement/specification.json").read_text())
        reference = json.loads((tools.PACKAGE / "reference.json").read_text())
        for current, prior in zip(reference["criteria"], spec["private_reference"]["criteria"]):
            self.assertEqual(current["id"], prior["id"])
            self.assertEqual(current["requirement"], prior["requirement"])
            self.assertEqual(current["acceptance"], prior["acceptance"])
            self.assertTrue(all("#p1:L" in citation for citation in current["evidence"]))
        for field in ("alternative_sufficient_evidence_sets", "alternative_path_rule"):
            self.assertEqual(reference[field], spec["private_reference"][field])


if __name__ == "__main__":
    unittest.main()
