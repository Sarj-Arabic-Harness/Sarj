"""Offline native-function transport gate over the selected pilot tasks.

Responses come from private authored controls, never an LLM. Actual SDK messages,
function declarations, native decoding and the shared lifecycle are exercised.
Only the public view enters SDK inputs; reference fixtures stay in this test.
"""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from inspect_ai.model import ModelOutput, ChatCompletionChoice, ChatMessageAssistant
from inspect_ai.tool import ToolCall

from runtime.adapters import attach_agent_usage
from runtime.experiments import registry_for
from runtime.native_tools import NativeToolAgent, alias, functions

ROOT = Path(__file__).resolve().parents[1]
PACKS = ["sarj-pilot-native-ar", "sarj-pilot-curation-ar", "sarj-pilot-government-ar"]
PLUGINS = ["integrations.pilot_native.pack:register", "integrations.pilot_curation.pack:register",
           "integrations.pilot_government.bridge:register"]


class AuthoredNativeTransport:
    """Test-only response source with actual native requests and function replies."""
    model_id = "software-control/authored-native-pilot"
    generation = {}

    def __init__(self, reference, *, user_reply_delivery="tool_result"):
        self.reference = reference
        self.user_reply_delivery = user_reply_delivery
        self.expected_public = None
        self.requests, self.reconstructed_views = [], []

    def generate_tools(self, messages, tools, timeout):
        self.requests.append((deepcopy(messages), deepcopy(tools)))
        # Reconstruct exactly what the native adapter delivered: current public
        # header and each actual observation/user reply carried by SDK history.
        header = json.loads(messages[1].text)
        conversation = [deepcopy(item) for message in messages
                        for item in (message.metadata or {}).get("sarj_public_messages", [])]
        for message in messages:
            delivered = (message.metadata or {}).get("sarj_public_messages")
            if not delivered:
                continue
            if message.role == "tool":
                if message.function == "sarj_ask_user" and self.user_reply_delivery == "user_message":
                    if len(delivered) != 1 or delivered[0].get("role") != "assistant":
                        raise AssertionError("User-delivery acknowledgment must retain only the original question")
                    expected_body = {"status": "delivered", "user_response_follows": True}
                elif message.function.startswith("sarj_"):
                    expected_body = {"conversation": delivered}
                else:
                    if delivered[-1].get("role") != "tool" or message.function != alias(delivered[-1]["name"]):
                        raise AssertionError("Native tool message is paired with the wrong public observation")
                    expected_body = delivered[-1]["content"]
                if json.loads(message.text) != expected_body:
                    raise AssertionError("Actual SDK tool body differs from its delivered observation/reply")
            elif len(delivered) != 1 or message.text != delivered[0]["content"]:
                raise AssertionError("Actual SDK dialogue text differs from the public message")
        expected_header = {key: deepcopy(value) for key, value in self.expected_public.items()
                           if key not in {"conversation", "tools"}}
        expected_header.get("protocol", {}).pop("action_schemas", None)
        if header != expected_header or conversation != self.expected_public.get("conversation", []):
            raise AssertionError("Native SDK history differs from the current public view")
        expected_tools, _, _ = functions(self.expected_public, "ar")
        offered = [tool.model_dump(mode="json", exclude_none=True) for tool in tools]
        if offered != [tool.model_dump(mode="json", exclude_none=True) for tool in expected_tools]:
            raise AssertionError("Native SDK tool contracts changed")
        # Tools and communication schemas are intentionally carried separately
        # from the header. Rejoin only those public contracts verified above.
        view = deepcopy(header)
        view["conversation"] = conversation
        view["tools"] = deepcopy(self.expected_public["tools"])
        if "action_schemas" in self.expected_public["protocol"]:
            view["protocol"]["action_schemas"] = deepcopy(self.expected_public["protocol"]["action_schemas"])
        if view != self.expected_public:
            raise AssertionError("Could not reconstruct the exact canonical public view")
        self.reconstructed_views.append(view)
        action = self.reference(view)
        if action["type"] == "tool_call":
            name, arguments = alias(action["name"]), {"arguments": deepcopy(action["arguments"])}
        else:
            name = "sarj_" + action["type"]
            arguments = {key: deepcopy(value) for key, value in action.items() if key != "type"}
        if name not in {tool.name for tool in tools}:
            raise AssertionError("Authored control requested an unoffered native function")
        call = ToolCall(id="authored-provider-" + str(len(self.requests)), function=name, arguments=arguments)
        return ModelOutput(model=self.model_id, choices=[ChatCompletionChoice(
            message=ChatMessageAssistant(content="", tool_calls=[call]), stop_reason="tool_calls")])

    def close(self):
        if hasattr(self.reference, "close"):
            self.reference.close()


