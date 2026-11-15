"""Offline controls for generated user text, private context and user-side tools."""
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import threading
import unittest
from unittest.mock import patch

from inspect_ai.model import ChatCompletionChoice, ChatMessageAssistant, ModelOutput, ModelUsage
from inspect_ai.tool import ToolCall, ToolInfo, ToolParams

from runtime.conversational_user import ConversationalUser, ConversationalUserError, MAX_TOOL_ROUNDS
from runtime.adapters import InspectTransport


def output(text="", calls=None, stop=None):
    return ModelOutput(model="control/conversational-user", choices=[ChatCompletionChoice(
        message=ChatMessageAssistant(content=text, tool_calls=calls),
        stop_reason=stop or ("tool_calls" if calls else "stop"))],
        usage=ModelUsage(input_tokens=10, output_tokens=3, total_tokens=13))


def tool_output(name="approve_current_proposal", arguments=None, call_id="u-1", **kwargs):
    return output(calls=[ToolCall(id=call_id, function=name, arguments=arguments or {},
                                 type="function")], **kwargs)


def approve_tool():
    return ToolInfo(name="approve_current_proposal", description="Approve the exact eligible current proposal.",
                    parameters=ToolParams.model_validate({"type": "object", "properties": {},
                                                         "additionalProperties": False}))


class FakeTransport:
    model_id = "control/conversational-user"

    def __init__(self, *outputs):
        self.outputs = list(outputs)
        self.requests, self.closed, self.provider_receipt = [], False, None

    def _generate(self, messages, tools, timeout):
        self.requests.append({"messages": deepcopy(messages), "tools": deepcopy(tools), "timeout": timeout})
        if not self.outputs:
            raise AssertionError("Unexpected extra inference request")
        item = self.outputs.pop(0)
        if isinstance(item, Exception):
            raise item
        if isinstance(item, tuple):
            item, self.provider_receipt = item
        return item

    def generate(self, messages, timeout):
        return self._generate(messages, [], timeout)

    def generate_tools(self, messages, tools, timeout):
        return self._generate(messages, tools, timeout)

    def close(self):
        self.closed = True


