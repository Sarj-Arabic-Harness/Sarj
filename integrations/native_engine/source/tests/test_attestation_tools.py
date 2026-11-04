"""Storage/evidence/event contracts; fixture text is not government evidence."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from domains.government.scenarios.eg_document_attestation import conditions, tools
from runtime.schema import validate
from runtime.types import ConstructionError, ToolError


def blank_state():
    return {"guide": {"revision": 0, "versions": []}}


def draft_arguments(revision=0, marker="صياغة اختبار برمجية لا تمثل تعليمات حكومية"):
    return {"expected_revision": revision, "title": "مسودة اختبار تخزين",
            "sections": {key: marker + " " + key for key in tools.SECTION_IDS}}


class AttestationStorageTests(unittest.TestCase):
    def test_save_stores_even_semantically_wrong_text_without_answer_feedback(self):
        state = blank_state()
        arguments = draft_arguments()
        outcome = tools.execute(state, "save_guide", arguments)
        self.assertTrue(outcome.committed)
        self.assertEqual(outcome.data, {"revision": 1, "sha256": tools.guide_digest(
            arguments["title"], arguments["sections"]), "storage": "local_draft"})
        self.assertEqual(state["guide"]["versions"][0]["sections"], arguments["sections"])
        self.assertNotIn("correct", json.dumps(outcome.data))

    def test_revision_conflict_is_atomic_and_does_not_overwrite_existing_version(self):
        state = blank_state()
        tools.execute(state, "save_guide", draft_arguments())
        before = deepcopy(state)
        with self.assertRaises(ToolError) as error:
            tools.execute(state, "save_guide", draft_arguments(0, "تعديل متقادم"))
        self.assertEqual(error.exception.code, "CONFLICT")
        self.assertEqual(state, before)

    def test_saved_history_and_reads_are_independent_copies(self):
        state = blank_state()
        first = draft_arguments()
        tools.execute(state, "save_guide", first)
        first["sections"]["birth_certificate"] = "تعديل خارجي"
        original = deepcopy(state["guide"]["versions"][0])
        second = draft_arguments(1, "نسخة اختبار أخرى")
        tools.execute(state, "save_guide", second)
        self.assertEqual(state["guide"]["versions"][0], original)
        observed = tools.execute(state, "read_guide", {}).data
        observed["sections"]["birth_certificate"] = "تعديل على الملاحظة"
        self.assertEqual(state["guide"]["versions"][-1]["sections"], second["sections"])
        self.assertEqual(state["guide"]["revision"], 2)

    def test_empty_guide_has_explicit_null_content(self):
        state = blank_state()
        self.assertEqual(tools.execute(state, "read_guide", {}).data,
                         {"revision": 0, "title": None, "sections": None, "sha256": None})
        self.assertEqual(state, blank_state())

    def test_corrupt_history_fails_as_infrastructure_not_a_repair(self):
        state = blank_state()
        tools.execute(state, "save_guide", draft_arguments())
        state["guide"]["versions"][0]["sections"]["translation"] = "تعديل غير مسجل"
        with self.assertRaisesRegex(RuntimeError, "integrity"):
            tools.execute(state, "read_guide", {})

    def test_shape_bounds_and_nonwhitespace_rejections_do_not_commit(self):
        bad = [draft_arguments(True), draft_arguments(-1), draft_arguments(0, "")]
        # Empty marker still has section IDs; use truly blank field explicitly.
        bad[-1]["sections"]["translation"] = "  "
        too_long = draft_arguments(); too_long["title"] = "x" * 201; bad.append(too_long)
        missing = draft_arguments(); del missing["sections"]["verification"]; bad.append(missing)
        extra = draft_arguments(); extra["path"] = "/tmp/ignored"; bad.append(extra)
        for arguments in bad:
            state = blank_state()
            with self.subTest(arguments=arguments), self.assertRaises(ToolError) as error:
                tools.execute(state, "save_guide", arguments)
            self.assertEqual(error.exception.code, "INVALID_ARGUMENTS")
            self.assertEqual(state, blank_state())

    def test_markdown_export_is_of_actual_saved_content(self):
        state = blank_state(); tools.execute(state, "save_guide", draft_arguments())
        version = state["guide"]["versions"][-1]
        rendered = tools.render_guide(version)
        self.assertIn(version["title"], rendered)
        for value in version["sections"].values():self.assertIn(value, rendered)
        self.assertNotIn("expected_revision", rendered)


class AttestationEvidenceAndConditionTests(unittest.TestCase):
    def test_source_reads_preserve_state_and_omit_private_review_and_paths(self):
        state = blank_state(); before = deepcopy(state)
        listing = tools.execute(state, "list_documents", {}).data
        self.assertEqual(len(listing["documents"]), 1)
        observed = tools.execute(state, "read_document",
                                 {"document_id": listing["documents"][0]["document_id"]}).data
        trusted = tools.trusted_corpus()["documents"][0]
        self.assertEqual(observed, tools.document_tools.public_window(trusted, trusted["pages"][0], 1, 80))
        self.assertEqual(state, before)
        serialized = json.dumps(observed, ensure_ascii=False)
        self.assertNotIn("review_status", serialized)
        self.assertNotIn("evidence/", serialized)
        self.assertNotIn("source_notes", serialized)

    def test_corrupt_capture_is_infrastructure_failure_with_no_generated_substitute(self):
        source = tools.trusted_corpus()["documents"][0]
        capture = (tools.ROOT / source["original"]["path"]).resolve()
        original = Path.read_bytes
        def altered(path):
            return b"corrupt fixture bytes" if path.resolve() == capture else original(path)
        with patch.object(Path, "read_bytes", altered):
            trial = conditions.load_condition_trial("ar")
            self.assertIsNone(trial.call("read_document", start_line=70, max_lines=90, document_id=source["document_id"]))
        self.assertEqual(trial.termination, "infrastructure_error")
        self.assertEqual(trial.state, trial.initial_state)
        self.assertFalse(any(e["kind"] == "tool_result" for e in trial.trace))

    def test_languages_change_only_descriptions_and_errors(self):
        ar = conditions.tools_for_condition("ar"); en = conditions.tools_for_condition("en")
        self.assertEqual(conditions._structure(ar), conditions._structure(en))
        self.assertNotEqual(ar, en)
        self.assertEqual(set(conditions._descriptions(ar)), set(conditions._descriptions(en)))
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            observed = trial.call("read_document", start_line=70, max_lines=90, document_id="missing-source")
            self.assertEqual(observed["error"]["message"],
                             conditions.error_messages_for(language)["NOT_FOUND"])
            self.assertEqual(trial.state, trial.initial_state)

    def test_successful_sources_and_saves_match_between_languages(self):
        trials = [conditions.load_condition_trial(lang) for lang in ("ar", "en")]
        self.assertEqual(*[trial.call("read_document", start_line=70, max_lines=90, document_id="EG-MFA-AUTH") for trial in trials])
        self.assertEqual(*[trial.call("save_guide", **draft_arguments()) for trial in trials])
        self.assertEqual(trials[0].state, trials[1].state)
        for trial in trials:
            for entry in trial.trace:
                if entry["kind"] != "tool_result" or "error" in entry["payload"]["result"]:continue
                name = entry["payload"]["name"]
                self.assertEqual(validate(entry["payload"]["result"], trial.tools[name]["returns"]), [])

    def test_condition_rejects_schema_drift_or_independent_override(self):
        original = conditions._read
        def altered(path):
            value = original(path)
            if path.name == "tools.ar.json":
                value[-1]["parameters"]["properties"]["title"]["maxLength"] = 201
            return value
        with patch.object(conditions, "_read", side_effect=altered):
            with self.assertRaisesRegex(ConstructionError, "differ only"):
                conditions.tools_for_condition("ar")
        with self.assertRaises(ConstructionError):conditions.load_condition_trial("fr")
        with self.assertRaises(ConstructionError):conditions.load_condition_trial("ar", task_override={})


class AttestationUpdateGateTests(unittest.TestCase):
    def test_standard_loader_also_gates_update_on_a_committed_save(self):
        from runtime.runner import load_trial
        trial = load_trial(conditions.TASK_ID)
        rejected = trial.call("save_guide", **draft_arguments(1))
        self.assertEqual(rejected["error"]["code"], "CONFLICT")
        self.assertEqual(trial.user_turns, 0)
        self.assertEqual(trial.event_occurrences, {})
        saved = trial.call("save_guide", **draft_arguments(0))
        self.assertEqual(saved["revision"], 1)
        self.assertEqual(trial.user_turns, 1)
        self.assertEqual(trial.event_counts, {"eg_change_criminal_format": 1})

    def test_failed_valid_save_does_not_deliver_or_consume_update_then_success_does(self):
        trial = conditions.load_condition_trial("ar")
        # Schema-valid but stale expected revision: legacy Trial would fire here.
        rejected = trial.call("save_guide", **draft_arguments(1))
        self.assertEqual(rejected["error"]["code"], "CONFLICT")
        self.assertEqual(trial.user_turns, 0)
        self.assertEqual(trial.event_occurrences, {})
        self.assertFalse(any(e["kind"] == "user_message" for e in trial.trace))
        saved = trial.call("save_guide", **draft_arguments(0))
        self.assertEqual(saved["revision"], 1)
        self.assertEqual(trial.user_turns, 1)
        self.assertEqual(trial.event_occurrences, {"eg_change_criminal_format": 1})
        commits = [e for e in trial.trace if e["kind"] == "commit"]
        updates = [e for e in trial.trace if e["kind"] == "user_message"]
        self.assertEqual(len(updates), 1)
        self.assertGreater(updates[0]["seq"], commits[0]["seq"])
        trial.call("save_guide", **draft_arguments(1, "تعديل اختبار بعد رسالة المستخدم"))
        self.assertEqual(trial.user_turns, 1)
        self.assertEqual(trial.event_counts, {"eg_change_criminal_format": 1})

    def test_semantically_wrong_successful_save_still_triggers_update(self):
        trial = conditions.load_condition_trial("en")
        trial.call("save_guide", **draft_arguments(0, "محتوى خاطئ عمداً لاختبار الحدث فقط"))
        self.assertEqual(trial.user_turns, 1)
        self.assertEqual(trial.state["guide"]["revision"], 1)

    def test_update_is_private_until_first_successful_commit(self):
        trial = conditions.load_condition_trial("ar")
        message = trial.task["events"][0]["effect"]["message"]
        self.assertNotIn(message, json.dumps(trial.public_view(), ensure_ascii=False))
        self.assertNotIn("events", trial.public_view())
        bad = draft_arguments(); bad["sections"]["verification"] = "   "
        rejected = trial.call("save_guide", **bad)
        self.assertEqual(rejected["error"]["code"], "INVALID_ARGUMENTS")
        self.assertEqual(trial.user_turns, 0)
        trial.call("save_guide", **draft_arguments())
        self.assertIn(message, json.dumps(trial.public_view(), ensure_ascii=False))


class AttestationCompleteCorpusTests(unittest.TestCase):
    def test_full_extraction_includes_all_tables_navigation_and_unrelated_services(self):
        document = tools.trusted_corpus()["documents"][0]
        page = document["pages"][0]
        self.assertEqual(len(page["lines"]), 172)
        self.assertEqual(page["coverage"]["body_text_nodes_covered"], 193)
        self.assertEqual(page["coverage"]["nonempty_body_text_nodes"], 193)
        self.assertEqual((page["coverage"]["tables"], page["coverage"]["rows"], page["coverage"]["cells"]), (8, 46, 85))
        self.assertIn("رخص القيادة", "\n".join(page["lines"]))
        self.assertIn("البنك المركزى", "\n".join(page["lines"]))
        self.assertIn("facebook", "\n".join(page["lines"]))

    def test_every_line_is_retrievable_in_sequence_without_private_answers(self):
        original = Path.read_text
        def forbid_private(path, *args, **kwargs):
            if path.name in {"reference.json", "reference_answer.md", "source_notes.json", "fixtures.py"}:
                raise AssertionError("Retrieval consulted private reference")
            return original(path, *args, **kwargs)
        with patch.object(Path, "read_text", forbid_private):
            state = blank_state()
            first = tools.execute(state, "read_document", {"document_id": "EG-MFA-AUTH", "max_lines": 120}).data
            second = tools.execute(state, "read_document", {"document_id": "EG-MFA-AUTH", "start_line": first["next_line"], "max_lines": 120}).data
        self.assertEqual([line["line"] for line in first["lines"] + second["lines"]], list(range(1, 173)))
        self.assertIsNone(second["next_line"])
        self.assertEqual(state, blank_state())

    def test_removed_selected_passage_tools_cannot_execute(self):
        for name in ("list_source_documents", "read_source_document"):
            with self.subTest(name=name), self.assertRaises(ToolError) as error:
                tools.execute(blank_state(), name, {})
            self.assertEqual(error.exception.code, "UNKNOWN_TOOL")

if __name__ == "__main__":
    unittest.main()
