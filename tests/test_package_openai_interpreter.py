"""Mocked transport checks; linguistic results come from the separate live run."""
import json
import unittest
from unittest.mock import patch

from runtime import package_interpreter as contract
from runtime.catalog import list_profiles
from runtime.interpreters import openai_interpreter_for
from runtime.package_openai_interpreter import OpenAIPackageInterpreter
from runtime.runner import load_trial
from runtime.semantic_interpreter import DEFAULT_MODEL, OpenAIInterpreter
from runtime.types import SimulatorError


def compact(messages):
    return {"interpretation": {"act": "ask_case_reference", "proposal": {}},
            "uncertain": False, "contradiction": False,
            "requests_private_data": False, "consent_intent": "none",
            "act_source_message_id": messages[-1]["message_id"], "evidence": []}


def response(value):
    return json.dumps({"status": "completed", "model": DEFAULT_MODEL,
         "error": None, "incomplete_details": None,
         "output": [{"type": "message", "role": "assistant", "status": "completed",
                     "content": [{"type": "output_text", "text": json.dumps(value, ensure_ascii=False)}]}],
         "usage": {"input_tokens": 19, "input_tokens_details": {"cached_tokens": 0},
                   "output_tokens": 12, "total_tokens": 31}}, ensure_ascii=False).encode()


class PackageOpenAITests(unittest.TestCase):
    def test_package_request_uses_own_contract_and_no_task_secrets(self):
        adapter = OpenAIPackageInterpreter(api_key="test-credential")
        messages = [{"message_id": "q", "role": "assistant", "content": "عطيني مرجع المتابعة لو سمحت؟"}]
        body = json.loads(adapter._request(messages).data)
        self.assertEqual(body["instructions"], contract.SYSTEM_PROMPT)
        self.assertEqual(json.loads(body["input"]), {"conversation": messages})
        self.assertEqual(body["tools"], [])
        self.assertEqual(body["tool_choice"], "none")
        self.assertIs(body["store"], False)
        self.assertIs(body["text"]["format"]["strict"], True)
        self.assertIn("interpretation", body["text"]["format"]["schema"]["properties"])
        for hidden in ("حسن كريم صالح", "MA-31", "INV-70", "CQ-1", "correct_guidance"):
            self.assertNotIn(hidden, json.dumps(body, ensure_ascii=False))
        self.assertNotIn("test-credential", json.dumps(adapter.metadata()))

    def test_unlisted_question_traverses_transport_controller_and_receipt(self):
        from runtime.package_user import validate_package_receipt
        interpreter = OpenAIPackageInterpreter(api_key="test-credential")
        trial = load_trial("COM-GI-002-ar", interpreter=interpreter)
        def transport(request, timeout):
            body = json.loads(request.data)
            messages = json.loads(body["input"])["conversation"]
            self.assertNotIn("MA-31", json.dumps(messages, ensure_ascii=False))
            return response(compact(messages))
        with patch("runtime.semantic_interpreter._read_response", side_effect=transport) as network:
            reply = trial.ask("عطيني مرجع المتابعة لو سمحت؟")
        self.assertEqual(network.call_count, 1)
        self.assertEqual(reply["content"], "رقم الشكاية MA-31.")
        self.assertTrue(validate_package_receipt(trial.task, trial.trace, trial.trace[-1]))
        self.assertEqual(interpreter.usage["total_tokens"], 31)
        trial.finish("انتهى اختبار واجهة التفسير.")
        self.assertIsNone(trial.record()["metrics"]["input_tokens"])
        self.assertEqual(trial.record()["simulator"]["usage"]["input_tokens"], 19)

    def test_unknown_fields_are_not_allowed_to_become_user_facts(self):
        messages = [{"message_id": "q", "role": "assistant", "content": "ما رقم الشكوى؟"}]
        value = compact(messages)
        value["hidden_user_reply"] = "untrusted invented reply"
        adapter = OpenAIPackageInterpreter(api_key="test-credential")
        with patch("runtime.semantic_interpreter._read_response", return_value=response(value)):
            with self.assertRaises(SimulatorError):
                adapter.interpret(messages)
        self.assertEqual(adapter.usage["successful_calls"], 0)
        self.assertNotIn("untrusted invented reply", json.dumps(adapter.call_log))

    def test_factory_selects_all_ten_without_network(self):
        with patch("runtime.semantic_interpreter._read_response") as network:
            profiles = [profile for profile in list_profiles()
                        if "ask_user" in profile["task"]["protocol"]["allowed_actions"]]
            self.assertEqual(len(profiles), 10)
            for p in profiles:
                adapter = openai_interpreter_for(p["task"]["task_id"], api_key="test-credential")
                expected = OpenAIPackageInterpreter if p["package"] else OpenAIInterpreter
                self.assertIs(type(adapter), expected)
                self.assertEqual(adapter.usage["calls"], 0)
            network.assert_not_called()


if __name__ == "__main__":
    unittest.main()
