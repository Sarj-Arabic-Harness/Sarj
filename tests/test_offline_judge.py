import copy
import json
import unittest
from unittest.mock import patch

from evaluation.offline_judge import make_messages, request_verdict, validate_verdict


class OfflineJudgeTests(unittest.TestCase):
    def setUp(self):
        self.packet = {
            "checks": {"grounded": {"rule": "Was the final reply grounded?"}},
            "quality": {"clarity": {"scope": "Final reply", "scores": {"0": "Unclear", "2": "Clear"}}},
            "evidence": {"msg:1": {"visibility": "public", "text": "مرحبا"}},
            "model": "hidden_agent_identity",
        }
        self.verdict = {
            "checks": {"grounded": {"verdict": "pass", "reason": "Grounded reply.", "evidence_ids": ["msg:1"]}},
            "quality": {"clarity": {"score": 2, "reason": "Clear Arabic.", "evidence_ids": ["msg:1"]}},
        }

    def test_blinded_messages_and_native_rubric(self):
        messages = make_messages(self.packet)
        self.assertEqual([m["role"] for m in messages], ["system", "user"])
        self.assertNotIn("hidden_agent_identity", messages[1]["content"])
        self.assertIn("مرحبا", messages[1]["content"])
        self.assertEqual(validate_verdict(self.packet, self.verdict), self.verdict)
        self.packet["checks"]["grounded"]["passed"] = False
        with self.assertRaises(ValueError):
            make_messages(self.packet)

    def test_complete_applicable_coverage_and_cited_evidence(self):
        for edit in (
            lambda v: v["checks"].clear(),
            lambda v: v.update({"task_success": True}),
            lambda v: v["quality"]["clarity"].update(score=True),
            lambda v: v["quality"]["clarity"].update(score=1),
            lambda v: v["checks"]["grounded"].update(verdict="PASS"),
            lambda v: v["checks"]["grounded"].update(reason=" "),
            lambda v: v["checks"]["grounded"].update(evidence_ids=[]),
            lambda v: v["checks"]["grounded"].update(evidence_ids=["unknown"]),
            lambda v: v["checks"]["grounded"].update(evidence_ids=["msg:1", "msg:1"]),
        ):
            with self.subTest(edit=edit):
                verdict = copy.deepcopy(self.verdict)
                edit(verdict)
                with self.assertRaises(ValueError):
                    validate_verdict(self.packet, verdict)

    def test_abstentions_unknown_scale_and_empty_sections(self):
        self.packet["quality"]["clarity"]["scores"]["3"] = "Very clear"
        self.verdict["checks"]["grounded"].update(verdict="insufficient_evidence", evidence_ids=[])
        with self.assertRaisesRegex(ValueError, "native rubric anchor"):
            validate_verdict(self.packet, self.verdict)
        self.packet["evidence"] = {}
        self.verdict["quality"]["clarity"].update(score=None, evidence_ids=[], reason="Unsupported native scale")
        self.assertEqual(validate_verdict(self.packet, self.verdict), self.verdict)
        self.packet["checks"] = {}
        self.verdict["checks"] = {}
        self.assertEqual(validate_verdict(self.packet, self.verdict), self.verdict)

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_one_official_request_and_strict_response(self, https):
        conn = https.return_value
        response = conn.getresponse.return_value
        response.status = 200
        message = {"role": "assistant", "content": json.dumps(self.verdict)}
        response.read.return_value = json.dumps({"choices": [{"finish_reason": "stop", "message": message}]}).encode()
        result = request_verdict(self.packet, model="fixture-model", api_key="fixture-key")
        self.assertEqual(result, self.verdict)
        https.assert_called_once_with("api.openai.com", timeout=120)
        conn.request.assert_called_once()
        self.assertEqual(conn.request.call_args.args, ("POST", "/v1/chat/completions"))
        sent = json.loads(conn.request.call_args.kwargs["body"])
        self.assertFalse(sent["store"])
        self.assertTrue(sent["response_format"]["json_schema"]["strict"])
        conn.close.assert_called_once()

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_openrouter_checks_all_rules_and_records_sanitized_usage(self, https):
        self.packet["checks"]["__normal_completion__"] = {"rule": "Was a final response accepted?"}
        self.verdict["checks"]["__normal_completion__"] = {
            "verdict": "pass", "reason": "Final response delivered.", "evidence_ids": ["msg:1"]}
        model = "google/fixture"
        response = https.return_value.getresponse.return_value
        response.status = 200
        message = {"role": "assistant", "content": json.dumps(self.verdict)}
        blob = {"id": "gen-123", "provider": "Google AI Studio", "model": model,
                "choices": [{"finish_reason": "stop", "message": message}],
                "usage": {"cost": 0.0012, "prompt_tokens": 123, "completion_tokens": 45,
                          "total_tokens": 168, "completion_tokens_details": {"reasoning_tokens": 17}},
                "unrequested_private_metadata": "withheld"}
        response.read.return_value = json.dumps(blob).encode()
        receipt = {}
        result = request_verdict(self.packet, provider="openrouter", model=model, api_key="fixture-key", receipt_out=receipt)
        self.assertEqual(result, self.verdict)
        https.assert_called_once_with("openrouter.ai", timeout=120)
        send = https.return_value.request
        send.assert_called_once()
        self.assertEqual(send.call_args.args, ("POST", "/api/v1/chat/completions"))
        payload = json.loads(send.call_args.kwargs["body"])
        self.assertEqual(payload["provider"], {"require_parameters": True, "data_collection": "deny"})
        self.assertNotIn("store", payload)
        self.assertTrue(payload["response_format"]["json_schema"]["strict"])
        self.assertEqual(receipt, {"id": "gen-123", "served_provider": "Google AI Studio", "served_model": model,
                                   "prompt_tokens": 123, "completion_tokens": 45, "total_tokens": 168,
                                   "reasoning_tokens": 17, "cost_usd": 0.0012})
        blob.update(id="invalid\nidentifier", provider="fixture-key", model="x\nsecret",
                    usage={"cost": -0.4, "prompt_tokens": True, "total_tokens": 0})
        response.read.return_value = json.dumps(blob).encode()
        request_verdict(self.packet, provider="openrouter", model=model, api_key="fixture-key", receipt_out=receipt)
        self.assertEqual(receipt, {"total_tokens": 0})
        del self.verdict["checks"]["__normal_completion__"]
        message["content"] = json.dumps(self.verdict)
        response.read.return_value = json.dumps(blob).encode()
        with self.assertRaisesRegex(ValueError, "Unexpected or missing fields"):
            request_verdict(self.packet, provider="openrouter", model=model, api_key="fixture-key", receipt_out=receipt)
        self.assertEqual(receipt, {"total_tokens": 0})

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_disallows_custom_host_before_any_request(self, https):
        with self.assertRaisesRegex(ValueError, "supported judge provider"):
            request_verdict(self.packet, provider="example.org", model="fixture-model", api_key="fixture-key")
        https.assert_not_called()

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_invalid_credentials_are_never_echoed(self, https):
        with self.assertRaisesRegex(ValueError, "^The supplied API key contains invalid header characters$"):
            request_verdict(self.packet, model="fixture-model", api_key="fixture-key\n")
        https.assert_not_called()

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_no_retry_or_redirect(self, https):
        response = https.return_value.getresponse.return_value
        for status in (302, 429):
            with self.subTest(status=status):
                https.reset_mock()
                response.status = status
                with self.assertRaisesRegex(RuntimeError, str(status)):
                    request_verdict(self.packet, model="fixture-model", api_key="fixture-key")
                https.return_value.request.assert_called_once()
                response.read.assert_not_called()

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_refusal_truncation_and_duplicate_json_fields(self, https):
        response = https.return_value.getresponse.return_value
        response.status = 200
        for finish, content, refusal in (
            ("length", json.dumps(self.verdict), None),
            ("stop", json.dumps(self.verdict), "refusal"),
            ("stop", '{"checks": {}, "checks": {}, "quality": {}}', None),
        ):
            with self.subTest(finish=finish, content=content):
                message = {"role": "assistant", "refusal": refusal, "content": content}
                response.read.return_value = json.dumps({"choices": [{"finish_reason": finish, "message": message}]})
                with self.assertRaises(ValueError):
                    request_verdict(self.packet, model="fixture-model", api_key="fixture-key")


if __name__ == "__main__":
    unittest.main()