class ConversationalUserTests(unittest.TestCase):
    scenario = {"task_id": "fixture-1", "initial_request": "أحتاج إصلاح جهازي.",
                "known_facts": {"budget": 220}, "constraints": ["لا توافق على أكثر من 220 ريالاً."]}

    def user(self, transport, **kwargs):
        return ConversationalUser(deepcopy(self.scenario), transport, **kwargs)

    def test_returns_actual_generated_text_with_no_intent_json(self):
        fake = FakeTransport(output("لا أوافق على 240 ريالاً؛ حدي 220 ريالاً."))
        user = self.user(fake)
        self.assertEqual(user.respond("هل توافق على 240 ريالاً؟", []), "لا أوافق على 240 ريالاً؛ حدي 220 ريالاً.")
        self.assertEqual(user.metadata()["usage"]["total_tokens"], 13)
        self.assertEqual(user.metadata()["turns"][0]["status"], "returned")
        self.assertEqual(user.metadata()["user_tool_events"], [])

    def test_role_reversal_filters_tool_state_and_metadata(self):
        fake = FakeTransport(output("اشتريته إلكترونيًا."))
        user = self.user(fake)
        history = [
            {"role": "user", "content": "أريد إرجاع الطلب."},
            {"role": "assistant", "content": "أي طلب؟"},
            {"role": "user", "content": "الطلب السابق.", "private_state": "DO_NOT_SEND_METADATA"},
            {"role": "assistant", "tool_call": {"name": "private_lookup"}, "content": "DO_NOT_SEND_TOOL_TEXT"},
            {"role": "tool", "content": {"gold_answer": "DO_NOT_SEND_TOOL_GOLD"}},
        ]
        user.respond("هل اشتريته إلكترونيًا؟", history)
        messages = fake.requests[0]["messages"]
        self.assertEqual([m.role for m in messages], ["system", "assistant", "user", "assistant", "user"])
        wire = json.dumps([m.model_dump() for m in messages], ensure_ascii=False)
        self.assertNotIn("DO_NOT_SEND", wire)
        self.assertIn("220", wire)
        self.assertEqual(messages[-1].content, "هل اشتريته إلكترونيًا؟")

    def test_current_question_is_not_duplicated(self):
        fake = FakeTransport(output("نعم."))
        self.user(fake).respond("هل وصلت؟", [{"role": "assistant", "content": "هل وصلت؟"}])
        self.assertEqual(len(fake.requests[0]["messages"]), 2)

    def test_rejects_complete_task_or_evaluator_container(self):
        for key in ("task", "evaluation", "reference_actions", "initial_state", "gold_answer", "environment"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                ConversationalUser({key: {"secret": "gold"}}, FakeTransport())

    def test_scenario_input_and_metadata_are_independent_copies(self):
        scenario = deepcopy(self.scenario)
        user = ConversationalUser(scenario, FakeTransport(output("نعم.")))
        scenario["known_facts"]["budget"] = 999
        metadata = user.metadata()
        metadata["scenario"]["known_facts"]["budget"] = 888
        self.assertEqual(user.scenario["known_facts"]["budget"], 220)

    def test_fact_correction_has_versioned_context(self):
        fake = FakeTransport(output("220 ريالاً."), output("200 ريال."))
        user = self.user(fake)
        user.respond("ما حدك؟", [])
        updated = deepcopy(self.scenario)
        updated["known_facts"]["budget"] = 200
        updated["constraints"] = ["لا توافق على أكثر من 200 ريال."]
        user.update_scenario(updated)
        user.respond("ما حدك الآن؟", [])
        metadata = user.metadata()
        self.assertEqual(len(metadata["scenario_versions"]), 2)
        self.assertEqual(metadata["scenario_versions"][1]["before_turn"], 2)
        self.assertNotEqual(metadata["inference_calls"][0]["scenario_sha256"], metadata["inference_calls"][1]["scenario_sha256"])

    def test_empty_reply_is_repaired_with_bounded_attempts(self):
        fake = FakeTransport(output(""), output("لا أعرف رقم الطلب."))
        user = self.user(fake)
        self.assertEqual(user.respond("ما رقم الطلب؟", []), "لا أعرف رقم الطلب.")
        self.assertEqual([c["status"] for c in user.calls], ["invalid_output", "returned"])
        self.assertEqual(user.calls[0]["error_reason"], "empty_user_reply")
        self.assertIn("empty_user_reply", fake.requests[1]["messages"][-1].content)

    def test_old_classifier_json_is_not_delivered(self):
        legacy = json.dumps({"intent": "approval", "preview": {}, "preview_evidence": {}})
        user = self.user(FakeTransport(output(legacy), output("أحتاج توضيح السعر أولًا.")))
        self.assertEqual(user.respond("هل توافق؟", []), "أحتاج توضيح السعر أولًا.")
        self.assertEqual(user.calls[0]["error_reason"], "classification_json_instead_of_reply")

    def test_truncation_is_not_mistaken_for_a_complete_reply(self):
        user = self.user(FakeTransport(output("أوافق", stop="max_tokens"), output("أحتاج التفاصيل.")))
        self.assertEqual(user.respond("هل توافق؟", []), "أحتاج التفاصيل.")
        self.assertEqual(user.calls[0]["error_reason"], "incomplete_text_output")

    def test_provider_incomplete_reason_is_retained_and_headers_removed(self):
        receipt = {"request": {"headers": {"Authorization": "secret"}, "model": "fake"},
                   "response": {"status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"}}}
        user = self.user(FakeTransport((output("أوافق"), receipt), output("ما التفاصيل؟")))
        self.assertEqual(user.respond("هل توافق؟", []), "ما التفاصيل؟")
        first = user.calls[0]
        self.assertEqual(first["error_reason"], "provider_incomplete")
        self.assertEqual(first["provider_incomplete_reason"]["reason"], "max_output_tokens")
        self.assertNotIn("secret", json.dumps(user.metadata(), ensure_ascii=False))

    def test_exhaustion_preserves_reason_without_fabricated_user_reply(self):
        user = self.user(FakeTransport(output(""), output("")))
        with self.assertRaisesRegex(ConversationalUserError, "empty_user_reply"):
            user.respond("ما اختيارك؟", [])
        self.assertEqual(len(user.calls), 2)
        self.assertEqual(user.turns[0]["status"], "failed")
        self.assertNotIn("reply_sha256", user.turns[0])

    def test_provider_noncompleted_status_never_delivers_text_or_executes_tools(self):
        for status in ("failed", "cancelled", "queued", "in_progress", None):
            for response in (output("أوافق."), tool_output()):
                with self.subTest(status=status, tool=bool(response.message.tool_calls)):
                    receipt = {"response": {"status": status}}
                    user = self.user(FakeTransport((response, receipt)), max_attempts=1)
                    invoked = []
                    with self.assertRaisesRegex(ConversationalUserError, "provider_not_completed"):
                        user.respond("هل توافق؟", [], available_tools=[approve_tool()],
                                     tool_handler=lambda name, args: invoked.append(name))
                    self.assertEqual(invoked, [])
                    self.assertEqual(user.calls[0]["provider_status"], status)
                    self.assertEqual(user.turns[0]["status"], "failed")

    def test_transport_errors_are_bounded_and_do_not_copy_exception_secrets(self):
        fake = FakeTransport(RuntimeError("Authorization: PRIVATE_API_KEY"), RuntimeError("PRIVATE_API_KEY"))
        user = self.user(fake)
        with self.assertRaisesRegex(ConversationalUserError, "transport_error"):
            user.respond("ما اختيارك؟", [])
        self.assertEqual(len(fake.requests), 2)
        self.assertNotIn("PRIVATE_API_KEY", json.dumps(user.metadata(), ensure_ascii=False))

    def test_text_approval_creates_no_machine_permission(self):
        fake = FakeTransport(output("أوافق."))
        user, invoked = self.user(fake), []
        self.assertEqual(user.respond("هل توافق؟", [], available_tools=[approve_tool()],
                                     tool_handler=lambda name, args: invoked.append(name)), "أوافق.")
        self.assertEqual(invoked, [])
        self.assertEqual(user.metadata()["user_tool_events"], [])

    def test_actual_user_tool_call_creates_receipt_before_natural_reply(self):
        fake = FakeTransport(tool_output(), output("أوافق على هذه النسخة فقط."))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append((name, args))
            return {"ok": True, "approval_receipt": "receipt-1"}
        reply = user.respond("هل توافق على النسخة المعروضة؟", [], available_tools=[approve_tool()], tool_handler=handle)
        self.assertEqual(reply, "أوافق على هذه النسخة فقط.")
        self.assertEqual(invoked, [("approve_current_proposal", {})])
        self.assertEqual([m.role for m in fake.requests[1]["messages"][-2:]], ["assistant", "tool"])
        self.assertEqual(fake.requests[1]["messages"][-1].tool_call_id, "u-1")
        self.assertEqual(user.metadata()["user_tool_events"][0]["status"], "executed")

    def test_successful_tool_is_not_executed_twice_even_with_new_id(self):
        fake = FakeTransport(tool_output(call_id="u-1"), tool_output(call_id="u-2"), output("أوافق."))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append(name)
            return {"ok": True, "receipt": "single"}
        user.respond("هل توافق؟", [], available_tools=[approve_tool()], tool_handler=handle)
        self.assertEqual(invoked, ["approve_current_proposal"])
        self.assertEqual([e["status"] for e in user.user_tool_events], ["executed", "reused"])
        self.assertEqual(user.user_tool_events[1]["reused_event"], 0)

    def test_approval_after_decline_cannot_replay_mutation_or_stale_success(self):
        decline = approve_tool().model_copy(update={"name": "decline_current_proposal",
                                                   "description": "Withdraw the current approval."})
        fake = FakeTransport(tool_output(call_id="approve-1"),
                             tool_output(name="decline_current_proposal", call_id="decline-1"),
                             tool_output(call_id="approve-2"),
                             output("سحبت الموافقة؛ أحتاج سؤال موافقة جديدًا قبل أي تغيير."))
        user, invoked, state = self.user(fake), [], {"approved": False}

        def handle(name, args):
            invoked.append(name)
            state["approved"] = name == "approve_current_proposal"
            return {"ok": True, "decision": "approved" if state["approved"] else "declined"}

        reply = user.respond("هل توافق؟", [], available_tools=[approve_tool(), decline], tool_handler=handle)
        self.assertEqual(reply, "سحبت الموافقة؛ أحتاج سؤال موافقة جديدًا قبل أي تغيير.")
        self.assertEqual(invoked, ["approve_current_proposal", "decline_current_proposal"])
        self.assertFalse(state["approved"])
        events = user.metadata()["user_tool_events"]
        self.assertEqual([event["status"] for event in events],
                         ["executed", "executed", "stale_reuse_blocked"])
        self.assertEqual(events[0]["result"]["decision"], "approved")
        blocked = events[2]
        self.assertEqual(blocked["reused_event"], 0)
        self.assertEqual((blocked["previous_success_generation"], blocked["current_success_generation"]), (1, 2))
        self.assertEqual(blocked["result"], {"ok": False, "error": "previous_result_may_be_stale",
                                             "recovery": "request_new_turn"})
        delivered = fake.requests[-1]["messages"][-1]
        self.assertEqual(delivered.tool_call_id, "approve-2")
        self.assertEqual(json.loads(delivered.text), blocked["result"])

    def test_invalid_text_retry_after_tool_does_not_replay_tool(self):
        fake = FakeTransport(tool_output(), output(""), output("أوافق على المقترح المحدد."))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append(name)
            return {"ok": True}
        self.assertEqual(user.respond("هل توافق؟", [], available_tools=[approve_tool()], tool_handler=handle),
                         "أوافق على المقترح المحدد.")
        self.assertEqual(len(invoked), 1)
        self.assertEqual(len(user.calls), 3)

    def test_reused_provider_call_id_cannot_create_an_invalid_history(self):
        fake = FakeTransport(tool_output(call_id="same"), tool_output(call_id="same"))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append(name)
            return {"ok": True}
        with self.assertRaisesRegex(ConversationalUserError, "reused_user_tool_call_id"):
            user.respond("هل توافق؟", [], available_tools=[approve_tool()], tool_handler=handle)
        self.assertEqual(len(invoked), 1)
        self.assertEqual(len(user.user_tool_events), 1)

    def test_multiple_choices_are_repaired_without_delivering_either(self):
        bad = output("المقترح الأول")
        bad.choices.append(ChatCompletionChoice(message=ChatMessageAssistant(content="المقترح الثاني"), stop_reason="stop"))
        user = self.user(FakeTransport(bad, output("أحتاج توضيحًا.")))
        self.assertEqual(user.respond("هل توافق؟", []), "أحتاج توضيحًا.")
        self.assertEqual(user.calls[0]["error_reason"], "expected_one_choice")

    def test_mixed_text_and_tool_never_executes_the_partial_decision(self):
        bad = tool_output(text="أوافق.")
        user, invoked = self.user(FakeTransport(bad, output("يرجى توضيح الشروط."))), []
        user.respond("هل توافق؟", [], available_tools=[approve_tool()],
                     tool_handler=lambda name, args: invoked.append(name))
        self.assertEqual(invoked, [])
        self.assertEqual(user.calls[0]["error_reason"], "one_tool_without_text_required")

    def test_unknown_tool_and_invalid_arguments_never_reach_handler(self):
        cases = [tool_output(name="write_bank_account"), tool_output(arguments={"extra": True})]
        for bad in cases:
            fake = FakeTransport(bad, output("أحتاج توضيحًا."))
            invoked = []
            self.user(fake).respond("هل توافق؟", [], available_tools=[approve_tool()],
                                   tool_handler=lambda name, args: invoked.append(name))
            self.assertEqual(invoked, [])

    def test_handler_exception_never_retries_potential_commit(self):
        fake = FakeTransport(tool_output(), output("must not be requested"))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append(name)
            raise RuntimeError("failure after potential commit")
        with self.assertRaisesRegex(ConversationalUserError, "user_tool_handler_failed"):
            user.respond("هل توافق؟", [], available_tools=[approve_tool()], tool_handler=handle)
        self.assertEqual(len(invoked), 1)
        self.assertEqual(len(fake.requests), 1)
        self.assertEqual(user.user_tool_events[0]["commit_state"], "unknown")

    def test_declined_user_tool_is_observed_and_can_be_corrected(self):
        tools = [ToolInfo(name="share_fact", description="Share an available fact.", parameters=ToolParams.model_validate(
            {"type": "object", "properties": {"topic": {"type": "string"}}, "required": ["topic"], "additionalProperties": False}))]
        fake = FakeTransport(tool_output("share_fact", {"topic": "missing"}, "u-1"),
                             tool_output("share_fact", {"topic": "known"}, "u-2"), output("المعلومة المتاحة هي هذه."))
        user = self.user(fake)
        def handle(name, args):
            return {"ok": args["topic"] == "known", "result": "known fact" if args["topic"] == "known" else None}
        user.respond("ماذا تعرف؟", [], available_tools=tools, tool_handler=handle)
        self.assertEqual(len(user.user_tool_events), 2)
        self.assertFalse(user.user_tool_events[0]["result"]["ok"])
        self.assertTrue(user.user_tool_events[1]["result"]["ok"])

    def test_tool_round_limit_is_bounded_without_extra_effect(self):
        tools = [ToolInfo(name="share_fact", description="Share fact", parameters=ToolParams.model_validate(
            {"type": "object", "properties": {"topic": {"type": "string"}}, "required": ["topic"]}))]
        fake = FakeTransport(*(tool_output("share_fact", {"topic": str(i)}, "u-"+str(i))
                               for i in range(MAX_TOOL_ROUNDS+1)))
        user, invoked = self.user(fake), []
        def handle(name, args):
            invoked.append(args["topic"])
            return {"ok": True}
        with self.assertRaisesRegex(ConversationalUserError, "user_tool_round_limit"):
            user.respond("أخبرني.", [], available_tools=tools, tool_handler=handle)
        self.assertEqual(len(invoked), MAX_TOOL_ROUNDS)

    def test_close_is_idempotent_and_stops_later_requests(self):
        fake = FakeTransport()
        user = self.user(fake)
        user.close()
        user.close()
        self.assertTrue(fake.closed)
        with self.assertRaises(ValueError):
            user.respond("هل تسمعني؟", [])


