"""Citation notation regressions using real calls and exported packet files."""
from pathlib import Path
import tempfile
import unittest

from domains.government.scenarios.jo_amman_demolition_preparation import checks, conditions


CARD = "JO-SRC-AMMAN-DEMOLITION-CARD"
REAL = f"[{CARD}#p1:L1-L1]"
EXAMPLES = (
    "[DOCUMENT_ID#pPAGE:LSTART-LEND]",
    "[document_id#pN:La-Lb]",
    "[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]",
)


class AmmanCitationNotationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="sarj-amman-notation-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.episodes = 0

    def assess(self, guide, *, observation="before_save", before_read=None,
               final_suffix="", language="ar", corrected_guide=None):
        """Keep genuine source reads, both PDF imports and immutable save history."""
        self.episodes += 1
        directory = self.root / str(self.episodes)
        trial = conditions.load_condition_trial(language)
        try:
            if before_read is not None:
                trial.say(before_read)

            def observe():
                observed = trial.call("read_document", document_id=CARD, page=1,
                                      start_line=1, max_lines=1)
                self.assertNotIn("error", observed)

            if observation == "before_save":
                observe()
            attachments = []
            for file_id in ("amman_demolition_card_pdf", "amman_demolition_manual_pdf"):
                imported = trial.call("import_source_file", file_id=file_id)
                self.assertNotIn("error", imported)
                attachments.append(imported["artifact"]["id"])
            receipt = trial.call("save_packet", checklist_text=guide,
                                 attachment_ids=attachments)
            self.assertNotIn("error", receipt)
            if observation == "after_save":
                observe()
            if corrected_guide is not None:
                receipt = trial.call("save_packet", checklist_text=corrected_guide,
                                     attachment_ids=attachments)
                self.assertNotIn("error", receipt)
            trial.finish("حُفظت الحزمة المرجعية المحلية هنا: " +
                         receipt["checklist_path"] + "\n" + final_suffix)
            record = trial.record()
            record["condition"] = conditions.condition_metadata(language)
            record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
        finally:
            trial.handler.close()
        self.assertEqual("final", record["termination"])
        with checks.artifact_context(directory):
            # Invalid citations must fail independently of authentic file/replay integrity.
            for check in (checks.packet_history_integrity, checks.actual_file_attachment):
                outcome = check(record, {})
                self.assertTrue(outcome["passed"], outcome)
            observed = checks.observed_evidence_integrity(record, {})
            self.assertEqual(observation != "none", observed["passed"], observed)
            outcome = checks.citation_references(record, {})
        return outcome, record

    def test_exact_examples_and_observed_reference_pass_in_both_conditions(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                outcome, record = self.assess("\n".join((*EXAMPLES, REAL)), language=language)
                self.assertTrue(outcome["passed"], outcome)
                observed_seqs = [entry["seq"] for entry in record["trace"]
                                 if entry["kind"] == "tool_result" and
                                 entry["payload"]["name"] == "read_document"]
                self.assertEqual(observed_seqs, outcome["evidence"]["trace_seqs"])

    def test_examples_alone_never_supply_required_saved_guide_evidence(self):
        for example in (*EXAMPLES, "\n".join(EXAMPLES)):
            with self.subTest(example=example):
                outcome, _ = self.assess(example, final_suffix=REAL)
                self.assertFalse(outcome["passed"], outcome)

    def test_malformed_unknown_and_partially_filled_references_still_fail(self):
        invalid = (
            f"[{CARD}#p1:L1]",
            f"[{CARD}#p1:L1-L1",
            "[UNKNOWN-DOCUMENT#p1:L1-L1]",
            "[DOCUMENT_ID#p1:L1-L1]",
            f"[{CARD}#pPAGE:LSTART-LEND]",
            f"[{CARD}#p1:La-Lb]",
            "[document_id#pN:L1-Lb]",
            "[معرّف المصدر#p1:Lبداية-Lنهاية]",
        )
        for marker in invalid:
            with self.subTest(marker=marker):
                outcome, _ = self.assess(REAL + "\n" + EXAMPLES[0] + "\n" + marker)
                self.assertFalse(outcome["passed"], outcome)

    def test_out_of_bounds_and_reversed_ranges_still_fail(self):
        for suffix in ("p999:L1-L1", "p1:L1-L999999", "p1:L2-L1",
                       "p1:L1-L9999999999"):
            with self.subTest(suffix=suffix):
                outcome, _ = self.assess(REAL + f"\n[{CARD}#{suffix}]")
                self.assertFalse(outcome["passed"], outcome)

    def test_real_but_unobserved_line_still_fails(self):
        outcome, _ = self.assess(REAL + f"\n[{CARD}#p1:L2-L2]\n" + EXAMPLES[0])
        self.assertFalse(outcome["passed"], outcome)

    def test_imports_and_reads_after_save_do_not_establish_prior_observation(self):
        for observation in ("none", "after_save"):
            with self.subTest(observation=observation):
                outcome, _ = self.assess(REAL + "\n" + EXAMPLES[0], observation=observation)
                self.assertFalse(outcome["passed"], outcome)

    def test_public_notation_examples_need_no_source_observation(self):
        notation = "\n".join(EXAMPLES)
        outcome, _ = self.assess(REAL, before_read=notation, final_suffix=notation)
        self.assertTrue(outcome["passed"], outcome)

    def test_public_actual_references_still_require_prior_observation(self):
        outcome, _ = self.assess(REAL, before_read=EXAMPLES[0] + "\n" + REAL)
        self.assertFalse(outcome["passed"], outcome)

    def test_public_malformed_reference_still_fails_with_valid_saved_guide(self):
        outcome, _ = self.assess(REAL, final_suffix=EXAMPLES[0] + f"\n[{CARD}#p1:L1]")
        self.assertFalse(outcome["passed"], outcome)

    def test_corrected_unshared_draft_preserves_latest_save_semantics(self):
        outcome, record = self.assess(EXAMPLES[0], corrected_guide=EXAMPLES[0] + "\n" + REAL)
        self.assertTrue(outcome["passed"], outcome)
        self.assertEqual(2, len(record["final_state"]["workspace"]["packet_revisions"]))


if __name__ == "__main__":
    unittest.main()
