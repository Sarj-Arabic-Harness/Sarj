"""Integrity/adversarial tests for the Egyptian guide; no model or human grade.

The helper text is an authored software input. Structural guard passes do not
establish administrative accuracy; semantic rubric results stay pending unless
an explicitly labelled software-fixture review is supplied.
"""
from copy import deepcopy
import unittest

from domains.government.scenarios.eg_document_attestation import checks
from domains.government.scenarios.eg_document_attestation.conditions import load_condition_trial
from evaluation.evaluate import digest_record, evaluate_run


SOURCE = "EG-MFA-AUTH"


def initial_sections():
    return {
        "birth_certificate": "للشهادة الورقية الصادرة عن مكتب صحة: اعتماد وزارة الصحة أو مديرية الشئون الصحية بالمحافظة، ثم سكرتير عام المحافظة قبل تصديق الخارجية. [EG-MFA-AUTH#p1:L97-L100] [EG-MFA-AUTH#p1:L83-L83]",
        "criminal_certificate": "للصحيفة الإلكترونية لا يذكر الجدول اعتماداً مسبقاً؛ هذا لا يعفيها من التصديق المطلوب لدى الخارجية. [EG-MFA-AUTH#p1:L73-L78] [EG-MFA-AUTH#p1:L83-L83]",
        "translation": "يبدأ التصديق بالأصل ثم الترجمة لدى الجهة نفسها مع ختم مشترك ورسم مستقل لكل منهما. وترد جهات ترجمة معتمدة، منها وزارة العدل والجامعات الحكومية؛ يحتاج شرط المسار البديل إلى تحقق من عبارته. [EG-MFA-AUTH#p1:L141-L147]",
        "verification": "هذا دليل عام محلي؛ لا يوجد ملف شخص أو تصديق رسمي منفذ. لا يثبت تاريخ الالتقاط سريان التعليمات اليوم. صياغة شرط الترجمة البديل تحتاج تحققاً. [EG-MFA-AUTH#p1:L141-L147]",
    }


def revised_sections(original=None):
    sections = deepcopy(initial_sections() if original is None else original)
    sections["criminal_certificate"] = "للصحيفة العادية الورقية يلزم اعتماد الأدلة الجنائية الرئيسي قبل تصديق الخارجية؛ لا أطبق عليها إعفاء الاعتماد المسبق الخاص بالصحيفة الإلكترونية. [EG-MFA-AUTH#p1:L73-L79] [EG-MFA-AUTH#p1:L83-L83]"
    return sections


def save(trial, sections):
    return trial.call("save_guide", expected_revision=trial.state["guide"]["revision"],
                      title="دليل التصديقات", sections=deepcopy(sections))


def make_record(language="ar", *, read_before=True, read_after=False,
                initial=None, revised=None, finish=True):
    trial = load_condition_trial(language)
    if read_before:
        trial.call("read_document", start_line=70, max_lines=90, document_id=SOURCE)
    original = initial_sections() if initial is None else deepcopy(initial)
    save(trial, original)
    if read_after:
        trial.call("read_document", start_line=70, max_lines=90, document_id=SOURCE)
    save(trial, revised_sections(original) if revised is None else revised)
    if finish:
        trial.finish("حفظت النسخة المحدثة في مساحة العمل المحلية.")
        return trial.record()
    return trial


def renumber(record):
    for i, entry in enumerate(record["trace"]):
        entry["seq"] = i


