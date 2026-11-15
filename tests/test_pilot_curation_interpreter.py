"""No-network tests of the private-controller/public-interpreter boundary."""
from copy import deepcopy
import json
from pathlib import Path
from types import SimpleNamespace
import unittest

from integrations.pilot_curation.interpreter import QuestionInterpreter, public_topics
from integrations.pilot_curation.pack import CurationPack
from integrations.pilot_curation.source import read
from runtime.runner import ReplayAgent

ROOT = Path(__file__).resolve().parents[1]


class FakeTransport:
    def __init__(self, value):
        self.value, self.requests, self.closed = value, [], False

    def generate(self, messages, timeout):
        self.requests.append(messages)
        if isinstance(self.value, Exception):
            raise self.value
        return SimpleNamespace(completion=json.dumps(self.value, ensure_ascii=False), usage=None,
            model="offline-fake", stop_reason="stop", choices=[SimpleNamespace(message=SimpleNamespace(tool_calls=[]))])

    def close(self):
        self.closed = True


class InterpreterTests(unittest.TestCase):
    def setUp(self):
        self.pack = CurationPack(ROOT, {"pack_id": "test"})
        self.task = next(t for t in self.pack.tasks() if t["task_id"] == "ISL-TA-004-ar")
        self.package = self.pack.source / self.pack.entry(self.task)["package"]
        self.rules = read(self.package / "simulator_rules.json")

    def test_topic_contract_excludes_expected_values_and_private_replies(self):
        text = json.dumps(public_topics(self.rules), ensure_ascii=False)
        for private in ("PERSON-401", "DEED-401", "maintenance_responsibility", self.rules["rules"][0]["reply"]):
            self.assertNotIn(private, text)
        self.assertIn("questioner_id", text)

    def test_dialect_intents_are_transport_classified_not_exact_question_matched(self):
        questions = ["هل أنت صاحب الاستفتاء، وما السؤال المحدد؟", "إنت صاحب السؤال؟ شو بدك تسأل؟", "إنت صاحب السؤال؟ شنو سؤالك؟"]
        for question in questions:
            value = {"intent": "ask_question_scope", "uncertain": False, "intent_evidence": question,
                     "preview": {}, "preview_evidence": {}}
            fake = FakeTransport(value)
            interpreter = QuestionInterpreter(self.rules, fake)
            self.assertEqual(interpreter.interpret(question, {"conversation": []}), value)
            text = fake.requests[0][1].content
            self.assertNotIn("PERSON-401", text)
            self.assertNotIn(self.rules["rules"][0]["reply"], text)
            self.assertEqual(len(interpreter.calls), 1)

    def test_unsourced_spans_or_private_slot_guess_rejected(self):
        question = "هل توافق؟"
        fixture = deepcopy(read(self.package / "reference.json")["steps"][5]["fixture_interpretation"])
        fake = FakeTransport(fixture)
        with self.assertRaises(ValueError):
            QuestionInterpreter(self.rules, fake).interpret(question, {"conversation": []})

    def test_hybrid_failure_is_infrastructure_and_no_user_reply(self):
        self.pack.configure_user({"mode": "hybrid", "model": "offline/fake"})
        fake = FakeTransport({"intent": "anything", "reply": "I approve"})
        self.pack.make_interpreter_transport = lambda settings: fake
        record = self.pack.run(self.task, ReplayAgent([{"type": "ask_user", "question": "ما السؤال؟"}]))
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(record["metrics"]["user_turns"], 0)
        self.assertEqual(record["user_simulator"]["inference_calls"][0]["status"], "invalid_interpretation")
        self.assertTrue(fake.closed)

    def test_valid_but_unmatched_approval_cannot_grant_consent(self):
        question = "هل توافق على أي تغيير؟"
        fake = FakeTransport({"intent": "unknown", "uncertain": True,
            "intent_evidence": "", "preview": {}, "preview_evidence": {}})
        self.pack.configure_user({"mode": "hybrid", "model": "offline/fake"})
        self.pack.make_interpreter_transport = lambda settings: fake
        record = self.pack.run(self.task, ReplayAgent([{"type": "ask_user", "question": question},
                                                      {"type": "final", "content": "لم أنفذ شيئاً."}]))
        replies = [e["payload"] for e in record["curation_record"]["trace"] if e["kind"] == "user_message"]
        self.assertEqual(replies[0]["rule_id"], "fallback")
        self.assertNotIn("approval_scope", replies[0])
        self.assertEqual(record["initial_state"], record["final_state"])

    def test_typed_null_and_false_remain_distinct(self):
        from integrations.pilot_curation.interpreter import slot_type
        self.assertEqual(slot_type(None), ["null", "string"])
        self.assertEqual(slot_type(False), "boolean")
        self.assertEqual(slot_type(0), "integer")

    def test_overlimit_question_does_not_call_interpreter(self):
        self.pack.configure_user({"mode": "hybrid", "model": "offline/fake"})
        fake = FakeTransport(RuntimeError("Should not be called"))
        self.pack.make_interpreter_transport = lambda settings: fake
        record = self.pack.run(self.task, ReplayAgent([{"type": "ask_user", "question": "س" * 3000}]))
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(fake.requests, [])

    def test_complete_json_with_truncated_finish_does_not_authorize(self):
        value = {"intent": "ask_question_scope", "uncertain": False,
                 "intent_evidence": "ما السؤال؟", "preview": {}, "preview_evidence": {}}
        fake = FakeTransport(value)
        original = fake.generate
        def truncated(messages, timeout):
            output = original(messages, timeout)
            output.stop_reason = "max_tokens"
            return output
        fake.generate = truncated
        interpreter = QuestionInterpreter(self.rules, fake)
        with self.assertRaises(ValueError):
            interpreter.interpret("ما السؤال؟", {"conversation": []})
        self.assertEqual(interpreter.calls[0]["stop_reason"], "max_tokens")


if __name__ == "__main__":
    unittest.main()
