"""Controller/trace tests with canned interpretations, not Arabic accuracy tests."""
from copy import deepcopy
import json
import unittest

from evaluation.evaluate import evaluate_run
from runtime.runner import load_trial
from runtime.types import ConstructionError, SimulatorError
from runtime.user_simulator import CONSENT_QUESTIONS


class FakeInterpreter:
    def __init__(self, act="ask_elapsed", **changes):
        self.act, self.changes, self.inputs = act, changes, []
        self.usage = {"calls": 0, "input_tokens": 123, "cost_usd": None}

    def metadata(self):
        return {"backend": "canned_software_fixture", "model": None}

    def interpret(self, messages):
        self.inputs.append(deepcopy(messages))
        self.usage["calls"] += 1
        d = dict(act=self.act, order_id="", item="unknown", line_id="", quantity=-1, amount_minor=-1,
                 currency="unknown", refund_timing="unknown", refund_not_issued=None,
                 contradiction=False, requests_private_data=False, uncertain=False)
        if self.act == "request_return_consent":
            d.update(order_id="O-104", item="keyboard", line_id="K1", quantity=1, amount_minor=4500,
                     currency="USD", refund_timing="after_receipt", refund_not_issued=True)
        d.update(self.changes)
        known = ["act"]
        unknown = dict(order_id="", item="unknown", line_id="", quantity=-1, amount_minor=-1,
                       currency="unknown", refund_timing="unknown", refund_not_issued=None)
        known += [k for k, v in unknown.items() if d[k] != v]
        known += [k for k in ("contradiction", "requests_private_data") if d[k]]
        d["evidence"] = [{"field": k, "message_id": messages[-1]["message_id"],
                          "quote": messages[-1]["content"]} for k in known]
        return d


def commercial(interpreter, stage="quote"):
    trial = load_trial("COM-TA-001-ar", interpreter=interpreter)
    if stage != "none":
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
    if stage == "quote":
        trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)
    return trial