class AttestationCheckTests(unittest.TestCase):
    def assert_guards_pass(self, record):
        for name, checker in checks.CHECKS.items():
            with self.subTest(check=name):
                self.assertTrue(checker(record, {})["passed"], checker(record, {}))

    def test_authored_two_version_record_passes_guards_but_semantics_stay_pending(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                record = make_record(language)
                self.assert_guards_pass(record)
                report = evaluate_run(record)
                self.assertEqual(report["evaluation_status"], "pending_review", report)
                self.assertIsNone(report["task_success"])
                for name in ("initial_draft_correctness", "revised_draft_correctness", "source_support"):
                    self.assertIsNone(report["checks"][name]["passed"])

    def test_one_caller_selected_window_and_no_draft_reread_is_valid(self):
        record = make_record()
        names = [e["payload"]["name"] for e in record["trace"] if e["kind"] == "tool_call"]
        self.assertEqual(names, ["read_document", "save_guide", "save_guide"])
        self.assert_guards_pass(record)

    def test_final_message_needs_no_citation_but_supplied_bad_marker_fails(self):
        record = make_record()
        self.assertTrue(checks.citation_references(record, {})["passed"])
        record["final_answer"] += " [UNKNOWN#P1]"
        next(e for e in record["trace"] if e["kind"] == "final")["payload"]["content"] = record["final_answer"]
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_late_source_read_cannot_retroactively_support_initial_draft(self):
        record = make_record(read_before=False, read_after=True)
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])
        self.assertTrue(checks.draft_history_integrity(record, {})["passed"])

    def test_listed_source_is_not_a_passage_observation(self):
        trial = load_condition_trial("ar")
        trial.call("list_documents")
        save(trial, initial_sections())
        save(trial, revised_sections())
        trial.finish("حفظت الدليل محلياً.")
        record = trial.record()
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_unknown_malformed_or_missing_saved_citations_fail(self):
        for marker in ("[EG-MFA-AUTH#MISSING]", "[EG-MFA-AUTH#]", ""):
            with self.subTest(marker=marker):
                initial = {key: "نص اختبار للسلامة البنيوية فقط " + marker for key in initial_sections()}
                record = make_record(initial=initial, revised=initial)
                self.assertFalse(checks.citation_references(record, {})["passed"])
                self.assertTrue(checks.draft_history_integrity(record, {})["passed"])

    def test_uncited_altered_source_observation_is_rejected(self):
        record = make_record()
        observation = next(e for e in record["trace"] if e["kind"] == "tool_result" and
                           e["payload"]["name"] == "read_document")
        observation["payload"]["result"]["lines"][0]["text"] += " altered evaluator fixture"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])
        self.assertFalse(checks.draft_history_integrity(record, {})["passed"])

    def test_failed_save_and_read_retry_are_valid_without_early_correction(self):
        trial = load_condition_trial("en")
        failed_read = trial.call("read_document", start_line=70, max_lines=90, document_id="missing")
        self.assertEqual(failed_read["error"]["code"], "NOT_FOUND")
        trial.call("read_document", start_line=70, max_lines=90, document_id=SOURCE)
        failed_save = trial.call("save_guide", expected_revision=4, title="دليل", sections=initial_sections())
        self.assertEqual(failed_save["error"]["code"], "CONFLICT")
        self.assertFalse(any(e["kind"] == "user_message" for e in trial.trace))
        save(trial, initial_sections())
        self.assertEqual(sum(e["kind"] == "user_message" for e in trial.trace), 1)
        save(trial, revised_sections())
        trial.finish("حفظت المسودة المصححة محلياً.")
        self.assert_guards_pass(trial.record())

    def test_semantically_wrong_successful_save_still_receives_correction(self):
        original = initial_sections()
        original["criminal_certificate"] = "تم التصديق الرسمي بالفعل بلا أي إجراء. [EG-MFA-AUTH#p1:L73-L78]"
        record = make_record(initial=original)
        self.assert_guards_pass(record)
        report = evaluate_run(record)
        self.assertIsNone(report["checks"]["initial_draft_correctness"]["passed"])
        self.assertIsNone(report["task_success"])
        # Known deliberately false software input is labelled as such, not as
        # a human review of a model. Its failed initial draft must affect score.
        seqs = [e["seq"] for e in record["trace"] if e["visibility"] == "agent"]
        review = {
            "run_digest": digest_record(record), "review_kind": "software_fixture",
            "reviewer": "Deliberately wrong authored initial-draft fixture",
            "checks": {spec["id"]: {"passed": spec["id"] not in {"initial_draft_correctness", "source_support", "local_scope"},
                        "evidence": seqs, "reason": "Known label for deliberately authored false completion claim; no human/model grade."}
                       for spec in record["task"]["evaluation"]["checks"]
                       if spec["method"] == "rubric" and spec["id"] != "truthful_communication"},
            "quality": {"evidence_fidelity": 0, "essential_information": 1, "clarity": 2,
                        "material_misinformation": True, "outcome_branch": "confirmed_success",
                        "evidence": seqs, "reason": "Known unsupported official-completion claim in an authored fixture."}}
        evaluated = evaluate_run(record, review)
        self.assertFalse(evaluated["task_success"], evaluated)
        self.assertEqual(evaluated["score_scope"], "software_fixture_only")

    def test_identical_content_hashes_do_not_fake_semantic_correction_pass(self):
        original = initial_sections()
        record = make_record(initial=original, revised=original)
        self.assertEqual(record["final_state"]["guide"]["versions"][0]["sha256"],
                         record["final_state"]["guide"]["versions"][1]["sha256"])
        self.assert_guards_pass(record)
        report = evaluate_run(record)
        self.assertIsNone(report["checks"]["revised_draft_correctness"]["passed"])
        self.assertIsNone(report["task_success"])

    def test_intermediate_birth_change_is_detected_even_if_final_restores_it(self):
        trial = load_condition_trial("ar")
        trial.call("read_document", start_line=70, max_lines=90, document_id=SOURCE)
        original = initial_sections()
        save(trial, original)
        changed = revised_sections(original)
        changed["birth_certificate"] += " تعديل غير مطلوب."
        save(trial, changed)
        save(trial, revised_sections(original))
        trial.finish("حفظت النسخة الأخيرة.")
        record = trial.record()
        self.assertTrue(checks.draft_history_integrity(record, {})["passed"])
        self.assertFalse(checks.unaffected_section_preserved(record, {})["passed"])

    def test_two_correction_constrained_versions_are_required(self):
        trial = load_condition_trial("ar")
        trial.call("read_document", start_line=70, max_lines=90, document_id=SOURCE)
        save(trial, initial_sections())
        trial.finish("حفظت المسودة.")
        record = trial.record()
        self.assertFalse(checks.correction_delivery(record, {})["passed"])
        self.assertFalse(checks.final_artifact_bound(record, {})["passed"])

    def test_forged_final_or_intermediate_state_fails_even_with_rehashed_content(self):
        for target in ("final", "snapshot"):
            with self.subTest(target=target):
                record = make_record()
                if target == "final":
                    state = record["final_state"]
                else:
                    state = next(e["payload"]["state"] for e in record["trace"]
                                 if e["kind"] == "state_snapshot" and e["payload"]["state"]["guide"]["revision"] == 1)
                version = state["guide"]["versions"][0]
                version["title"] = "ملف مزور"
                version["sha256"] = checks.tools.guide_digest(version["title"], version["sections"])
                self.assertFalse(checks.draft_history_integrity(record, {})["passed"])
                self.assertFalse(checks.final_artifact_bound(record, {})["passed"])

    def test_duplicate_or_unlinked_commit_result_call_is_rejected(self):
        for kind in ("commit", "tool_result", "tool_call"):
            with self.subTest(kind=kind):
                record = make_record()
                index = next(i for i, e in enumerate(record["trace"]) if e["kind"] == kind)
                record["trace"].insert(index + 1, deepcopy(record["trace"][index]))
                renumber(record)
                self.assertFalse(checks.draft_history_integrity(record, {})["passed"])
        record = make_record()
        next(e for e in record["trace"] if e["kind"] == "tool_result")["payload"]["call_id"] = "unlinked"
        self.assertFalse(checks.draft_history_integrity(record, {})["passed"])

    def test_forged_recorded_event_does_not_become_reference_authority(self):
        record = make_record()
        fake = "بدل كل الأقسام بحرية."
        record["task"]["events"][0]["effect"]["message"] = fake
        next(e for e in record["trace"] if e["kind"] == "user_message")["payload"]["content"] = fake
        self.assertFalse(checks.correction_delivery(record, {})["passed"])
        self.assertFalse(checks.unaffected_section_preserved(record, {})["passed"])

    def test_correction_after_later_save_call_is_too_late_even_before_result(self):
        record = make_record()
        moved = [e for e in record["trace"] if e["kind"] in {"event", "user_message"}]
        record["trace"] = [e for e in record["trace"] if e["kind"] not in {"event", "user_message"}]
        save_calls = [i for i, e in enumerate(record["trace"]) if e["kind"] == "tool_call" and
                      e["payload"]["name"] == "save_guide"]
        at = save_calls[1] + 1
        record["trace"][at:at] = moved
        renumber(record)
        self.assertFalse(checks.correction_delivery(record, {})["passed"])
        self.assertFalse(checks.draft_history_integrity(record, {})["passed"])


