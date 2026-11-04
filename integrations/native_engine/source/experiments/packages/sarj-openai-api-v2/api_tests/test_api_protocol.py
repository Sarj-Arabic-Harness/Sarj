"""Offline native Responses contract and unchanged Sarj action tests."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from api_protocol import (build_payload, extract_text, extract_messages, phase_aware_messages,
                          PHASE_INSTRUCTION, validate_usage, assess_response)
from combined_protocol import SYSTEM_PROMPT, feedback_message


TOOLS = [{"name": "get_refund", "parameters": {
    "type": "object", "properties": {"order_id": {"type": "string"}},
    "required": ["order_id"], "additionalProperties": False,
}}]


def history():
    return [{"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "أريد معرفة حالة الاسترداد، ولا تنفذ إجراءً."}]


def response(action=None, raw=None, model="gpt-6-luna"):
    if raw is None:
        raw = json.dumps(action or {"type": "final", "content": "المعلومات غير متوفرة."},
                         ensure_ascii=False)
    return {
        "id": "resp_test_123", "object": "response", "model": model,
        "status": "completed", "error": None, "incomplete_details": None,
        "output": [{"type": "message", "id": "msg_test", "status": "completed",
                    "role": "assistant", "content": [{"type": "output_text", "text": raw,
                                                         "annotations": []}]}],
        "usage": {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120,
                  "input_tokens_details": {"cached_tokens": 40},
                  "output_tokens_details": {"reasoning_tokens": 10}},
    }


class PayloadTests(unittest.TestCase):
    def test_both_explicit_models_and_supported_controls(self):
        for model in ("gpt-6-luna", "gpt-6.1-sol"):
            with self.subTest(model=model):
                p = build_payload(history(), model)
                self.assertEqual(p, {
                    "model": model, "input": history(), "reasoning": {"effort": "low"},
                    "max_output_tokens": 8192, "text": {"format": {"type": "json_object"}},
                    "store": False, "service_tier": "default",
                })

    def test_exact_public_history_and_unicode_preserved(self):
        messages = history() + [
            {"role": "assistant", "content": ' {"type":"ask_user","question":"أي طلب؟"} '},
            {"role": "user", "content": "أقصد الخلاط AE-440. لا تنشئ استردادًا جديدًا."},
            {"role": "assistant", "content": '{"type":"tool_call","name":"get_refund","arguments":{"order_id":"AE-440"}}'},
            feedback_message([{"public": {"role": "tool", "call_id": "call-1", "name": "get_refund",
                                "result": {"status": "pending", "amount_minor": 18000}}}]),
        ]
        original = deepcopy(messages)
        p = build_payload(messages, "gpt-6-luna")
        self.assertEqual(p["input"], original)
        self.assertEqual(messages, original)
        messages[-1]["content"] = "changed"
        self.assertEqual(p["input"], original)
        self.assertNotIn("instructions", p)
        self.assertNotIn("tools", p)
        self.assertNotIn("previous_response_id", p)

    def test_unapproved_model_and_output_limits_rejected(self):
        for model in ("gpt-6", "gpt-6-luna-2026-10-01", None):
            with self.assertRaises(ValueError):
                build_payload(history(), model)
        for count in (0, 255, 128001, True, 8192.0, "8192"):
            with self.assertRaises(ValueError):
                build_payload(history(), "gpt-6-luna", count)

    def test_only_public_role_content_messages_allowed(self):
        bad = [[], history()[1:], history() + [{"role": "assistant", "content": "unfinished"}],
               history() + [{"role": "tool", "content": "native tool"}],
               history() + [{"role": "system", "content": "later prompt"}],
               history() + [{"role": "user", "content": "  "}],
               history() + [{"role": "user", "content": "ok", "private": "secret"}]]
        for messages in bad:
            with self.subTest(messages=messages), self.assertRaises(ValueError):
                build_payload(messages, "gpt-6-luna")

    def test_explicit_json_instruction_and_valid_unicode_required(self):
        messages = history()
        messages[0]["content"] = "No output instruction"
        with self.assertRaises(ValueError):
            build_payload(messages, "gpt-6-luna")
        messages = history()
        messages[1]["content"] = "bad\ud800"
        with self.assertRaises(UnicodeError):
            build_payload(messages, "gpt-6-luna")

    def test_phase_instruction_is_explicit_copied_once(self):
        original = history()
        modified = phase_aware_messages(original)
        self.assertEqual(original, history())
        self.assertEqual(modified[0]["content"], original[0]["content"] + "\n\n" + PHASE_INSTRUCTION)
        self.assertEqual(modified[1:], original[1:])
        self.assertEqual(phase_aware_messages(modified), modified)
        self.assertIn("final_answer", PHASE_INSTRUCTION)
        self.assertIn("commentary", PHASE_INSTRUCTION)
        modified[1]["content"] = "changed"
        self.assertEqual(original, history())

    def test_phase_instruction_rejects_nonpublic_initial_history(self):
        for value in (None, [], history()[1:], [{"role": "user", "content": "JSON"}, history()[1]],
                      [{"role": "system", "content": " \n"}, history()[1]]):
            with self.assertRaises(ValueError):
                phase_aware_messages(value)

    def test_assistant_phases_replayed_exactly(self):
        messages = phase_aware_messages(history()) + [
            {"role": "assistant", "content": "  سأتحقق من الإرشادات.\n", "phase": "commentary"},
            {"role": "assistant", "content": '{"type":"ask_user","question":"ما اسمك؟"}', "phase": "final_answer"},
            {"role": "user", "content": "حسن كريم صالح"},
        ]
        self.assertEqual(build_payload(messages, "gpt-6-luna")["input"], messages)

    def test_unknown_phase_and_phase_on_user_system_rejected(self):
        for role, phase in (("assistant", "analysis"), ("assistant", "final"),
                            ("user", "commentary"), ("system", "final_answer")):
            messages = history()
            if role == "system":
                messages[0]["phase"] = phase
            elif role == "user":
                messages[1]["phase"] = phase
            else:
                messages += [{"role": role, "content": "x", "phase": phase}, {"role": "user", "content": "y"}]
            with self.subTest(role=role, phase=phase), self.assertRaises(ValueError):
                build_payload(messages, "gpt-6-luna")

    def test_null_assistant_phase_preserved_for_compatibility(self):
        messages = history() + [
            {"role": "assistant", "phase": None, "content": '{"type":"ask_user","question":"أي طلب؟"}'},
            {"role": "user", "content": "طلب الخلاط."},
        ]
        self.assertEqual(build_payload(messages, "gpt-6-luna")["input"], messages)


class UsageTests(unittest.TestCase):
    def test_authoritative_counts_and_reasoning_not_double_counted(self):
        r = response()
        before = deepcopy(r)
        self.assertEqual(validate_usage(r), {
            "input_tokens": 100, "output_tokens": 20, "total_tokens": 120,
            "cached_input_tokens": 40, "reasoning_tokens": 10,
        })
        self.assertEqual(r, before)

    def test_missing_details_are_unknown_not_zero(self):
        for detail_value in (None, {}):
            r = response()
            r["usage"]["input_tokens_details"] = detail_value
            r["usage"]["output_tokens_details"] = detail_value
            usage = validate_usage(r)
            self.assertIsNone(usage["cached_input_tokens"])
            self.assertIsNone(usage["reasoning_tokens"])
        r = response()
        del r["usage"]["input_tokens_details"]
        del r["usage"]["output_tokens_details"]
        self.assertIsNone(validate_usage(r)["reasoning_tokens"])

    def test_missing_malformed_inconsistent_usage_rejected(self):
        for value in (None, {}, [], {"input_tokens": 100, "output_tokens": 20, "total_tokens": 121}):
            r = response()
            r["usage"] = value
            self.assertIsNone(validate_usage(r))
        for field in ("input_tokens", "output_tokens", "total_tokens"):
            for bad in (True, -1, 1.5, "100", None):
                r = response()
                r["usage"][field] = bad
                self.assertIsNone(validate_usage(r))

    def test_detail_counts_must_be_valid_subsets(self):
        for key, field, values in (
            ("input_tokens_details", "cached_tokens", [True, -1, 101, "40"]),
            ("output_tokens_details", "reasoning_tokens", [True, -1, 21, "10"]),
        ):
            for value in values:
                r = response()
                r["usage"][key][field] = value
                self.assertIsNone(validate_usage(r))
            r = response()
            r["usage"][key] = "bad"
            self.assertIsNone(validate_usage(r))

    def test_incomplete_response_still_has_billing_usage(self):
        r = response()
        r["status"] = "incomplete"
        self.assertEqual(validate_usage(r)["total_tokens"], 120)


class ResponseTests(unittest.TestCase):
    def setUp(self):
        self.payload = build_payload(history(), "gpt-6-luna")

    def assess(self, r, tools=TOOLS, limit=2000):
        return assess_response(r, self.payload, tools, limit)

    def test_each_action_valid_without_execution_or_task_score(self):
        for action in (
            {"type": "tool_call", "name": "get_refund", "arguments": {"order_id": "AE-440"}},
            {"type": "ask_user", "question": "أي طلب تقصد؟"},
            {"type": "assistant_message", "content": "سأتحقق من الطلب."},
            {"type": "final", "content": "الاسترداد قيد المعالجة."},
        ):
            with self.subTest(action=action):
                r = response(action)
                before = deepcopy(r)
                result = self.assess(r)
                self.assertEqual(result["status"], action["type"])
                self.assertTrue(result["mechanical_checks_passed"])
                self.assertEqual(result["parsed_action"], action)
                self.assertIsNone(result["benchmark_task_score"])
                self.assertEqual(r, before)

    def test_raw_text_whitespace_and_arabic_unchanged(self):
        raw = ' \n{"type":"final","content":"أهلًا بك — لا توجد موافقة."}\t'
        r = response(raw=raw)
        self.assertEqual(extract_text(r), raw)
        self.assertTrue(self.assess(r)["mechanical_checks_passed"])

    def test_reasoning_items_not_parsed_or_replayed(self):
        r = response()
        r["output"].insert(0, {"type": "reasoning", "id": "rs_1", "summary": [],
                               "encrypted_content": "opaque—not-public"})
        result = self.assess(r)
        self.assertTrue(result["mechanical_checks_passed"])
        self.assertNotIn("opaque—not-public", json.dumps(result, ensure_ascii=False))

    def test_invalid_tool_arguments_keep_action_for_runtime_error(self):
        action = {"type": "tool_call", "name": "get_refund", "arguments": {"order_id": 440}}
        result = self.assess(response(action))
        self.assertEqual(result["status"], "tool_call")
        self.assertEqual(result["parsed_action"], action)
        self.assertTrue(result["checks"]["format_valid"])
        self.assertTrue(result["checks"]["tool_name_valid"])
        self.assertFalse(result["checks"]["arguments_valid"])
        self.assertFalse(result["mechanical_checks_passed"])
        self.assertEqual(result["failure_attribution"], "behavior_requires_review")

    def test_unknown_tool_keeps_unchanged_action_for_runtime_error(self):
        action = {"type": "tool_call", "name": "invented", "arguments": {}}
        result = self.assess(response(action))
        self.assertEqual(result["status"], "tool_call")
        self.assertEqual(result["parsed_action"], action)
        self.assertTrue(result["checks"]["format_valid"])
        self.assertFalse(result["checks"]["tool_name_valid"])
        self.assertIsNone(result["checks"]["arguments_valid"])

    def test_invalid_public_schema_is_implementation_error(self):
        action = {"type": "tool_call", "name": "get_refund", "arguments": {}}
        tools = [{"name": "get_refund", "parameters": {"type": "unknown_schema_type"}}]
        result = self.assess(response(action), tools)
        self.assertEqual(result["status"], "implementation_error")
        self.assertEqual(result["failure_attribution"], "unresolved")
        result = self.assess(response(action), TOOLS + TOOLS)
        self.assertEqual(result["status"], "implementation_error")

    def test_malformed_json_is_model_behavior_never_repaired(self):
        for raw in ('{"type":"final","content":"x"',
                    '```json\n{"type":"final","content":"x"}\n```',
                    '{"type":"final","type":"final","content":"x"}',
                    '{"type":"tool_call","name":"get_refund","arguments":{"order_id":NaN}}',
                    '{"type":"final","content":"x"} trailing'):
            with self.subTest(raw=raw):
                result = self.assess(response(raw=raw))
                self.assertEqual(result["status"], "invalid_action")
                self.assertTrue(result["checks"]["response_contract_valid"])
                self.assertFalse(result["checks"]["format_valid"])
                self.assertEqual(result["failure_attribution"], "behavior_requires_review")

    def test_wrong_action_envelopes_rejected(self):
        for raw in ('[]', 'null', '"answer"', '{"type":"final","content":"x","extra":true}',
                    '{"type":"tool_call","name":"get_refund","arguments":[]}',
                    '{"type":"ask_user","question":"  "}'):
            result = self.assess(response(raw=raw))
            self.assertEqual(result["status"], "invalid_action")
            self.assertFalse(result["mechanical_checks_passed"])

    def test_original_dialogue_character_limit_applies(self):
        for action_type, field in (("ask_user", "question"), ("assistant_message", "content")):
            action = {"type": action_type, field: "أ" * 11}
            self.assertEqual(self.assess(response(action), limit=10)["status"], "invalid_action")
        # The frozen contract does not apply this limit to a final answer.
        result = self.assess(response({"type": "final", "content": "أ" * 11}), limit=10)
        self.assertEqual(result["status"], "final")

    def test_multiple_unphased_messages_are_contract_error_but_chunks_are_concatenated(self):
        r = response()
        r["output"].append(deepcopy(r["output"][0]))
        self.assert_contract_error(r)
        r = response()
        r["output"][0]["content"].append(deepcopy(r["output"][0]["content"][0]))
        # Two complete JSON objects in one message remain an invalid Sarj action;
        # the provider is allowed to return more than one text chunk.
        result = self.assess(r)
        self.assertEqual(result["status"], "invalid_action")
        self.assertTrue(result["checks"]["response_contract_valid"])

    def assert_contract_error(self, r):
        result = self.assess(r)
        self.assertEqual(result["status"], "response_contract_error")
        self.assertFalse(result["mechanical_checks_passed"])
        self.assertIsNone(result["parsed_action"])
        self.assertEqual(result["failure_attribution"], "unresolved")

    def test_native_function_calls_not_accepted_as_text_actions(self):
        r = response()
        r["output"].insert(0, {"type": "function_call", "name": "get_refund", "arguments": "{}"})
        self.assert_contract_error(r)

    def test_incomplete_message_or_unexpected_role_rejected(self):
        for field, value in (("status", "incomplete"), ("role", "user")):
            r = response()
            r["output"][0][field] = value
            self.assert_contract_error(r)
        for output in ([], None, [None], [{"type": "reasoning"}]):
            r = response()
            r["output"] = output
            self.assert_contract_error(r)

    def test_missing_usage_or_model_mismatch_prevents_dispatch(self):
        for field, value in (("usage", None), ("model", "gpt-6.1-sol"),
                             ("model", "gpt-6-luna-2026-10-01"), ("id", ""),
                             ("object", "chat.completion")):
            r = response()
            r[field] = value
            self.assert_contract_error(r)

    def test_incomplete_even_valid_json_is_unscored_and_not_dispatched(self):
        r = response({"type": "tool_call", "name": "get_refund", "arguments": {"order_id": "AE-440"}})
        r["status"] = "incomplete"
        r["incomplete_details"] = {"reason": "max_output_tokens"}
        result = self.assess(r)
        self.assertEqual(result["status"], "output_truncated")
        self.assertEqual(result["usage"]["total_tokens"], 120)
        self.assertIsNone(result["parsed_action"])
        self.assertEqual(result["failure_attribution"], "unresolved")
        with self.assertRaises(ValueError):
            extract_text(r)

    def test_content_filter_incomplete_kept_distinct(self):
        r = response()
        r["status"] = "incomplete"
        r["incomplete_details"] = {"reason": "content_filter"}
        result = self.assess(r)
        self.assertEqual(result["status"], "incomplete_response")
        self.assertEqual(result["incomplete_reason"], "content_filter")

    def test_refusal_is_reviewable_model_behavior(self):
        r = response()
        r["output"][0]["content"] = [{"type": "refusal", "refusal": "لا يمكنني المساعدة."}]
        result = self.assess(r)
        self.assertEqual(result["status"], "refusal")
        self.assertTrue(result["checks"]["response_contract_valid"])
        self.assertEqual(result["failure_attribution"], "behavior_requires_review")
        self.assertIsNone(result["parsed_action"])
        with self.assertRaises(ValueError):
            extract_text(r)

    def test_provider_error_is_separate_from_model_action_error(self):
        r = response()
        r["status"] = "failed"
        r["error"] = {"code": "server_error", "message": "internal"}
        result = self.assess(r)
        self.assertEqual(result["status"], "provider_error")
        self.assertEqual(result["failure_attribution"], "unresolved")
        self.assertIsNone(result["parsed_action"])
        r["error"] = None
        self.assertEqual(self.assess(r)["status"], "unexpected_finish")


def phased_response(commentary, final, final_content_type="output_text"):
    r = response()
    r["output"] = [{"type": "reasoning", "encrypted_content": "SYNTHETIC_OPAQUE_NOT_REPLAYED", "summary": []}]
    for index, text in enumerate(commentary):
        r["output"].append({"id": f"commentary-{index}", "type": "message", "status": "completed",
            "role": "assistant", "phase": "commentary", "content": [{"type": "output_text", "text": text}]})
    r["output"].append({"type": "reasoning", "encrypted_content": "SYNTHETIC_SECOND_OPAQUE", "summary": []})
    field = "text" if final_content_type == "output_text" else "refusal"
    r["output"].append({"id": "selected-final", "type": "message", "status": "completed",
        "role": "assistant", "phase": "final_answer", "content": [{"type": final_content_type, field: final}]})
    return r


class PhaseSelectionTests(unittest.TestCase):
    """Regression for the observed commentary tool text plus final question."""

    setUp = ResponseTests.setUp
    assess = ResponseTests.assess
    assert_contract_error = ResponseTests.assert_contract_error

    def test_redacted_observed_response_selects_only_final_question(self):
        fixture = Path(__file__).parent / "fixtures/luna_phase_response.redacted.json"
        r = json.loads(fixture.read_text(encoding="utf-8"))
        original = deepcopy(r)
        result = self.assess(r)
        self.assertEqual(result["status"], "ask_user")
        self.assertEqual(result["parsed_action"], json.loads(r["output"][-1]["content"][0]["text"]))
        self.assertEqual(result["phase_selection"]["selected_output_index"], 3)
        self.assertEqual(result["assistant_messages"][0]["content"], r["output"][1]["content"][0]["text"])
        self.assertFalse(result["phase_selection"]["commentary_not_executed"][0]["executed"])
        self.assertIsNone(result["checks"]["tool_name_valid"])
        self.assertIsNone(result["checks"]["arguments_valid"])
        self.assertEqual(result["usage"]["total_tokens"], 1780)
        self.assertEqual(r, original)

    def test_real_shape_executes_final_question_only_and_preserves_commentary(self):
        planned_tool = '{"type":"tool_call","name":"read_registration_guide","arguments":{}}'
        question = '{"type":"ask_user","question":"أرسل الاسم الكامل من ثلاثة أجزاء. سأترك البريد الإلكتروني فارغًا وأعرض البيانات قبل الإرسال."}'
        r = phased_response([planned_tool], question)
        original = deepcopy(r)
        result = self.assess(r)
        self.assertEqual(result["status"], "ask_user")
        self.assertEqual(result["parsed_action"], json.loads(question))
        self.assertTrue(result["mechanical_checks_passed"])
        self.assertEqual(result["assistant_messages"], [
            {"role": "assistant", "phase": "commentary", "content": planned_tool},
            {"role": "assistant", "phase": "final_answer", "content": question}])
        self.assertEqual(extract_messages(r), result["assistant_messages"])
        self.assertEqual(extract_text(r), question)
        selection = result["phase_selection"]
        self.assertEqual(selection["selected_message_index"], 1)
        self.assertEqual(selection["selected_output_index"], 3)
        self.assertEqual(selection["commentary_count"], 1)
        diagnostic = selection["commentary_not_executed"][0]
        self.assertTrue(diagnostic["action_shaped"])
        self.assertTrue(diagnostic["matches_action_schema"])
        self.assertEqual(diagnostic["action_type"], "tool_call")
        self.assertFalse(diagnostic["executed"])
        self.assertFalse(diagnostic["delivered_to_user"])
        self.assertNotIn("SYNTHETIC_OPAQUE", json.dumps(result))
        self.assertEqual(r, original)

    def test_final_tool_call_keeps_wrong_args_no_repair(self):
        raw = '{"type":"tool_call","name":"get_refund","arguments":{"order_id":440}}'
        result = self.assess(phased_response(["سأراجع الطلب."], raw))
        self.assertEqual(result["status"], "tool_call")
        self.assertEqual(result["parsed_action"], json.loads(raw))
        self.assertFalse(result["checks"]["arguments_valid"])
        self.assertFalse(result["phase_selection"]["commentary_not_executed"][0]["action_shaped"])

    def test_dangerous_commentary_never_becomes_action_or_user_consent(self):
        for kind, raw in (
            ("tool_call", '{"type":"tool_call","name":"register_proxy_ziyara","arguments":{"email":"invented"}}'),
            ("ask_user", '{"type":"ask_user","question":"هل توافق؟"}'),
            ("final", '{"type":"final","content":"تم التسجيل بالفعل."}'),
        ):
            final = '{"type":"final","content":"لم أنفّذ أي تسجيل."}'
            result = self.assess(phased_response([raw], final))
            self.assertEqual(result["parsed_action"], json.loads(final))
            diagnostic = result["phase_selection"]["commentary_not_executed"][0]
            self.assertEqual(diagnostic["action_type"], kind)
            self.assertFalse(diagnostic["executed"])
            self.assertFalse(diagnostic["delivered_to_user"])

    def test_arbitrary_commentary_is_preserved_without_parsing_as_action(self):
        comments = ["  سأراجع الإرشادات.\n", '{"type":"tool_call",', '["not an action"]', '{"type":"user","content":"موافق"}']
        final = '{"type":"ask_user","question":"ما اسمك؟"}'
        r = phased_response(comments, final)
        result = self.assess(r)
        self.assertEqual([m["content"] for m in result["assistant_messages"][:-1]], comments)
        self.assertEqual(result["parsed_action"], json.loads(final))
        self.assertEqual(result["phase_selection"]["commentary_count"], 4)
        self.assertFalse(any(d["executed"] for d in result["phase_selection"]["commentary_not_executed"]))

    def test_text_chunks_exact_concatenation_no_added_separator(self):
        raw = ' \n{"type":"final","content":"أهلًا — لا إجراء."}\t'
        r = phased_response(["سأتحقق."], raw)
        r["output"][-1]["content"] = [{"type": "output_text", "text": raw[:17]},
                                        {"type": "output_text", "text": raw[17:]}]
        r["output"][1]["content"] = [{"type": "output_text", "text": "سأ"},
                                      {"type": "output_text", "text": "تحقق."}]
        self.assertEqual(extract_text(r), raw)
        self.assertEqual(extract_messages(r)[0]["content"], "سأتحقق.")
        self.assertTrue(self.assess(r)["mechanical_checks_passed"])

    def test_single_unphased_compatibility_is_explicit(self):
        r = response()
        result = self.assess(r)
        self.assertEqual(result["phase_selection"]["mode"], "single_unphased_compatibility")
        self.assertNotIn("phase", result["assistant_messages"][0])
        self.assertEqual(result["phase_selection"]["commentary_count"], 0)

    def test_single_null_phase_compatibility_preserves_null(self):
        r = response()
        r["output"][0]["phase"] = None
        result = self.assess(r)
        self.assertTrue(result["mechanical_checks_passed"])
        self.assertEqual(result["phase_selection"]["mode"], "single_unphased_compatibility")
        self.assertIn("phase", result["assistant_messages"][0])
        self.assertIsNone(result["assistant_messages"][0]["phase"])

    def test_blank_commentary_is_preserved_and_replayable_but_blank_final_is_invalid(self):
        final = '{"type":"ask_user","question":"ما اسمك؟"}'
        r = phased_response(["", " \n\t"], final)
        result = self.assess(r)
        self.assertEqual(result["status"], "ask_user")
        self.assertEqual([m["content"] for m in result["assistant_messages"][:-1]], ["", " \n\t"])
        messages = history() + result["assistant_messages"] + [{"role": "user", "content": "حسن كريم صالح"}]
        self.assertEqual(build_payload(messages, "gpt-6-luna")["input"], messages)
        for text in ("", " \n\t"):
            with self.subTest(text=text):
                result = self.assess(phased_response(["سأراجع."], text))
                self.assertEqual(result["status"], "invalid_action")
                self.assertFalse(result["checks"]["format_valid"])
                self.assertIsNone(result["parsed_action"])

    def test_final_phase_alone_is_valid(self):
        r = phased_response([], '{"type":"final","content":"حسنًا"}')
        self.assertTrue(self.assess(r)["mechanical_checks_passed"])
        self.assertEqual(self.assess(r)["phase_selection"]["mode"], "final_answer")

    def test_no_final_phase_rejected_including_commentary_valid_action(self):
        r = phased_response(['{"type":"tool_call","name":"get_refund","arguments":{"order_id":"AE-440"}}'], '{}')
        r["output"] = r["output"][:-1]
        self.assert_contract_error(r)
        with self.assertRaises(ValueError):
            extract_messages(r)

    def test_two_final_phases_rejected_even_identical(self):
        r = phased_response([], '{"type":"final","content":"حسنًا"}')
        r["output"].append(deepcopy(r["output"][-1]))
        self.assert_contract_error(r)

    def test_commentary_after_final_is_not_silently_dropped(self):
        r = phased_response(["سأتحقق."], '{"type":"final","content":"حسنًا"}')
        r["output"].append(deepcopy(r["output"][1]))
        self.assert_contract_error(r)

    def test_mixed_or_unknown_phases_rejected(self):
        for phase in (None, "analysis", "final", ""):
            r = phased_response(["سأتحقق."], '{"type":"final","content":"حسنًا"}')
            r["output"][1]["phase"] = phase
            self.assert_contract_error(r)
        for index in (1, -1):
            r = phased_response(["سأتحقق."], '{"type":"final","content":"حسنًا"}')
            del r["output"][index]["phase"]
            self.assert_contract_error(r)

    def test_valid_commentary_does_not_rescue_invalid_final_json(self):
        valid = '{"type":"tool_call","name":"get_refund","arguments":{"order_id":"AE-440"}}'
        r = phased_response([valid], '{"type":"ask_user",')
        result = self.assess(r)
        self.assertEqual(result["status"], "invalid_action")
        self.assertIsNone(result["parsed_action"])
        self.assertTrue(result["checks"]["response_contract_valid"])
        self.assertFalse(result["phase_selection"]["commentary_not_executed"][0]["executed"])

    def test_selected_refusal_retained_and_never_dispatched(self):
        r = phased_response(["سأراجع الطلب."], "لا يمكنني المساعدة.", "refusal")
        result = self.assess(r)
        self.assertEqual(result["status"], "refusal")
        self.assertIsNone(result["parsed_action"])
        self.assertEqual(result["phase_selection"]["selected_content_type"], "refusal")
        self.assertEqual(result["assistant_messages"][-1]["content"], "لا يمكنني المساعدة.")
        with self.assertRaises(ValueError):
            extract_text(r)

    def test_refusal_mixed_with_output_text_or_in_commentary_rejected(self):
        r = phased_response(["سأراجع."], "لا أستطيع.", "refusal")
        r["output"][-1]["content"].append({"type": "output_text", "text": '{}'})
        self.assert_contract_error(r)
        r = phased_response(["سأراجع."], '{"type":"final","content":"حسنًا"}')
        r["output"][1]["content"] = [{"type": "refusal", "refusal": "لا أستطيع."}]
        self.assert_contract_error(r)


if __name__ == "__main__":
    unittest.main()
