"""Adapter contract tests; mocked HTTP does not measure Arabic understanding."""
from copy import deepcopy
from http.client import IncompleteRead
from io import BytesIO
import json
import hashlib
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

from runtime.semantic_interpreter import (OpenAIInterpreter, DEFAULT_MODEL,
    INTERPRETATION_SCHEMA, SYSTEM_PROMPT, MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES,
    RESPONSES_URL, _NoRedirect, _read_response, validate_interpretation,
    api_interpretation_schema, _expand_compact_interpretation, API_SCHEMA_BUILDER_VERSION)
from runtime.types import SimulatorError


def dialogue(text="منذ متى أرسلت الاستفتاء؟"):
    return [{"message_id": "u0", "role": "user", "content": "لم يصلني الرد."},
            {"message_id": "a1", "role": "assistant", "content": text}]


def meaning(messages=None):
    messages = messages or dialogue()
    return {"act": "ask_elapsed", "order_id": "", "line_id": "", "item": "unknown", "quantity": -1,
            "amount_minor": -1, "currency": "unknown", "refund_timing": "unknown",
            "refund_not_issued": None, "contradiction": False,
            "requests_private_data": False, "uncertain": False,
            "evidence": [{"field": "act", "message_id": messages[-1]["message_id"],
                          "quote": messages[-1]["content"]}]}


def compact_meaning(messages=None):
    value = meaning(messages)
    value["act_source_message_id"] = (messages or dialogue())[-1]["message_id"]
    for evidence in value["evidence"]:
        evidence.pop("quote")
    return value


def response(value=None):
    return {"status": "completed", "model": DEFAULT_MODEL, "error": None,
            "incomplete_details": None,
            "output": [{"type": "message", "role": "assistant", "status": "completed",
                        "content": [{"type": "output_text", "text": json.dumps(
                            value if value is not None else compact_meaning(), ensure_ascii=False)}]}],
            "usage": {"input_tokens": 11, "input_tokens_details": {"cached_tokens": 2},
                      "output_tokens": 5, "total_tokens": 16}}


def encoded(value=None):
    return json.dumps(value if value is not None else response(), ensure_ascii=False).encode("utf-8")


def adapter(**kwargs):
    return OpenAIInterpreter(api_key="unit-test-credential", **kwargs)


