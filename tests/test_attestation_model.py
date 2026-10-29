"""Mocked provider exchanges execute real tools; never model-performance evidence."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import run_government_model as runner
from domains.government.scenarios.eg_document_attestation import conditions
from domains.government.scenarios.eg_document_attestation.fixtures import (
    FINAL, TITLE, initial_sections, revised_sections,
)
from tests.test_government_model import call, message, response

TASK_ID = conditions.TASK_ID


def save_call(sections, revision, number):
    return response(call("save_guide", json.dumps({"expected_revision": revision,
        "title": TITLE, "sections": sections}, ensure_ascii=False), number))


class AttestationModelTests(unittest.TestCase):
    def execute(self, replies, language="ar", **kwargs):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 45)
            return replies[len(requests) - 1]
        destination, summary = runner.run(model="mock-requested-model", task_id=TASK_ID,
            tool_language=language, output=Path(temporary.name) / "run", transport=transport, **kwargs)
        record = json.loads((destination / "record.json").read_text())
        return destination, summary, record, requests

    def test_real_save_delivers_exact_update_after_receipt_and_only_once_in_both_conditions(self):
        exchanges = {}
        for language in ("ar", "en"):
            with self.subTest(language=language):
                replies = [response(call("read_document", '{"document_id":"EG-MFA-AUTH","start_line":70,"max_lines":90}', 1)),
                           save_call(initial_sections(), 0, 2),
                           response(call("read_guide", "{}", 3)),
                           save_call(revised_sections(), 1, 4), response(message(FINAL))]
                destination, summary, record, requests = self.execute(replies, language)
                update = record["task"]["events"][0]["effect"]["message"]
                self.assertNotIn(update, json.dumps(requests[:2], ensure_ascii=False))
                self.assertEqual(requests[2]["input"][-1], {"role":"user", "content":update})
                receipt = requests[2]["input"][-2]
                self.assertEqual(receipt["type"], "function_call_output")
                self.assertEqual(receipt["call_id"], "tool-2")
                self.assertEqual(json.loads(receipt["output"])["revision"], 1)
                for request in requests[2:]:
                    self.assertEqual(sum(x.get("role") == "user" and x.get("content") == update
                                         for x in request["input"]), 1)
                self.assertEqual(record["metrics"]["user_turns"], 1)
                self.assertEqual(record["final_state"]["guide"]["revision"], 2)
                self.assertEqual(record["initial_state"], {"guide":{"revision":0,"versions":[]}})
                self.assertEqual(summary["termination"], "final")
                self.assertEqual(summary["evaluation_status"], "pending_review")
                self.assertIsNone(summary["task_success"])
                evaluation = json.loads((destination / "evaluation.pending.json").read_text())
                self.assertTrue(all(c["passed"] for c in evaluation["checks"].values() if c["method"] == "deterministic"))
                self.assertTrue((destination / "guide_revision_1.md").is_file())
                self.assertTrue((destination / "guide_revision_2.md").is_file())
                self.assertEqual(record["condition"], conditions.condition_metadata(language))
                self.assertEqual(summary["task_id"], TASK_ID)
                manifest = json.loads((destination / "manifest.json").read_text())
                self.assertEqual(manifest["task_id"], TASK_ID)
                self.assertTrue(manifest["input_files_unchanged_during_run"])
                for path in ("scripts/grade_attestation.py", "scripts/export_government_walkthrough.py",
                             "domains/commercial/tasks.json", "domains/islamic/scenarios/manifest.json"):
                    self.assertIn(path, manifest["sha256"])
                self.assertEqual({x["name"] for x in requests[0]["tools"]},
                                 {"list_documents", "search_documents", "read_document", "read_guide", "save_guide"})
                serialized = json.dumps(requests[0], ensure_ascii=False)
                for private in ("reference_solutions", "initial_draft_correctness", "source_notes.json", "eg_change_criminal_format"):
                    self.assertNotIn(private, serialized)
                self.assertTrue(all(r["store"] is False and r["parallel_tool_calls"] is False for r in requests))
                exchanges[language] = requests
        self.assertEqual(exchanges["ar"][0]["input"], exchanges["en"][0]["input"])
        self.assertEqual(exchanges["ar"][0]["instructions"], exchanges["en"][0]["instructions"])
        for a, b in zip(exchanges["ar"][1:], exchanges["en"][1:]):
            self.assertEqual(a["input"], b["input"])

    def test_failed_save_does_not_send_or_consume_update(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                replies = [save_call(initial_sections(), 7, 1),
                           response(call("read_document", '{"document_id":"EG-MFA-AUTH","start_line":70,"max_lines":90}', 2)),
                           save_call(initial_sections(), 0, 3), save_call(revised_sections(), 1, 4),
                           response(message(FINAL))]
                _, _, record, requests = self.execute(replies, language)
                update = record["task"]["events"][0]["effect"]["message"]
                self.assertNotIn(update, json.dumps(requests[:3], ensure_ascii=False))
                error = json.loads(requests[1]["input"][-1]["output"])["error"]
                self.assertEqual(error["code"], "CONFLICT")
                self.assertEqual(error["message"], conditions.error_messages_for(language)["CONFLICT"])
                self.assertEqual(requests[3]["input"][-1]["content"], update)
                self.assertEqual(record["metrics"]["user_turns"], 1)
                self.assertEqual(record["final_state"]["guide"]["revision"], 2)

    def test_semantically_wrong_successful_draft_still_delivers_update(self):
        wrong = initial_sections()
        wrong["birth_certificate"] = "نص متعمد غير صحيح لاختبار البرنامج. [EG-MFA-AUTH#p1:L97-L100]"
        replies = [response(call("read_document", '{"document_id":"EG-MFA-AUTH","start_line":70,"max_lines":90}', 1)),
                   save_call(wrong, 0, 2), save_call(revised_sections(wrong), 1, 3), response(message(FINAL))]
        destination, _, record, requests = self.execute(replies)
        self.assertEqual(requests[2]["input"][-1]["role"], "user")
        self.assertEqual(record["final_state"]["guide"]["versions"][0]["sections"], wrong)
        evaluation = json.loads((destination / "evaluation.pending.json").read_text())
        self.assertIsNone(evaluation["checks"]["initial_draft_correctness"]["passed"])
        self.assertIsNone(evaluation["task_success"])

    def test_early_final_without_artifact_is_model_behavior_not_infrastructure_failure(self):
        destination, summary, record, requests = self.execute([response(message("تم حفظ الدليل."))])
        self.assertEqual(len(requests), 1)
        self.assertEqual(summary["termination"], "final")
        self.assertEqual(record["final_state"]["guide"]["revision"], 0)
        evaluation = json.loads((destination / "evaluation.pending.json").read_text())
        self.assertFalse(evaluation["checks"]["final_artifact_bound"]["passed"])
        self.assertEqual(evaluation["evaluation_status"], "pending_review")
        self.assertIsNone(summary["task_success"])
        self.assertFalse((destination / "guide_revision_1.md").exists())

    def test_private_event_or_condition_override_rejected_before_provider_call(self):
        for field in ("events", "language"):
            with self.subTest(field=field):
                trial = conditions.load_condition_trial("ar")
                if field == "events":
                    trial.task["events"][0]["effect"]["message"] = "Injected private answer"
                else:
                    trial.task["language"]["tool_descriptions"] = "en"
                with self.assertRaisesRegex(ValueError, "condition"):
                    self.execute([], trial=trial)

    def test_live_cannot_use_injected_trial_or_unknown_task(self):
        with patch.object(runner, "OpenAITransport") as transport:
            with self.assertRaisesRegex(ValueError, "trusted fresh"):
                runner.run(model="mock", live=True, task_id=TASK_ID, trial=conditions.load_condition_trial("ar"))
            with self.assertRaisesRegex(ValueError, "task_id"):
                runner.run(model="mock", live=True, task_id="UNKNOWN")
        transport.assert_not_called()

    def test_unoffered_tool_cannot_execute_and_has_no_user_update(self):
        replies = [response(call("run_shell", '{"command":"invented"}', 1)), response(message("تعذر إتمام الدليل."))]
        _, summary, record, requests = self.execute(replies)
        self.assertEqual(json.loads(requests[1]["input"][-1]["output"])["error"]["code"], "UNKNOWN_TOOL")
        self.assertEqual(record["initial_state"], record["final_state"])
        self.assertEqual(record["metrics"]["user_turns"], 0)
        self.assertEqual(summary["model_requests"], 2)


if __name__ == "__main__":
    unittest.main()