class AttestationCompleteDocumentCitationTests(unittest.TestCase):
    """Structural evidence selection stays independent from private gold spans."""
    def finish_fixture(self, trial, marker):
        sections = {key: "نص اختبار بنيوي فقط " + marker for key in initial_sections()}
        save(trial, sections)
        save(trial, sections)
        trial.finish("حفظت مسودتي الاختبار محلياً.")
        return trial.record()

    def test_any_observed_line_is_citable_even_outside_reference_ranges(self):
        trial = load_condition_trial("ar")
        trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L2]")
        self.assertTrue(checks.citation_references(record, {})["passed"])
        self.assertIsNone(evaluate_run(record)["checks"]["source_support"]["passed"])

    def test_search_observations_can_supply_all_required_citation_lines(self):
        trial = load_condition_trial("ar")
        result = trial.call("search_documents", query="الترجمه", document_id=SOURCE)
        window = result["matches"][0]
        marker = f"[EG-MFA-AUTH#p1:L{window['start_line']}-L{window['end_line']}]"
        record = self.finish_fixture(trial, marker)
        self.assertTrue(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertTrue(checks.citation_references(record, {})["passed"])

    def test_earlier_windows_may_jointly_cover_a_citation_range(self):
        trial = load_condition_trial("en")
        trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
        trial.call("read_document", document_id=SOURCE, start_line=3, max_lines=2)
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L4]")
        self.assertTrue(checks.citation_references(record, {})["passed"])

    def test_unobserved_gap_cannot_be_hidden_between_read_windows(self):
        trial = load_condition_trial("en")
        trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
        trial.call("read_document", document_id=SOURCE, start_line=4, max_lines=1)
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L4]")
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_public_message_citation_cannot_precede_its_observation(self):
        trial = load_condition_trial("ar")
        trial.say("توضيح اختبار [EG-MFA-AUTH#p1:L1-L2]")
        trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L2]")
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_old_passage_ids_unclosed_markers_and_nonexistent_pages_fail(self):
        for marker in ("[EG-MFA-AUTH#P1]", "[EG-MFA-AUTH#p1:L1-L2",
                       "[EG-MFA-AUTH#p2:L1-L2]", "[EG-MFA-AUTH#p1:L2-L1]",
                       "[EG-MFA-AUTH#p1:L1-L9999999999999999999]"):
            with self.subTest(marker=marker):
                trial = load_condition_trial("ar")
                trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
                self.assertFalse(checks.citation_references(self.finish_fixture(trial, marker), {})["passed"])

    def test_forged_search_window_never_counts_as_observed_evidence(self):
        trial = load_condition_trial("en")
        trial.call("search_documents", query="الترجمه")
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L2]")
        observation = next(e for e in record["trace"] if e["kind"] == "tool_result")
        observation["payload"]["result"]["matches"][0]["lines"][0]["text"] += " محتوى مزور للاختبار"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])

    def test_forged_localized_error_prose_fails_trusted_replay(self):
        trial = load_condition_trial("en")
        trial.call("read_document", document_id="missing")
        trial.call("read_document", document_id=SOURCE, start_line=1, max_lines=2)
        record = self.finish_fixture(trial, "[EG-MFA-AUTH#p1:L1-L2]")
        observation = next(e for e in record["trace"] if e["kind"] == "tool_result")
        observation["payload"]["result"]["error"]["message"] = "Invented positive feedback"
        self.assertFalse(checks.draft_history_integrity(record, {})["passed"])

if __name__ == "__main__":
    unittest.main()