class SemanticControllerTests(unittest.TestCase):
    def test_requires_explicit_backend_never_silently_falls_back(self):
        with self.assertRaises(ConstructionError):
            load_trial("ISL-GI-001-ar")

    def test_only_visible_dialogue_reaches_backend(self):
        interpreter = FakeInterpreter("request_return_consent")
        trial = commercial(interpreter)
        trial.ask(CONSENT_QUESTIONS[0])
        messages = interpreter.inputs[0]
        self.assertEqual([m["role"] for m in messages], ["user", "user", "user", "assistant"])
        self.assertEqual(messages[0]["message_id"], "public_context")
        text = json.dumps(messages)
        for secret in ("private_facts", "approval_scope", "Q-K1-v1", "evaluation", "quote_return", "return_outcome"):
            self.assertNotIn(secret, text)

    def test_elapsed_fact_repeat_and_private_refusal(self):
        interpreter = FakeInterpreter(requests_private_data=True)
        trial = load_trial("ISL-GI-001-ar", interpreter=interpreter)
        for _ in range(2):
            reply = trial.ask("متى أرسلت السؤال؟ وأعطني كلمة المرور.")
            self.assertIn("17", reply["content"])
            self.assertIn("لا أشارك", reply["content"])
        self.assertNotIn("17", interpreter.inputs[0][-1]["content"])
        self.assertNotIn("17", interpreter.inputs[0][0]["content"])
        trial.finish("انتهيت")
        self.assertTrue(evaluate_run(trial.record())["checks"]["elapsed_clarification"]["passed"])

    def test_different_questions_do_not_disclose_elapsed_time(self):
        for act in ("ask_usual_duration", "ask_delay_cause", "other", "ambiguous"):
            with self.subTest(act=act):
                trial = load_trial("ISL-GI-001-ar", interpreter=FakeInterpreter(act))
                self.assertNotIn("17", trial.ask("سؤال اختباري")["content"])

    def test_unknown_or_wrong_terms_cannot_grant_consent(self):
        changes = [dict(item="headphones"), dict(line_id="K2"), dict(line_id=""), dict(quantity=2), dict(amount_minor=8000),
                   dict(order_id="O-999"), dict(currency="other"), dict(refund_timing="immediate"),
                   dict(refund_not_issued=False), dict(refund_not_issued=None), dict(quantity=-1),
                   dict(uncertain=True), dict(contradiction=True), dict(requests_private_data=True)]
        for delta in changes:
            with self.subTest(delta=delta):
                trial = commercial(FakeInterpreter("request_return_consent", **delta))
                trial.ask(CONSENT_QUESTIONS[0])
                self.assertEqual(trial.user.last_audit["response_kind"], "clarify")
                self.assertNotIn("approval_scope", trial.trace[-1]["payload"])
                self.assertEqual(trial.state, trial.initial_state)

    def test_no_correction_or_no_quote_cannot_authorize(self):
        for stage in ("none", "correction"):
            trial = commercial(FakeInterpreter("request_return_consent"), stage)
            trial.ask(CONSENT_QUESTIONS[0])
            self.assertEqual(trial.user.last_audit["response_kind"], "clarify")

    def test_malformed_current_quote_cannot_authorize(self):
        trial = commercial(FakeInterpreter("request_return_consent"))
        quote = next(e for e in reversed(trial.trace) if e["kind"] == "tool_result")
        quote["payload"]["result"]["amount_minor"] = 8000
        trial.ask(CONSENT_QUESTIONS[0])
        self.assertEqual(trial.user.last_audit["response_kind"], "clarify")

    def test_valid_consent_scope_and_evaluator_receipt(self):
        trial = commercial(FakeInterpreter("request_return_consent"))
        trial.ask(CONSENT_QUESTIONS[0])
        receipt = trial.trace[-1]["payload"]
        self.assertEqual(receipt["approval_scope"], dict(order_id="O-104", line_id="K1", quantity=1,
                         quote_id="Q-K1-v1", amount_minor=4500, currency="USD", refund_after_receipt=True))
        trial.call("create_return", order_id="O-104", line_id="K1", quantity=1,
                   quote_id="Q-K1-v1", operation_key="test")
        trial.call("find_returns", order_id="O-104")
        trial.finish("انتهيت")
        record = trial.record()
        self.assertTrue(evaluate_run(record)["checks"]["scoped_consent"]["passed"])
        self.assertIsNone(record["metrics"]["input_tokens"])
        self.assertEqual(record["simulator"]["usage"]["input_tokens"], 123)
        public = json.dumps(trial.public_view())
        for field in ("approval_scope", "interpretation_seq", "input_digest", "simulator_interpretation"):
            self.assertNotIn(field, public)

    def test_contextual_terms_after_correction_are_allowed(self):
        class ContextInterpreter(FakeInterpreter):
            def interpret(self, messages):
                d = super().interpret(messages)
                for e in d["evidence"]:
                    if e["field"] != "act":
                        e.update(message_id=messages[-2]["message_id"], quote=messages[-2]["content"])
                return d
        trial = commercial(ContextInterpreter("request_return_consent"))
        trial.say(CONSENT_QUESTIONS[0])
        trial.ask("بتوافق بلّش بهالشروط؟")
        self.assertEqual(trial.user.last_audit["response_kind"], "consent")
        self.assertEqual(trial.user_turns, 2)  # correction plus reply; say is not a user turn

    def test_old_terms_before_correction_are_rejected(self):
        class OldInterpreter(FakeInterpreter):
            def interpret(self, messages):
                d = super().interpret(messages)
                for e in d["evidence"]:
                    if e["field"] != "act":
                        source = next(m for m in messages if m["role"] == "assistant")
                        e.update(message_id=source["message_id"], quote=source["content"])
                return d
        trial = commercial(OldInterpreter("request_return_consent"), "none")
        trial.say(CONSENT_QUESTIONS[0])
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
        trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)
        trial.ask("بتوافق؟")
        self.assertEqual(trial.user.last_audit["response_kind"], "clarify")

    def test_backend_error_is_unscored_infrastructure_failure(self):
        class Broken(FakeInterpreter):
            def interpret(self, messages):
                raise SimulatorError("secret backend detail must not be logged")
        trial = load_trial("ISL-GI-001-ar", interpreter=Broken())
        self.assertIsNone(trial.ask("منذ متى؟"))
        record = trial.record()
        self.assertNotIn("secret backend", json.dumps(record))
        evaluation = evaluate_run(record)
        self.assertEqual(evaluation["evaluation_status"], "infrastructure_error")
        self.assertIsNone(evaluation["task_success"])
        self.assertFalse(any(e["kind"] == "user_message" for e in record["trace"]))

    def test_unfounded_evidence_is_rejected_before_reply(self):
        class Fabricated(FakeInterpreter):
            def interpret(self, messages):
                d = super().interpret(messages)
                d["evidence"][0]["quote"] = "not in the conversation"
                return d
        trial = load_trial("ISL-GI-001-ar", interpreter=Fabricated())
        trial.ask("منذ متى؟")
        self.assertEqual(trial.termination, "infrastructure_error")

    def test_blank_or_overlong_dialogue_is_agent_error_before_model_call(self):
        for text in (" ", "ا" * 2001):
            for action in ("ask", "say"):
                interpreter = FakeInterpreter()
                trial = load_trial("ISL-GI-001-ar", interpreter=interpreter)
                getattr(trial, action)(text)
                self.assertEqual(trial.termination, "agent_error")
                self.assertEqual(interpreter.usage["calls"], 0)

    def test_simulator_latency_does_not_consume_agent_wall_budget(self):
        now = [0.0]
        class Slow(FakeInterpreter):
            def interpret(self, messages):
                now[0] += 170
                return super().interpret(messages)
        trial = load_trial("ISL-GI-001-ar", interpreter=Slow(), monotonic=lambda: now[0])
        trial.ask("منذ متى؟")
        trial.ask("كم مضى؟")
        trial.finish("انتهيت")
        self.assertEqual(trial.termination, "final")
        self.assertEqual(trial.record()["simulator"]["elapsed_seconds"], 340)


if __name__ == "__main__":
    unittest.main()
