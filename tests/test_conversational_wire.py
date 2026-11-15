"""Versioned user-role delivery and provider truncation evidence regressions."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from inspect_ai.model import ChatCompletionChoice, ChatMessageAssistant, ModelOutput
from inspect_ai.tool import ToolCall
from runtime.adapters import AgentBudgetExceeded, ModelTransportError
from runtime.contracts import AgentProtocolError
from runtime.experiments import resolve_config
from runtime.native_tools import NativeToolAgent


ROOT = Path(__file__).resolve().parents[1]


def public_view():
    return {"agent_input": {"user_request": "طلب عام"}, "policy": "سياسة عامة",
            "tools": [], "conversation": [],
            "protocol": {"allowed_actions": ["ask_user", "final"],
                         "limits": {"max_wall_seconds": 60}, "response_schema": {"type": "string"}}}


class WireTransport:
    model_id = "mockllm/conversational-wire"
    generation = {}
    provider_receipt = None

    def __init__(self, output=None):
        self.requests = []
        self.output = output

    def generate_tools(self, messages, tools, timeout):
        self.requests.append(deepcopy(messages))
        if self.output is not None:
            return self.output
        call = ToolCall(id="provider-question-1", function="sarj_ask_user", arguments={"question": "هل توافق؟"})
        return ModelOutput(model=self.model_id, choices=[ChatCompletionChoice(
            message=ChatMessageAssistant(content="", tool_calls=[call]), stop_reason="tool_calls")])

    def close(self):
        pass


class ConversationalWireTests(unittest.TestCase):
    def make_exchange(self, delivery="user_message"):
        transport = WireTransport()
        agent = NativeToolAgent(transport, user_reply_delivery=delivery)
        view = public_view()
        action = agent(view)
        view["conversation"] = [{"role": "assistant", "content": action["question"]},
                                {"role": "user", "content": "لا أوافق على هذا التغيير."}]
        return agent, view

    def test_ask_user_completes_tool_protocol_then_delivers_actual_user_role(self):
        agent, view = self.make_exchange()
        messages = agent._messages(view)
        self.assertEqual([m.role for m in messages[-3:]], ["assistant", "tool", "user"])
        self.assertEqual(messages[-2].tool_call_id, "provider-question-1")
        self.assertEqual(messages[-1].text, "لا أوافق على هذا التغيير.")
        self.assertNotIn("لا أوافق", messages[-2].text)
        self.assertEqual(json.loads(messages[-2].text), {"status": "delivered", "user_response_follows": True})
        recovered = [m for item in messages for m in (item.metadata or {}).get("sarj_public_messages", [])]
        self.assertEqual(recovered, view["conversation"])
        self.assertEqual(agent.metadata()["user_reply_delivery"], "user_message")

    def test_rebuilding_request_does_not_repeat_user_reply(self):
        agent, view = self.make_exchange()
        first = agent._messages(view)
        second = agent._messages(view)
        self.assertEqual([m.model_dump(exclude={"id"}) for m in first],
                         [m.model_dump(exclude={"id"}) for m in second])
        self.assertEqual(sum(m.text == "لا أوافق على هذا التغيير." for m in second), 1)

    def test_old_delivery_remains_unchanged_for_baseline_controls(self):
        agent, view = self.make_exchange("tool_result")
        messages = agent._messages(view)
        self.assertEqual(messages[-1].role, "tool")
        self.assertEqual(json.loads(messages[-1].text), {"conversation": view["conversation"]})

    def test_question_proposal_metadata_must_match_the_dispatched_action(self):
        for proposal in (None, {"operation": "test", "draft_id": "current"}):
            agent, view = self.make_exchange()
            agent.pending_call[2]["proposal"] = proposal
            view["conversation"][0]["proposal"] = deepcopy(proposal)
            self.assertEqual(agent._messages(view)[-1].role, "user")
        agent, view = self.make_exchange()
        view["conversation"][0]["proposal"] = {"draft_id": "different"}
        with self.assertRaises(AgentProtocolError):
            agent._messages(view)

    def test_actual_education_and_healthcare_sessions_deliver_to_native_agent(self):
        from integrations.pilot_data.pack import register
        from runtime.packs import PackRegistry
        registry = PackRegistry()
        register(registry, ROOT)
        pack = registry.get("sarj-pilot-agent40-ar")
        pack.configure_user({"mode": "conversational", "model": "mockllm/user"})
        class NaturalUserTransport:
            def generate_tools(self, messages, tools, timeout):
                return ModelOutput.from_content("mockllm/user", "أحتاج توضيح التفاصيل قبل الموافقة.")
            def close(self):
                pass
        pack.bind_user_transport(NaturalUserTransport)
        for tid in ("SARJ-ES2-MD-5000012-ar", "SARJ-HC1-MAB-task7_1-ar"):
            with self.subTest(task=tid):
                task = next(t for t in pack.tasks() if t["task_id"] == tid)
                session = pack.open_session(task)
                agent = NativeToolAgent(WireTransport(), user_reply_delivery="user_message")
                try:
                    self.assertTrue(session.advance())
                    action = agent(session.public_view())
                    session.step(action)
                    messages = agent._messages(session.public_view())
                    self.assertEqual(messages[-1].role, "user")
                    self.assertEqual(messages[-1].text, "أحتاج توضيح التفاصيل قبل الموافقة.")
                    self.assertEqual(messages[-2].tool_call_id, "provider-question-1")
                finally:
                    session.close()
                    agent.close()

    def test_all20_selected_core_controls_finish_through_native_conversational_wire(self):
        from runtime.adapters import attach_agent_usage
        from tests.test_core_conversational import make_pack, selected_tasks
        from tests.test_pilot_native_transport import AuthoredNativeTransport, AuditedNativeAgent

        pack, completed = make_pack(), []
        tasks = selected_tasks()
        self.assertEqual(len(tasks), 20)
        self.assertEqual({domain: sum(t["domain"] == domain for t in tasks)
                          for domain in ("education", "healthcare")},
                         {"education": 10, "healthcare": 10})
        for task in tasks:
            with self.subTest(task=task["task_id"]):
                transport = AuthoredNativeTransport(pack.reference(task), user_reply_delivery="user_message")
                agent = AuditedNativeAgent(transport, controller_language="ar", user_reply_delivery="user_message")
                try:
                    record = attach_agent_usage(pack.run(task, agent), agent)
                    self.assertEqual(record["termination"], "final", record.get("error"))
                    self.assertTrue(agent.calls)
                    self.assertEqual(len(transport.requests), len(agent.calls))
                    self.assertTrue(all(call["status"] == "returned" for call in agent.calls))
                    self.assertEqual(record["agent"]["user_reply_delivery"], "user_message")
                    self.assertEqual(record["user_simulator"]["mode"], "conversational")
                    self.assertGreater(len(record["user_simulator"]["inference_calls"]), 0)
                    self.assertGreater(len(record["user_simulator"]["user_tool_events"]), 0)

                    delivered_questions = set()
                    for messages, _ in transport.requests:
                        for index, message in enumerate(messages):
                            if message.role != "tool" or message.function != "sarj_ask_user":
                                continue
                            # AuditedNativeAgent verifies the exact public
                            # header/history and schemas on every request.
                            # Also prove each acknowledgment is paired with
                            # its actual provider call and a real user message.
                            self.assertEqual(messages[index - 1].role, "assistant")
                            self.assertEqual(messages[index - 1].tool_calls[0].id, message.tool_call_id)
                            self.assertEqual(json.loads(message.text),
                                             {"status": "delivered", "user_response_follows": True})
                            self.assertEqual(messages[index + 1].role, "user")
                            self.assertTrue(messages[index + 1].text.strip())
                            delivered_questions.add(message.tool_call_id)
                    self.assertTrue(delivered_questions)
                    grade = pack.grade(task, record)
                    failures = {key: value for key, value in grade["checks"].items()
                                if value.get("passed") is False or value.get("status") == "fail"}
                    self.assertEqual(failures, {})
                    self.assertEqual(grade["status"], "pending_review")
                    self.assertIsNone(grade["task_success"])
                    completed.append(task["task_id"])
                finally:
                    agent.close()
        self.assertEqual(len(completed), 20)

    def test_missing_or_unmatched_user_reply_is_not_fabricated(self):
        for conversation in [[{"role": "assistant", "content": "هل توافق؟"}],
                             [{"role": "assistant", "content": "سؤال آخر"}, {"role": "user", "content": "نعم"}]]:
            agent, view = self.make_exchange()
            view["conversation"] = conversation
            with self.assertRaises(AgentProtocolError):
                agent._messages(view)

    def test_conversational_config_requires_native_user_delivery(self):
        config = json.loads((ROOT / "configs/pilot100/openai.json").read_text())
        config["agent"].update(model="mockllm/test", user_reply_delivery="user_message")
        config["user_simulator"] = {"mode": "conversational", "model": "mockllm/user", "max_attempts": 2}
        self.assertEqual(resolve_config(config, ROOT)["user_simulator"]["mode"], "conversational")
        config["agent"]["action_interface"] = "json"
        with self.assertRaisesRegex(ValueError, "native function"):
            resolve_config(config, ROOT)

    def test_provider_truncation_takes_precedence_over_generic_argument_error(self):
        output = ModelOutput(model="mockllm/test", choices=[ChatCompletionChoice(
            message=ChatMessageAssistant(content="", tool_calls=[ToolCall(
                id="truncated", function="sarj_final", arguments={}, parse_error="Unterminated string")]),
            stop_reason="tool_calls")])
        transport = WireTransport(output)
        transport.provider_receipt = {"response": {"status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"}}}
        agent = NativeToolAgent(transport, user_reply_delivery="user_message")
        with self.assertRaisesRegex(AgentBudgetExceeded, "Provider output-token limit"):
            agent(public_view())
        self.assertIsNone(agent.pending_call)
        self.assertEqual(agent.calls[0]["provider_incomplete_reason"], "max_output_tokens")
        self.assertEqual(agent.calls[0]["status"], "budget_exhausted")

    def test_noncompleted_provider_response_never_dispatches_an_action(self):
        for status in ("cancelled", "failed", "queued", "in_progress", "incomplete"):
            with self.subTest(status=status):
                transport = WireTransport()
                transport.provider_receipt = {"response": {"status": status}}
                agent = NativeToolAgent(transport, user_reply_delivery="user_message")
                with self.assertRaisesRegex(ModelTransportError, "no partial action executed"):
                    agent(public_view())
                self.assertIsNone(agent.pending_call)
                self.assertEqual(agent.calls[0]["provider_response_status"], status)
                self.assertEqual(agent.calls[0]["status"], "infrastructure_error")

    def test_shared_driver_excludes_slow_user_dispatch_only_in_new_mode(self):
        from runtime.lifecycle import run_session
        for mode, expected in (("user_message", "final"), ("tool_result", "budget_exhausted")):
            with self.subTest(mode=mode):
                clock = [100.0]
                class Session:
                    backend_id = "unit-fixture"
                    termination = None
                    view = public_view()
                    def advance(self):
                        return self.termination is None
                    def public_view(self):
                        return deepcopy(self.view)
                    def step(self, action):
                        if action["type"] == "ask_user":
                            clock[0] += 120.0
                            self.view["conversation"] += [
                                {"role": "assistant", "content": action["question"]},
                                {"role": "user", "content": "أحتاج تفاصيل أكثر."}]
                        else:
                            self.termination = "final"
                    def stop(self, termination, reason=None, *, origin):
                        self.termination = termination
                    def record(self):
                        return {"termination": self.termination, "trace": []}
                    def close(self):
                        pass
                class Transport(WireTransport):
                    def generate_tools(self, messages, tools, timeout):
                        if self.requests:
                            return ModelOutput(model=self.model_id, choices=[ChatCompletionChoice(
                                message=ChatMessageAssistant(content="", tool_calls=[ToolCall(
                                    id="provider-final", function="sarj_final", arguments={"content": "تم"})]),
                                stop_reason="tool_calls")])
                        return super().generate_tools(messages, tools, timeout)
                agent = NativeToolAgent(Transport(), user_reply_delivery=mode)
                with patch("runtime.adapters.time.monotonic", side_effect=lambda: clock[0]):
                    record = run_session(Session(), agent)
                self.assertEqual(record["termination"], expected)
                self.assertEqual(agent.excluded_user_seconds, 120.0 if mode == "user_message" else 0.0)


if __name__ == "__main__":
    unittest.main()