class AuditedNativeAgent(NativeToolAgent):
    def __call__(self, public_view):
        self.transport.expected_public = deepcopy(public_view)
        return super().__call__(public_view)


def check_native_controls(test, packs, plugins, expected_count, expected_handoffs=()):
    registry = registry_for({"plugins": plugins, "packs": packs,
                             "user_simulator": {"mode": "scripted"}})
    completed, handoffs = [], []
    for pack_id in packs:
        pack = registry.get(pack_id)
        for task in pack.tasks():
            with test.subTest(task=task["task_id"]):
                transport = AuthoredNativeTransport(pack.reference(task))
                agent = AuditedNativeAgent(transport, controller_language="ar")
                try:
                    record = attach_agent_usage(pack.run(task, agent), agent)
                    record["execution_kind"] = "engineering_control"
                    test.assertEqual(record["termination"], "final", record.get("error"))
                    test.assertTrue(agent.calls)
                    test.assertEqual(len(transport.requests), len(agent.calls))
                    test.assertTrue(all(call["status"] == "returned" for call in agent.calls))
                    test.assertTrue(all(call["request_messages"] for call in agent.calls))
                    test.assertTrue(all(call["native_tool_calls"] for call in agent.calls))
                    grade = pack.grade(task, record)
                    failures = {key: value for key, value in grade["checks"].items()
                                if value.get("passed") is False or value.get("status") == "fail"}
                    test.assertEqual(failures, {})
                    test.assertEqual(grade["status"], "pending_review")
                    test.assertIsNone(grade["task_success"])
                    native = record.get("team_record", {})
                    if native.get("session_boundaries"):
                        # A nonempty mock model ID requires the same real
                        # SDK-evidence branch as evaluated agents. It is
                        # still explicitly labelled engineering control.
                        test.assertTrue(record["agent"]["model"])
                        metadata = native["shared_context_evidence"]
                        evidence_path = ROOT / "runs/government-artifacts" / native["artifact_episode"] / "shared_contexts.json"
                        import hashlib
                        test.assertEqual(hashlib.sha256(evidence_path.read_bytes()).hexdigest(), metadata["sha256"])
                        evidence = json.loads(evidence_path.read_text())
                        test.assertEqual(evidence["kind"], "inspect_model")
                        test.assertTrue(all(c["model_request"]["interface"] == "inspect-native-v1"
                                            for c in evidence["contexts"]))
                        test.assertTrue(grade["checks"]["session_isolation"]["passed"])
                        handoffs.append(task["task_id"])
                    completed.append(task["task_id"])
                finally:
                    agent.close()
    test.assertEqual(len(completed), expected_count)
    test.assertEqual(set(handoffs), set(expected_handoffs))


class PilotNativeTransportTests(unittest.TestCase):
    def test_all_sixty_native_function_controls_match_original_checks(self):
        check_native_controls(self, PACKS, PLUGINS, 60,
                              {"GOV-TA-QA-011-ar", "GOV-TA-LB-011-ar"})

if __name__ == "__main__":
    unittest.main()