class LocalConversationalUserProviderTests(unittest.TestCase):
    """Exercise the real Inspect/OpenAI SDK wire protocol against localhost only."""

    def setUp(self):
        self.requests, self.responses = [], []
        parent = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                parent.requests.append((self.path, payload))
                if parent.responses:
                    response = parent.responses.pop(0)
                    self.send_response(200)
                else:
                    response = {"error": {"message": "Unexpected extra fixture request", "type": "server_error"}}
                    self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self.cleanup_server)

    def cleanup_server(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def user(self, provider="openai", **kwargs):
        # Explicit model URL and fake keys prevent using any configured remote
        # endpoint or account. The fixture only records JSON, never HTTP headers.
        self.enterContext(patch.dict(os.environ, {"OPENAI_API_KEY": "local-test-key",
                                                 "VLLM_API_KEY": "local-test-key"}))
        transport = InspectTransport(provider + "/local-fixture",
                                     base_url=f"http://127.0.0.1:{self.server.server_port}/v1",
                                     generation={"timeout": 3, "max_tokens": 128},
                                     model_args={"responses_api": True, "streaming": False}
                                     if provider == "openai" else None)
        user = ConversationalUser(deepcopy(ConversationalUserTests.scenario), transport,
                                  request_timeout=3, **kwargs)
        self.addCleanup(user.close)
        return user

    @staticmethod
    def response(text="", call_id=None, *, incomplete=False):
        items = ([{"type": "function_call", "id": "fc_" + call_id, "call_id": call_id,
                   "name": "approve_current_proposal", "arguments": "{}", "status": "completed"}]
                 if call_id else
                 [{"type": "message", "id": "msg_local", "role": "assistant", "status": "completed",
                   "content": [{"type": "output_text", "text": text, "annotations": []}]}])
        return {"id": "resp_local", "object": "response", "created_at": 1, "model": "local-fixture",
                "status": "incomplete" if incomplete else "completed", "output": items,
                "incomplete_details": {"reason": "max_output_tokens"} if incomplete else None,
                "usage": {"input_tokens": 20, "output_tokens": 8, "total_tokens": 28}}

    @staticmethod
    def chat_response(text="", call_id=None):
        message = {"role": "assistant", "content": text}
        if call_id:
            message["tool_calls"] = [{"id": call_id, "type": "function", "function": {
                "name": "approve_current_proposal", "arguments": "{}"}}]
        return {"id": "chat_local", "object": "chat.completion", "created": 1, "model": "local-fixture",
                "choices": [{"index": 0, "message": message,
                             "finish_reason": "tool_calls" if call_id else "stop"}],
                "usage": {"prompt_tokens": 20, "completion_tokens": 8, "total_tokens": 28}}

    def test_responses_wire_reverses_visible_roles_and_maps_token_budget(self):
        self.responses = [self.response("حدي 220 ريالاً.")]
        user = self.user()
        history = [{"role": "user", "content": "أحتاج إصلاح جهازي."},
                   {"role": "assistant", "content": "هل لديك حد للتكلفة؟"},
                   {"role": "tool", "content": "PRIVATE_EVALUATOR_CANARY"}]
        self.assertEqual(user.respond("هل لديك حد للتكلفة؟", history), "حدي 220 ريالاً.")
        path, request = self.requests[0]
        self.assertEqual(path, "/v1/responses")
        self.assertEqual(request["max_output_tokens"], 128)
        self.assertNotIn("max_tokens", request)
        # Inspect maps its system role to Responses' developer role.
        self.assertEqual([m["role"] for m in request["input"]], ["developer", "assistant", "user"])
        self.assertNotIn("PRIVATE_EVALUATOR_CANARY", json.dumps(self.requests))
        evidence = user.metadata()["inference_calls"][0]
        self.assertEqual(evidence["provider_receipt"]["request"]["input"], request["input"])
        self.assertEqual(evidence["provider_receipt"]["response"]["status"], "completed")
        self.assertEqual(user.metadata()["usage"]["total_tokens"], 28)
        self.assertNotIn("local-test-key", json.dumps(user.metadata()))
        # An unset Inspect reasoning_summary used to issue an uncounted
        # "hello, world" capability probe. The transport must suppress it.
        self.assertEqual(len(self.requests), 1)
        self.assertEqual(len(self.requests), len(user.metadata()["inference_calls"]))

    def test_responses_native_tool_receipt_survives_text_retry_without_replaying_mutation(self):
        self.responses = [self.response(call_id="user-approval-1"), self.response(""),
                          self.response("أوافق على هذه النسخة فقط.")]
        user, invoked = self.user(), []

        def handle(name, arguments):
            invoked.append((name, arguments))
            return {"ok": True, "approval_id": "trusted-approval-1"}

        reply = user.respond("هل توافق على هذه النسخة؟", [], available_tools=[approve_tool()], tool_handler=handle)
        self.assertEqual(reply, "أوافق على هذه النسخة فقط.")
        self.assertEqual(invoked, [("approve_current_proposal", {})])
        self.assertEqual(len(self.requests), 3)
        for _, request in self.requests:
            self.assertFalse(request["parallel_tool_calls"])
            self.assertEqual(request["tools"][0]["name"], "approve_current_proposal")
        for _, request in self.requests[1:]:
            calls = [m for m in request["input"] if m.get("type") == "function_call"]
            results = [m for m in request["input"] if m.get("type") == "function_call_output"]
            self.assertEqual(len(calls), 1)
            self.assertEqual(len(results), 1)
            self.assertEqual(calls[0]["call_id"], "user-approval-1")
            self.assertEqual(results[0]["call_id"], "user-approval-1")
            self.assertEqual(json.loads(results[0]["output"])["approval_id"], "trusted-approval-1")
        self.assertEqual([c["status"] for c in user.calls], ["user_tool_returned", "invalid_output", "returned"])
        self.assertEqual(user.calls[1]["error_reason"], "empty_user_reply")
        self.assertEqual(user.metadata()["usage"]["total_tokens"], 84)

    def test_responses_incomplete_output_preserves_raw_reason_and_is_retried(self):
        self.responses = [self.response("أوافق", incomplete=True), self.response("أحتاج التفاصيل أولاً.")]
        user = self.user()
        self.assertEqual(user.respond("هل توافق؟", []), "أحتاج التفاصيل أولاً.")
        self.assertEqual(len(self.requests), 2)
        first = user.calls[0]
        self.assertEqual(first["error_reason"], "provider_incomplete")
        self.assertEqual(first["provider_incomplete_reason"], {"reason": "max_output_tokens"})
        self.assertEqual(first["provider_receipt"]["response"]["status"], "incomplete")

    def test_responses_incomplete_native_tool_cannot_grant_approval(self):
        # Inspect normalizes a response containing a function call to tool_calls
        # even if the raw Responses status says incomplete. Check the receipt
        # before dispatch so a partial provider response cannot create consent.
        self.responses = [self.response(call_id="partial-approval", incomplete=True),
                          self.response("أحتاج التفاصيل أولاً.")]
        user, invoked = self.user(), []
        reply = user.respond("هل توافق؟", [], available_tools=[approve_tool()],
                             tool_handler=lambda name, args: invoked.append(name))
        self.assertEqual(reply, "أحتاج التفاصيل أولاً.")
        self.assertEqual(invoked, [])
        self.assertEqual(user.calls[0]["stop_reason"], "tool_calls")
        self.assertEqual(user.calls[0]["error_reason"], "provider_incomplete")
        self.assertEqual(user.user_tool_events, [])

    def test_responses_cancelled_native_tool_is_not_executed(self):
        cancelled = self.response(call_id="cancelled-approval")
        cancelled["status"] = "cancelled"
        self.responses = [cancelled, self.response("أحتاج التفاصيل أولاً.")]
        user, invoked = self.user(), []
        user.respond("هل توافق؟", [], available_tools=[approve_tool()],
                     tool_handler=lambda name, args: invoked.append(name))
        self.assertEqual(invoked, [])
        self.assertEqual(user.calls[0]["provider_status"], "cancelled")
        self.assertEqual(user.calls[0]["error_reason"], "provider_not_completed")
        self.assertEqual(user.user_tool_events, [])

    def test_chat_completions_native_tool_receipt_preserves_provider_call_id(self):
        self.responses = [self.chat_response(call_id="chat-approval-1"), self.chat_response("أوافق على هذا فقط.")]
        user, invoked = self.user("vllm"), []

        def handle(name, arguments):
            invoked.append(name)
            return {"ok": True, "approval_id": "chat-trusted-approval"}

        self.assertEqual(user.respond("هل توافق؟", [], available_tools=[approve_tool()], tool_handler=handle),
                         "أوافق على هذا فقط.")
        self.assertEqual(invoked, ["approve_current_proposal"])
        self.assertTrue(all(path == "/v1/chat/completions" for path, _ in self.requests))
        second = self.requests[1][1]
        self.assertEqual(second["messages"][-2]["tool_calls"][0]["id"], "chat-approval-1")
        self.assertEqual(second["messages"][-1]["tool_call_id"], "chat-approval-1")
        self.assertEqual(second["messages"][-1]["role"], "tool")
        self.assertEqual(user.calls[0]["provider_receipt"]["request"]["tools"], self.requests[0][1]["tools"])


if __name__ == "__main__":
    unittest.main()