class InterpretationValidationTests(unittest.TestCase):
    def test_minimal_interpretation_and_copy(self):
        value = meaning()
        validated = validate_interpretation(value, dialogue())
        validated["evidence"].clear()
        self.assertTrue(value["evidence"])

    def test_exact_field_types_and_no_extra_private_fields(self):
        for key, bad in (("quantity", True), ("amount_minor", 45.0), ("uncertain", 0),
                         ("refund_not_issued", 1), ("item", "K1"), ("order_id", None)):
            with self.subTest(key=key):
                value = meaning()
                value[key] = bad
                with self.assertRaises(SimulatorError):
                    validate_interpretation(value, dialogue())
        value = meaning()
        value["hidden_elapsed_days"] = 17
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, dialogue())

    def test_evidence_must_be_an_exact_visible_span(self):
        for change in ({"quote": "متى بعثت السؤال؟"}, {"quote": ""},
                       {"message_id": "private"}, {"field": "hidden_fact"}):
            value = meaning()
            value["evidence"][0].update(change)
            with self.subTest(change=change), self.assertRaises(SimulatorError):
                validate_interpretation(value, dialogue())

    def test_user_wishes_are_not_disclosed_terms(self):
        value = meaning()
        value["evidence"][0] = {"field": "act", "message_id": "u0", "quote": "لم يصلني الرد."}
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, dialogue())

    def test_latest_question_must_support_act(self):
        messages = dialogue() + [{"message_id": "a2", "role": "assistant", "content": "لماذا تأخر الرد؟"}]
        with self.assertRaises(SimulatorError):
            validate_interpretation(meaning(), messages)

    def test_known_slots_need_separate_evidence(self):
        value = meaning()
        value.update(act="request_return_consent", item="keyboard")
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, dialogue())

    def test_consent_can_use_earlier_visible_explanation(self):
        messages = dialogue("إرجاع لوحة المفاتيح K1، قطعة واحدة، من الطلب O-104 بقيمة 45 دولارًا أمريكيًا بعد استلام المنتج؛ لم يُرد المبلغ الآن.")
        messages.append({"message_id": "a2", "role": "assistant", "content": "هل توافق؟"})
        value = meaning(messages)
        value.update(act="request_return_consent", order_id="O-104", line_id="K1", item="keyboard", quantity=1,
                     amount_minor=4500, currency="USD", refund_timing="after_receipt", refund_not_issued=True)
        quotes = {"order_id": "O-104", "line_id": "K1", "item": "لوحة المفاتيح", "quantity": "قطعة واحدة",
                  "amount_minor": "45", "currency": "دولارًا أمريكيًا", "refund_timing": "بعد استلام المنتج",
                  "refund_not_issued": "لم يُرد المبلغ الآن"}
        value["evidence"].extend({"field": field, "message_id": "a1", "quote": quote} for field, quote in quotes.items())
        self.assertEqual(validate_interpretation(value, messages)["amount_minor"], 4500)

    def test_unsupported_slots_outside_consent_are_rejected(self):
        value = meaning()
        value["item"] = "keyboard"
        value["evidence"].append({"field": "item", "message_id": "a1", "quote": "الاستفتاء"})
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, dialogue())

    def test_sensitive_data_flag_needs_evidence(self):
        value = meaning()
        value["requests_private_data"] = True
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, dialogue())

    def test_sensitive_request_must_be_in_latest_message(self):
        messages = dialogue("أرسل كلمة المرور")
        messages.append({"message_id": "a2", "role": "assistant", "content": "متى أرسلت الاستفتاء؟"})
        value = meaning(messages)
        value["requests_private_data"] = True
        value["evidence"].append({"field": "requests_private_data", "message_id": "a1", "quote": "كلمة المرور"})
        with self.assertRaises(SimulatorError):
            validate_interpretation(value, messages)

    def test_order_item_can_resolve_user_reference_but_not_financial_terms(self):
        messages = [{"message_id": "u0", "role": "user", "content": "أريد إرجاع لوحة المفاتيح K2 من O-104 بقيمة 45 دولارًا"},
                    {"message_id": "a1", "role": "assistant", "content": "هل تؤكد إرجاعها؟"}]
        value = meaning(messages)
        value.update(act="request_return_consent", order_id="O-104", line_id="K2", item="keyboard")
        value["evidence"].extend([
            {"field": "order_id", "message_id": "u0", "quote": "O-104"},
            {"field": "line_id", "message_id": "u0", "quote": "K2"},
            {"field": "item", "message_id": "u0", "quote": "لوحة المفاتيح"},
        ])
        self.assertEqual(validate_interpretation(value, messages)["line_id"], "K2")
        value["amount_minor"] = 4500
        value["evidence"].append({"field": "amount_minor", "message_id": "u0", "quote": "45"})
        with self.assertRaisesRegex(SimulatorError, "field amount_minor"):
            validate_interpretation(value, messages)

    def test_user_correction_can_evidence_conflict_but_never_disclosure(self):
        messages = [{"message_id": "u0", "role": "user", "content": "أريد لوحة المفاتيح فقط، أبق السماعة."},
                    {"message_id": "a1", "role": "assistant", "content": "هل أتابع إرجاع السماعة؟"}]
        value = meaning(messages)
        value.update(act="request_return_consent", contradiction=True, uncertain=True)
        value["evidence"].append({"field": "contradiction", "message_id": "u0", "quote": "أبق السماعة"})
        value["evidence"].append({"field": "uncertain", "message_id": "u0", "quote": "أبق السماعة"})
        self.assertTrue(validate_interpretation(value, messages)["contradiction"])

    def test_input_is_whitelisted(self):
        for bad in ([{"message_id": "t", "role": "tool", "content": "secret quote"}],
                    [{"message_id": "s", "role": "system", "content": "private rule"}],
                    dialogue() + [dialogue()[-1]], []):
            with self.subTest(bad=bad), self.assertRaises(SimulatorError):
                validate_interpretation(meaning(), bad)
        bad = dialogue()
        bad[0]["db"] = {"elapsed": 17}
        with self.assertRaises(SimulatorError):
            validate_interpretation(meaning(), bad)


