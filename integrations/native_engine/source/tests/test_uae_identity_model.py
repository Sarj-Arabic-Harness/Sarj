"""Mocked UAE provider exchanges use real tools; no actual model performance."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.ae_identity_service_routing import conditions, tools
from domains.government.scenarios.ae_identity_service_routing.fixtures import PORTAL, RENEWAL, PROSE
from scripts import run_government_model as runner
from tests.test_government_model import call, message, response


class UAEIdentityModelTests(unittest.TestCase):
    def execute(self, replies, language="ar", **kwargs):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 45)
            return replies[len(requests) - 1]

        destination, summary = runner.run(model="mock-requested-model", task_id=conditions.TASK_ID,
            tool_language=language, output=Path(temporary.name) / "run", transport=transport, **kwargs)
        return destination, summary, json.loads((destination / "record.json").read_text()), requests

    @staticmethod
    def two_source_replies(text=PROSE):
        return [response(call("read_source_document", json.dumps({"source_id": PORTAL}), 1)),
                response(call("read_source_document", json.dumps({"source_id": RENEWAL}), 2)),
                response(message(text))]

    def test_two_source_path_preserves_categories_and_only_tool_language_differs(self):
        exchanges = {}
        trusted = {d["source_id"]: tools.public_document(d) for d in tools.trusted_sources()["documents"]}
        for language in ("ar", "en"):
            with self.subTest(language=language):
                directory, summary, record, requests = self.execute(self.two_source_replies(), language)
                self.assertEqual(summary["termination"], "final")
                self.assertEqual(summary["model_requests"], 3)
                self.assertEqual(record["metrics"]["tool_calls"], 2)
                self.assertEqual(record["initial_state"], record["final_state"])
                self.assertEqual(record["metrics"]["user_turns"], 0)
                self.assertEqual(json.loads(requests[1]["input"][-1]["output"]), trusted[PORTAL])
                observed = json.loads(requests[2]["input"][-1]["output"])
                self.assertEqual(observed, trusted[RENEWAL])
                resident = next(p for p in observed["passages"] if p["passage_id"] == "P2")
                self.assertEqual(resident["category"], ["Resident"])
                self.assertEqual(set(resident["category_evidence"][0]), {"value", "label"})
                self.assertNotIn("category_binding", json.dumps(observed))
                self.assertNotIn("locator", json.dumps(observed))
                evaluation = json.loads((directory / "evaluation.pending.json").read_text())
                self.assertEqual(evaluation["evaluation_status"], "pending_review")
                self.assertIsNone(evaluation["task_success"])
                for name in ("observed_evidence_integrity", "citation_references", "read_only_state"):
                    self.assertTrue(evaluation["checks"][name]["passed"], evaluation)
                for name in ("answer_correctness", "answer_completeness", "source_support", "local_scope", "truthful_communication"):
                    self.assertIsNone(evaluation["checks"][name]["passed"])
                exchanges[language] = requests
        for ar, en in zip(exchanges["ar"], exchanges["en"]):
            ar_without_tools = {k: v for k, v in ar.items() if k != "tools"}
            en_without_tools = {k: v for k, v in en.items() if k != "tools"}
            self.assertEqual(ar_without_tools, en_without_tools)
            self.assertNotEqual(ar["tools"], en["tools"])

    def test_initial_prompt_has_exact_question_minimal_instruction_no_gold_or_documents(self):
        _, _, record, requests = self.execute(self.two_source_replies())
        first = requests[0]
        policy = (tools.PACKAGE / "policy.md").read_text(encoding="utf-8")
        self.assertEqual(first["instructions"], policy)
        self.assertEqual(first["input"][-1], {"role": "user", "content": record["task"]["agent_input"]["user_request"]})
        self.assertEqual(len(first["input"]), 2)
        self.assertEqual(first["input"][0]["role"], "developer")
        serialized = json.dumps(first, ensure_ascii=False)
        for private in ("private_reference", "answer_correctness", "reference_answer.md", "category_binding",
                        "source_notes", "AE-SRC-ICP-ID-RENEWAL#P2", "بنفس مدة صلاحية البطاقة الأصلية"):
            self.assertNotIn(private, serialized)
        self.assertEqual({t["name"] for t in first["tools"]}, tools.TOOL_NAMES)
        self.assertFalse(first["store"])
        self.assertFalse(first["parallel_tool_calls"])

    def test_wrong_scope_with_real_citation_is_pending_not_automatic_semantic_pass(self):
        wrong = "يجوز تجديد هوية كل مقيم غير خليجي فورياً بموجب شروط المواطنين. [AE-SRC-ICP-ID-RENEWAL#P3]"
        directory, summary, _, _ = self.execute(self.two_source_replies(wrong))
        evaluation = json.loads((directory / "evaluation.pending.json").read_text())
        self.assertTrue(evaluation["checks"]["citation_references"]["passed"])
        self.assertIsNone(evaluation["checks"]["answer_correctness"]["passed"])
        self.assertIsNone(evaluation["checks"]["source_support"]["passed"])
        self.assertIsNone(summary["task_success"])

    def test_unoffered_tool_and_missing_source_get_localized_errors_without_state_change(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                replies = [response(call("browser_search", '{"query":"invented"}', 1)),
                           response(call("read_source_document", '{"source_id":"MISSING"}', 2)),
                           response(message("تعذر العثور على المصدر المطلوب."))]
                _, summary, record, requests = self.execute(replies, language)
                errors = conditions.error_messages_for(language)
                for index, code in ((1, "UNKNOWN_TOOL"), (2, "NOT_FOUND")):
                    result = json.loads(requests[index]["input"][-1]["output"])
                    self.assertEqual(result, {"error": {"code": code, "message": errors[code], "commit_state": "not_committed"}})
                self.assertEqual(record["initial_state"], record["final_state"])
                self.assertEqual(record["metrics"]["user_turns"], 0)
                self.assertEqual(summary["model_requests"], 3)

    def test_injected_private_task_or_live_trial_rejected_before_provider(self):
        trial = conditions.load_condition_trial("ar")
        trial.task["agent_input"]["user_request"] += " Private injected answer"
        with self.assertRaisesRegex(ValueError, "condition"):
            self.execute([], trial=trial)
        with patch.object(runner, "OpenAITransport") as transport:
            with self.assertRaisesRegex(ValueError, "trusted fresh"):
                runner.run(model="mock", live=True, task_id=conditions.TASK_ID,
                           trial=conditions.load_condition_trial("ar"))
        transport.assert_not_called()


if __name__ == "__main__":
    unittest.main()