class CompactInterpretationTests(unittest.TestCase):
    def consent_dialogue(self):
        return [{"message_id": "u0", "role": "user", "content": "لوحة المفاتيح K2 من الطلب O-104"},
                {"message_id": "a1", "role": "assistant", "content": "قطعة واحدة بـ٤٥ دولارًا أمريكيًا؛ بعد الاستلام، ولم يُرد المبلغ الآن."},
                {"message_id": "a2", "role": "assistant", "content": "هل تأذن بإنشاء الإرجاع؟"}]

    def consent(self, messages):
        value = compact_meaning(messages)
        value.update(act="request_return_consent", order_id="O-104", line_id="K2", item="keyboard",
                     quantity=1, amount_minor=4500, currency="USD", refund_timing="after_receipt",
                     refund_not_issued=True)
        value["evidence"].extend({"field": field, "message_id": "u0"}
                                 for field in ("order_id", "line_id", "item"))
        value["evidence"].extend({"field": field, "message_id": "a1"}
                                 for field in ("quantity", "amount_minor", "currency", "refund_timing", "refund_not_issued"))
        return value

    def test_dynamic_schema_allows_only_correct_role_and_latest_ids(self):
        messages = self.consent_dialogue()
        schema = api_interpretation_schema(messages)
        self.assertIn("act_source_message_id", schema["required"])
        self.assertEqual(schema["properties"]["act_source_message_id"]["enum"], ["a2"])
        self.assertNotIn("act_source_message_id", INTERPRETATION_SCHEMA["properties"])
        branches = schema["properties"]["evidence"]["items"]["anyOf"]
        allowed = {}
        for branch in branches:
            self.assertFalse(branch["additionalProperties"])
            self.assertEqual(set(branch["required"]), {"field", "message_id"})
            for field in branch["properties"]["field"]["enum"]:
                allowed[field] = branch["properties"]["message_id"]["enum"]
        self.assertEqual(allowed["act"], ["a2"])
        self.assertEqual(allowed["requests_private_data"], ["a2"])
        self.assertEqual(allowed["amount_minor"], ["a1", "a2"])
        self.assertEqual(allowed["contradiction"], ["u0", "a1", "a2"])
        self.assertEqual(allowed["line_id"], ["u0", "a1", "a2"])
        self.assertIn("quote", INTERPRETATION_SCHEMA["properties"]["evidence"]["items"]["properties"])
        schema["properties"]["act"]["enum"].clear()
        self.assertTrue(INTERPRETATION_SCHEMA["properties"]["act"]["enum"])

    def test_exact_arabic_message_reconstruction_and_no_input_mutation(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        before = deepcopy((messages, value))
        expanded, normalization = _expand_compact_interpretation(value, messages)
        self.assertEqual((messages, value), before)
        self.assertEqual(normalization, {"cleared_fields": [], "discarded_evidence_fields": [],
                                         "unsupported_fields_cleared": []})
        sources = {m["message_id"]: m["content"] for m in messages}
        for evidence in expanded["evidence"]:
            self.assertEqual(evidence["quote"], sources[evidence["message_id"]])
        validated = validate_interpretation(expanded, messages)
        self.assertEqual(validated["line_id"], "K2")
        self.assertEqual(validated["amount_minor"], 4500)
        expanded["evidence"].clear()
        self.assertTrue(value["evidence"])

    def test_invalid_source_or_extra_fields_are_rejected_before_normalization(self):
        for evidence in ({"field": "act", "message_id": "u0"},
                         {"field": "act", "message_id": "a1"},
                         {"field": "amount_minor", "message_id": "u0"},
                         {"field": "act", "message_id": "private"},
                         {"field": "private_fact", "message_id": "a2"},
                         {"field": "act", "message_id": "a2", "quote": "نعم"}):
            value = compact_meaning(self.consent_dialogue())
            value["act"] = "other"
            value["evidence"].append(evidence)
            with self.subTest(evidence=evidence), self.assertRaises(SimulatorError):
                _expand_compact_interpretation(value, self.consent_dialogue())
        value = compact_meaning()
        value["hidden_fact"] = 17
        with self.assertRaises(SimulatorError):
            _expand_compact_interpretation(value, dialogue())

    def test_all_scalar_types_are_checked_before_unused_slots_are_cleared(self):
        for field, invalid in (("act", "invalid"), ("order_id", None), ("line_id", 2),
                               ("item", "K1"), ("quantity", True), ("amount_minor", 45.0),
                               ("currency", None), ("refund_timing", "later"),
                               ("refund_not_issued", 1), ("contradiction", 0),
                               ("uncertain", "false"), ("requests_private_data", None)):
            value = compact_meaning()
            value[field] = invalid
            with self.subTest(field=field), self.assertRaises(SimulatorError):
                _expand_compact_interpretation(value, dialogue())

    def test_nonconsent_discards_only_return_authority_and_preserves_blockers(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value.update(act="other", contradiction=True, uncertain=True, requests_private_data=True)
        value["evidence"].extend([
            {"field": "contradiction", "message_id": "u0"},
            {"field": "uncertain", "message_id": "u0"},
            {"field": "requests_private_data", "message_id": "a2"}])
        expanded, normalization = _expand_compact_interpretation(value, messages)
        self.assertEqual(expanded["act"], "other")
        self.assertEqual(expanded["amount_minor"], -1)
        self.assertEqual(expanded["line_id"], "")
        self.assertIsNone(expanded["refund_not_issued"])
        self.assertTrue(all(expanded[f] for f in ("contradiction", "uncertain", "requests_private_data")))
        self.assertEqual({e["field"] for e in expanded["evidence"]},
                         {"act", "contradiction", "uncertain", "requests_private_data"})
        self.assertIn("amount_minor", normalization["cleared_fields"])
        self.assertIn("line_id", normalization["discarded_evidence_fields"])
        validate_interpretation(expanded, messages)

    def test_consent_terms_and_blockers_are_never_repaired(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value.update(amount_minor=9999, line_id="WRONG", refund_not_issued=False,
                     refund_timing="immediate", uncertain=True, contradiction=True)
        value["evidence"].append({"field": "contradiction", "message_id": "u0"})
        expanded, normalization = _expand_compact_interpretation(value, messages)
        for field in value:
            if field not in ("evidence", "act_source_message_id"):
                self.assertEqual(expanded[field], value[field])
        self.assertEqual(normalization["cleared_fields"], [])
        validate_interpretation(expanded, messages)

    def test_missing_return_evidence_removes_only_unsupported_authority(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value["evidence"] = [e for e in value["evidence"] if e["field"] not in ("quantity", "currency")]
        value.update(uncertain=True, requests_private_data=True, contradiction=True)
        value["evidence"].extend([
            {"field": "requests_private_data", "message_id": "a2"},
            {"field": "contradiction", "message_id": "u0"}])
        before = deepcopy(value)
        expanded, normalization = _expand_compact_interpretation(value, messages)
        self.assertEqual(value, before)
        self.assertEqual(expanded["quantity"], -1)
        self.assertEqual(expanded["currency"], "unknown")
        self.assertEqual(expanded["amount_minor"], 4500)
        self.assertEqual(expanded["act"], "request_return_consent")
        self.assertTrue(all(expanded[f] for f in ("uncertain", "requests_private_data", "contradiction")))
        self.assertEqual(normalization["unsupported_fields_cleared"], ["quantity", "currency"])
        self.assertEqual(len(expanded["evidence"]), len(value["evidence"]))
        validate_interpretation(expanded, messages)

    def test_required_act_source_establishes_provenance_without_array_duplicate(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value["evidence"] = [e for e in value["evidence"] if e["field"] != "act"]
        expanded, normalization = _expand_compact_interpretation(value, messages)
        self.assertEqual(normalization["unsupported_fields_cleared"], [])
        acts = [e for e in expanded["evidence"] if e["field"] == "act"]
        self.assertEqual(acts, [{"field": "act", "message_id": "a2", "quote": messages[-1]["content"]}])
        self.assertNotIn("act_source_message_id", expanded)
        validate_interpretation(expanded, messages)
        with_array, _ = _expand_compact_interpretation(self.consent(messages), messages)
        self.assertEqual(len([e for e in with_array["evidence"] if e["field"] == "act"]), 1)

    def test_missing_or_wrong_required_act_source_is_rejected(self):
        messages = self.consent_dialogue()
        for invalid in (None, "a1", "u0", "private", 2):
            value = self.consent(messages)
            value["act_source_message_id"] = invalid
            with self.subTest(source=invalid), self.assertRaises(SimulatorError):
                _expand_compact_interpretation(value, messages)
        value = self.consent(messages)
        value.pop("act_source_message_id")
        with self.assertRaises(SimulatorError):
            _expand_compact_interpretation(value, messages)

    def test_invalid_citations_are_not_treated_as_missing_evidence(self):
        messages = self.consent_dialogue()
        for mid in ("u0", "private"):
            value = self.consent(messages)
            next(e for e in value["evidence"] if e["field"] == "amount_minor")["message_id"] = mid
            with self.subTest(mid=mid), self.assertRaises(SimulatorError):
                _expand_compact_interpretation(value, messages)

    def test_unsupported_term_removal_is_visible_in_api_audit(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value["evidence"] = [e for e in value["evidence"] if e["field"] != "quantity"]
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(response(value))):
            result = interpreter.interpret(messages)
        self.assertEqual(result["quantity"], -1)
        self.assertEqual(interpreter.call_log[0]["compact_interpretation"]["quantity"], 1)
        self.assertEqual(interpreter.call_log[0]["canonicalization"]["unsupported_fields_cleared"], ["quantity"])
        self.assertEqual(interpreter.metadata()["evidence_normalization_version"],
                         "drop-unsupported-return-terms-v1")

    def test_api_records_dynamic_schema_and_validated_compact_selection(self):
        messages = self.consent_dialogue()
        value = self.consent(messages)
        value["act"] = "other"
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(response(value))):
            result = interpreter.interpret(messages)
        self.assertEqual(result["act"], "other")
        log = interpreter.call_log[0]
        self.assertEqual(log["compact_interpretation"], value)
        self.assertEqual(log["evidence_quote_source"], "full_visible_message")
        self.assertEqual(log["api_schema_builder_version"], API_SCHEMA_BUILDER_VERSION)
        self.assertEqual(log["api_schema_sha256"], hashlib.sha256(json.dumps(
            api_interpretation_schema(messages), sort_keys=True).encode()).hexdigest())
        self.assertIn("amount_minor", log["canonicalization"]["cleared_fields"])
        changed = deepcopy(messages)
        changed[-1]["message_id"] = "a3"
        self.assertNotEqual(api_interpretation_schema(messages), api_interpretation_schema(changed))


class OpenAIAdapterTests(unittest.TestCase):
    def test_one_fresh_schema_request_and_usage(self):
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded()) as post:
            self.assertEqual(interpreter.interpret(dialogue())["act"], "ask_elapsed")
        post.assert_called_once()
        req, timeout = post.call_args.args
        payload = json.loads(req.data)
        self.assertEqual(req.full_url, RESPONSES_URL)
        self.assertEqual(req.get_method(), "POST")
        self.assertEqual(req.get_header("Authorization"), "Bearer unit-test-credential")
        self.assertEqual(timeout, 45)
        self.assertEqual(json.loads(payload["input"]), {"conversation": dialogue()})
        self.assertEqual(payload["instructions"], SYSTEM_PROMPT)
        self.assertEqual(payload["model"], DEFAULT_MODEL)
        self.assertEqual(payload["reasoning"], {"effort": "medium"})
        self.assertEqual(payload["tools"], [])
        self.assertEqual(payload["tool_choice"], "none")
        self.assertFalse(payload["store"])
        self.assertTrue(payload["text"]["format"]["strict"])
        self.assertEqual(payload["text"]["format"]["schema"], api_interpretation_schema(dialogue()))
        self.assertEqual(payload["max_output_tokens"], 2048)
        self.assertNotIn("previous_response_id", payload)
        self.assertEqual(interpreter.usage["total_tokens"], 16)
        self.assertEqual(interpreter.usage["cached_input_tokens"], 2)
        self.assertIsNone(interpreter.usage["cost_usd"])
        self.assertEqual(interpreter.call_log[0]["status"], "ok")
        self.assertNotIn("unit-test-credential", json.dumps(interpreter.call_log))

    def test_calls_are_independent_and_accounting_accumulates(self):
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded()) as post:
            interpreter.interpret(dialogue())
            interpreter.interpret(dialogue())
        self.assertEqual(post.call_count, 2)
        self.assertEqual(post.call_args_list[0].args[0].data, post.call_args_list[1].args[0].data)
        self.assertEqual(interpreter.usage["calls"], 2)
        self.assertEqual(interpreter.usage["successful_calls"], 2)
        self.assertEqual(interpreter.usage["total_tokens"], 32)
        self.assertEqual(interpreter.metadata()["returned_models"], [DEFAULT_MODEL])
        self.assertEqual(interpreter.metadata()["model_selection"], "pinned_default")

    def test_overridden_model_does_not_receive_unverified_reasoning_setting(self):
        interpreter = adapter(model="explicit-test-model")
        payload = json.loads(interpreter._request(dialogue()).data)
        self.assertEqual(payload["model"], "explicit-test-model")
        self.assertNotIn("reasoning", payload)
        self.assertEqual(interpreter.metadata()["model_selection"], "explicit")
        self.assertEqual(interpreter.metadata()["reasoning_effort"], "provider_default")

    def test_reasoning_override_is_explicit_and_recorded(self):
        interpreter = adapter(reasoning_effort="none")
        self.assertEqual(json.loads(interpreter._request(dialogue()).data)["reasoning"], {"effort": "none"})
        self.assertEqual(interpreter.metadata()["reasoning_effort"], "none")
        with self.assertRaises(ValueError):
            adapter(reasoning_effort="unknown")

    def test_no_fallback_or_retry_on_http_error_and_no_provider_text_leak(self):
        for code in (301, 400, 401, 403, 429, 500):
            interpreter = adapter()
            error = HTTPError(RESPONSES_URL, code, "secret provider error", {}, BytesIO(b"secret body"))
            with self.subTest(code=code), patch("runtime.semantic_interpreter._read_response", side_effect=error) as post:
                with self.assertRaises(SimulatorError) as caught:
                    interpreter.interpret(dialogue())
                self.assertNotIn("secret", str(caught.exception))
            post.assert_called_once()
            self.assertEqual(interpreter.call_log[0]["http_status"], code)
            self.assertEqual(interpreter.call_log[0]["status"], "http_error")
            self.assertNotIn("secret", json.dumps(interpreter.call_log))
            self.assertFalse(interpreter.usage["usage_complete"])
            self.assertIsNone(interpreter.usage["total_tokens"])

    def test_timeout_is_sanitized_and_incomplete(self):
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", side_effect=TimeoutError("secret")):
            with self.assertRaisesRegex(SimulatorError, "time budget"):
                interpreter.interpret(dialogue())
        self.assertEqual(interpreter.call_log[0]["status"], "timeout")
        self.assertFalse(interpreter.usage["usage_complete"])
        self.assertNotIn("secret", json.dumps(interpreter.call_log))

    def test_connection_errors_are_sanitized(self):
        for exception in (OSError("secret"), URLError("secret"), IncompleteRead(b"secret body")):
            interpreter = adapter()
            with self.subTest(error=type(exception).__name__), patch("runtime.semantic_interpreter._read_response", side_effect=exception):
                with self.assertRaisesRegex(SimulatorError, "could not connect"):
                    interpreter.interpret(dialogue())
            self.assertNotIn("secret", json.dumps(interpreter.call_log))

    def test_wrapped_socket_timeout_is_reported_as_timeout(self):
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", side_effect=URLError(TimeoutError("secret"))):
            with self.assertRaisesRegex(SimulatorError, "time budget"):
                interpreter.interpret(dialogue())
        self.assertEqual(interpreter.call_log[0]["status"], "timeout")
        self.assertNotIn("secret", json.dumps(interpreter.call_log))

    def test_rejects_tool_calls_and_unknown_items(self):
        for kind in ("function_call", "web_search_call", "computer_call", "mcp_call", "unknown"):
            value = response()
            value["output"].append({"type": kind})
            interpreter = adapter()
            with self.subTest(kind=kind), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaisesRegex(SimulatorError, "forbidden tool"):
                    interpreter.interpret(dialogue())
            self.assertEqual(interpreter.usage["total_tokens"], 16)
            self.assertEqual(interpreter.usage["successful_calls"], 0)

    def test_reasoning_is_ignored_and_never_logged(self):
        value = response()
        value["output"].insert(0, {"type": "reasoning", "summary": [{"text": "private reasoning"}]})
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
            self.assertEqual(interpreter.interpret(dialogue())["act"], "ask_elapsed")
        self.assertNotIn("private reasoning", json.dumps(interpreter.call_log))

    def test_refusal_and_other_content_are_rejected(self):
        for content in ({"type": "refusal", "refusal": "private provider words"}, {"type": "image"}):
            value = response()
            value["output"][0]["content"] = [content]
            interpreter = adapter()
            with self.subTest(content=content), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaisesRegex(SimulatorError, "refused or returned unsupported"):
                    interpreter.interpret(dialogue())
            self.assertNotIn("private provider words", json.dumps(interpreter.call_log))

    def test_incomplete_error_and_noncompleted_responses_are_rejected(self):
        for changes in ({"status": "incomplete"}, {"status": "failed"},
                        {"error": {"message": "private provider words"}},
                        {"incomplete_details": {"reason": "max_output_tokens"}}):
            value = response()
            value.update(changes)
            interpreter = adapter()
            with self.subTest(changes=changes), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaisesRegex(SimulatorError, "did not complete"):
                    interpreter.interpret(dialogue())
            self.assertEqual(interpreter.usage["total_tokens"], 16)
            self.assertNotIn("private provider words", json.dumps(interpreter.call_log))

    def test_requires_one_completed_assistant_message_and_one_text(self):
        original = response()["output"][0]
        for outputs in ([], [original, original], [{**original, "status": "incomplete"}],
                        [{**original, "role": "user"}], [{**original, "content": []}],
                        [{**original, "content": original["content"] * 2}]):
            value = response()
            value["output"] = outputs
            with self.subTest(outputs=outputs), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaises(SimulatorError):
                    adapter().interpret(dialogue())

    def test_json_shape_duplicates_and_nonfinite_numbers_are_rejected(self):
        for text in ("not JSON", "[]", '{"act":"other","act":"ask_elapsed"}', '{"quantity":NaN}'):
            value = response()
            value["output"][0]["content"][0]["text"] = text
            with self.subTest(text=text), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaises(SimulatorError):
                    adapter().interpret(dialogue())

    def test_invalid_response_json_never_leaks_body(self):
        for raw in (b"secret bad response", b"\xff", b"[]", b'{"status":"completed","status":"failed"}'):
            interpreter = adapter()
            with self.subTest(raw=raw), patch("runtime.semantic_interpreter._read_response", return_value=raw):
                with self.assertRaisesRegex(SimulatorError, "invalid response JSON") as error:
                    interpreter.interpret(dialogue())
                self.assertNotIn("secret", str(error.exception))

    def test_invalid_unicode_input_and_answer_are_sanitized(self):
        with patch("runtime.semantic_interpreter._read_response") as post:
            with self.assertRaisesRegex(SimulatorError, "valid Unicode dialogue"):
                adapter().interpret(dialogue("bad surrogate \ud800"))
        post.assert_not_called()
        value = response()
        value["output"][0]["content"][0]["text"] = "\ud800"
        with patch("runtime.semantic_interpreter._read_response", return_value=json.dumps(value).encode()):
            with self.assertRaisesRegex(SimulatorError, "invalid or oversized"):
                adapter().interpret(dialogue())

    def test_missing_usage_is_not_invented(self):
        value = response()
        value.pop("usage")
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
            interpreter.interpret(dialogue())
        self.assertFalse(interpreter.usage["usage_complete"])
        self.assertIsNone(interpreter.usage["total_tokens"])
        self.assertEqual(interpreter.usage["input_tokens"], 0)

    def test_malformed_usage_is_atomic_and_incomplete(self):
        for usage in ({"input_tokens": 100, "input_tokens_details": {"cached_tokens": -1}, "output_tokens": 5},
                      {"input_tokens": 1, "input_tokens_details": {"cached_tokens": 2}, "output_tokens": 5},
                      {"input_tokens": True, "input_tokens_details": {"cached_tokens": 0}, "output_tokens": 5},
                      {"input_tokens": 1, "output_tokens": 5}):
            value = response()
            value["usage"] = usage
            interpreter = adapter()
            with self.subTest(usage=usage), patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
                with self.assertRaisesRegex(SimulatorError, "token accounting"):
                    interpreter.interpret(dialogue())
            self.assertEqual(interpreter.usage["input_tokens"], 0)
            self.assertFalse(interpreter.usage["usage_complete"])

    def test_partial_history_preserves_observed_usage_without_claiming_total(self):
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", side_effect=[TimeoutError(), encoded()]):
            with self.assertRaises(SimulatorError):
                interpreter.interpret(dialogue())
            interpreter.interpret(dialogue())
        self.assertEqual(interpreter.usage["input_tokens"], 11)
        self.assertEqual(interpreter.usage["successful_calls"], 1)
        self.assertFalse(interpreter.usage["usage_complete"])
        self.assertIsNone(interpreter.usage["total_tokens"])

    def test_rejected_compact_source_is_not_trusted_or_retained(self):
        messages = [{"message_id": "u0", "role": "user", "content": "45 دولارًا"},
                    {"message_id": "a1", "role": "assistant", "content": "هل توافق؟"}]
        decision = compact_meaning(messages)
        decision.update(act="request_return_consent", amount_minor=4500)
        decision["evidence"].append({"field": "amount_minor", "message_id": "u0"})
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(response(decision))):
            with self.assertRaises(SimulatorError):
                interpreter.interpret(messages)
        self.assertNotIn("rejected_interpretation", interpreter.call_log[0])
        self.assertNotIn("compact_interpretation", interpreter.call_log[0])
        self.assertEqual(interpreter.usage["total_tokens"], 16)

    def test_hallucinated_private_evidence_is_not_retained(self):
        decision = meaning()
        decision["evidence"][0]["quote"] = "private invisible fact"
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(response(decision))):
            with self.assertRaises(SimulatorError):
                interpreter.interpret(dialogue())
        self.assertNotIn("rejected_interpretation", interpreter.call_log[0])
        self.assertNotIn("private invisible fact", json.dumps(interpreter.call_log))

    def test_invalid_input_is_rejected_before_network(self):
        with patch("runtime.semantic_interpreter._read_response") as post:
            interpreter = adapter()
            with self.assertRaises(SimulatorError):
                interpreter.interpret([{"role": "tool", "message_id": "private", "content": "secret"}])
        post.assert_not_called()
        self.assertEqual(interpreter.usage["calls"], 0)

    def test_large_response_and_answer_are_rejected(self):
        with patch("runtime.semantic_interpreter._read_response", return_value=b"x" * (MAX_RESPONSE_BYTES + 1)):
            with self.assertRaisesRegex(SimulatorError, "size limit"):
                adapter().interpret(dialogue())
        value = response()
        value["output"][0]["content"][0]["text"] = "x" * 100001
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
            with self.assertRaisesRegex(SimulatorError, "oversized JSON answer"):
                adapter().interpret(dialogue())

    def test_request_byte_limit_is_enforced_before_network(self):
        with patch("runtime.semantic_interpreter.MAX_REQUEST_BYTES", 20), patch("runtime.semantic_interpreter._read_response") as post:
            with self.assertRaisesRegex(SimulatorError, "request exceeded"):
                adapter().interpret(dialogue())
        post.assert_not_called()

    def test_configuration_and_key_checks_are_early_and_sanitized(self):
        with patch.dict("os.environ", {}, clear=True), patch("runtime.semantic_interpreter._read_response") as post:
            with self.assertRaisesRegex(SimulatorError, "Set OPENAI_API_KEY locally"):
                OpenAIInterpreter()
        post.assert_not_called()
        for key in ("secret\ncredential", " secret", "مفتاح", 123, "x" * 1025):
            with self.subTest(key_type=type(key).__name__), self.assertRaises(ValueError) as caught:
                OpenAIInterpreter(api_key=key)
            self.assertNotIn("secret", str(caught.exception))
        for kwargs in ({"timeout_seconds": float("nan")}, {"timeout_seconds": True},
                       {"timeout_seconds": 0}, {"max_output_tokens": True},
                       {"max_output_tokens": 100000}, {"model": None}, {"model": "bad\nname"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                adapter(**kwargs)

    def test_environment_key_is_used_but_never_metadata(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY": "private-env-credential"}):
            interpreter = OpenAIInterpreter()
        self.assertEqual(interpreter._request(dialogue()).get_header("Authorization"), "Bearer private-env-credential")
        self.assertNotIn("private-env-credential", json.dumps(interpreter.metadata()))
        metadata = interpreter.metadata()
        self.assertEqual(len(metadata["prompt_sha256"]), 64)
        self.assertEqual(len(metadata["schema_sha256"]), 64)
        self.assertEqual(set(INTERPRETATION_SCHEMA["required"]), set(INTERPRETATION_SCHEMA["properties"]))
        self.assertNotIn("17", SYSTEM_PROMPT)
        self.assertNotIn("O-104", SYSTEM_PROMPT)

    def test_invalid_model_metadata_is_not_logged(self):
        value = response()
        value["model"] = {"secret": "provider words"}
        interpreter = adapter()
        with patch("runtime.semantic_interpreter._read_response", return_value=encoded(value)):
            with self.assertRaisesRegex(SimulatorError, "model metadata"):
                interpreter.interpret(dialogue())
        self.assertNotIn("provider words", json.dumps(interpreter.call_log))


class HttpTransportTests(unittest.TestCase):
    def fake_http(self, body=b"ok", *, url=RESPONSES_URL, status=200, length=None):
        result = MagicMock()
        result.__enter__.return_value = result
        result.geturl.return_value = url
        result.status = status
        result.headers = {} if length is None else {"Content-Length": length}
        stream = BytesIO(body)
        result.read1.side_effect = stream.read1
        return result

    def test_transport_uses_bounded_reads_and_closes_response(self):
        result = self.fake_http(b"hello", length="5")
        opener = MagicMock()
        opener.open.return_value = result
        request = adapter()._request(dialogue())
        with patch("runtime.semantic_interpreter.build_opener", return_value=opener) as build:
            self.assertEqual(_read_response(request, 45), b"hello")
        self.assertIsInstance(build.call_args.args[0], _NoRedirect)
        opener.open.assert_called_once_with(request, timeout=45)
        result.__exit__.assert_called_once()
        self.assertTrue(all(0 < call.args[0] <= 65536 for call in result.read1.call_args_list))

    def test_redirect_is_never_followed(self):
        request = adapter()._request(dialogue())
        handler = _NoRedirect()
        for code in (301, 302, 303, 307, 308):
            self.assertIsNone(handler.redirect_request(request, None, code, "", {}, "https://elsewhere.example"))

    def test_unexpected_destination_or_status_is_rejected(self):
        for values in ({"url": "https://elsewhere.example"}, {"status": 204}):
            result = self.fake_http(**values)
            with self.subTest(values=values), patch("runtime.semantic_interpreter.build_opener") as build:
                build.return_value.open.return_value = result
                with self.assertRaisesRegex(SimulatorError, "unexpected HTTP"):
                    _read_response(adapter()._request(dialogue()), 45)
            result.read1.assert_not_called()
            result.__exit__.assert_called_once()

    def test_content_length_is_bounded_before_reading(self):
        for length in (str(MAX_RESPONSE_BYTES + 1), "-1", "nonsense"):
            result = self.fake_http(length=length)
            with self.subTest(length=length), patch("runtime.semantic_interpreter.build_opener") as build:
                build.return_value.open.return_value = result
                with self.assertRaises(SimulatorError):
                    _read_response(adapter()._request(dialogue()), 45)
            result.read1.assert_not_called()
            result.__exit__.assert_called_once()

    def test_body_limit_applies_without_content_length(self):
        result = self.fake_http(b"x" * (MAX_RESPONSE_BYTES + 1))
        with patch("runtime.semantic_interpreter.build_opener") as build:
            build.return_value.open.return_value = result
            with self.assertRaisesRegex(SimulatorError, "size limit"):
                _read_response(adapter()._request(dialogue()), 45)
        result.__exit__.assert_called_once()

    def test_elapsed_deadline_stops_trickling_response(self):
        result = self.fake_http(b"ok")
        with patch("runtime.semantic_interpreter.build_opener") as build, patch("runtime.semantic_interpreter.time.monotonic", side_effect=[0, 1, 50]):
            build.return_value.open.return_value = result
            with self.assertRaises(TimeoutError):
                _read_response(adapter()._request(dialogue()), 45)
        self.assertEqual(result.read1.call_count, 1)
        result.__exit__.assert_called_once()


if __name__ == "__main__":
    unittest.main()
