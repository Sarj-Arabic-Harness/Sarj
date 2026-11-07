"""Native Bedrock boundary tests; all model responses are explicitly mocked."""
from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from runtime import government_bedrock as bedrock
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export, EvidenceError


def response(*blocks, stop="end_turn", usage=True):
    result = {"output": {"message": {"role": "assistant", "content": list(blocks)}},
              "stopReason": stop, "metrics": {"latencyMs": 1}}
    if usage:
        result["usage"] = {"inputTokens": 10, "outputTokens": 3, "totalTokens": 63,
                           "cacheReadInputTokens": 30, "cacheWriteInputTokens": 20}
    return result


def call(name, arguments, number=1):
    return {"toolUse": {"toolUseId": f"mock-call-{number}", "name": name, "input": arguments}}


class BedrockTests(unittest.TestCase):
    def execute(self, transport, **kwargs):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        directory, summary = runner.run(model=kwargs.pop("model", "mock-bedrock-model"), provider="bedrock", region="us-east-1",
            output=Path(temp.name) / "run", transport=transport, **kwargs)
        return directory, summary, json.loads((directory / "record.json").read_text())

    def test_native_tool_loop_and_usage_are_preserved_without_private_answers(self):
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            return response(call("list_documents", {}), stop="tool_use") if len(requests) == 1 else response({"text": "اطلعت على فهرس الوثائق فقط."})
        directory, summary, record = self.execute(transport, prompt_cache="5m")
        self.assertEqual(summary["termination"], "final")
        self.assertEqual(summary["evaluation_status"], "pending_review")
        self.assertIsNone(summary["task_success"])
        self.assertEqual(record["run_type"], "mocked_model_agent")
        self.assertEqual(record["model"]["returned"], [])
        self.assertEqual(record["metrics"]["input_tokens"], 120)
        self.assertEqual(record["metrics"]["total_tokens"], 126)
        self.assertEqual(record["metrics"]["bedrock_usage"]["cache_write_input_tokens"], 40)
        self.assertIsNone(record["metrics"]["cost_usd"])
        for i, payload in enumerate(requests, 1):
            self.assertEqual(json.loads((directory / f"api_calls/{i:03d}.request.json").read_text()), payload)
            self.assertNotIn("input", payload)
            self.assertNotIn("reference_solutions", json.dumps(payload))
            self.assertNotIn("expected_results", json.dumps(payload))
            checkpoints = sum(json.dumps(payload, ensure_ascii=False).count(s) for s in ['"cachePoint"'])
            self.assertLessEqual(checkpoints, 4)
        result = requests[1]["messages"][-1]["content"][0]["toolResult"]
        self.assertEqual(result["toolUseId"], "mock-call-1")
        self.assertEqual(result["status"], "success")
        self.assertEqual(len(result["content"][0]["json"]["documents"]), 4)
        native = json.loads((directory / "api_calls/001.response.json").read_text())
        self.assertEqual(native["stopReason"], "tool_use")
        self.assertEqual(native["usage"]["inputTokens"], 10)
        text = export(directory).read_text()
        self.assertIn("Native model response", text)
        self.assertIn("اطلعت على فهرس الوثائق فقط.", text)
        self.assertIn("toolUseId", text)
        changed = json.loads((directory / "api_calls/002.request.json").read_text())
        changed["messages"][0]["content"][0]["text"] = "changed initial request"
        (directory / "api_calls/002.request.json").write_text(json.dumps(changed))
        with self.assertRaises(EvidenceError):
            export(directory)

    def test_task22_followup_arrives_after_real_saved_artifact(self):
        from domains.government.scenarios.kw_residence_transfer_revision import conditions
        package = runner.ROOT / 'domains/government/scenarios/kw_residence_transfer_revision'
        stages = json.loads((package / 'reference_bundle.json').read_text())["stages"]
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            n = len(requests)
            if n <= 2:
                return response(call("save_bundle", {"request_id": f"mock-{n}", "expected_revision": n-1,
                    **stages[n-1]}, n), stop="tool_use")
            return response({"text": "حفظت نسختين محلياً، ولم أرسل أي طلب حكومي."})
        directory, summary, record = self.execute(transport, task_id=conditions.task_for_condition("ar")["task_id"], tool_language="ar")
        event = record["task"]["events"][0]["effect"]["message"]
        self.assertNotIn(event, json.dumps(requests[0], ensure_ascii=False))
        received = requests[1]["messages"][-1]["content"]
        self.assertIn("toolResult", received[0])
        self.assertEqual(received[1], {"text": event})
        self.assertEqual(summary["termination"], "final")
        self.assertEqual(len(record["final_state"]["versions"]), 2)
        self.assertTrue(record["artifacts"]["sha256"])
        self.assertTrue(summary["input_files_unchanged_during_run"])
        self.assertIn("runtime/government_bedrock.py", json.loads((directory / 'manifest.json').read_text())["sha256"])

    def test_bilingual_conversion_preserves_schema_names_and_full_descriptions(self):
        for language in ("ar", "en"):
            contracts = runner.lb_conditions.tools_for_condition(language)
            native = runner._api_tools(contracts, language)
            session = bedrock.ConverseSession("تعليمات", "حدود", "سؤال", native)
            specs = session.request(32)["toolConfig"]["tools"]
            self.assertEqual(len(specs), len(contracts))
            for spec, tool in zip(specs, native):
                self.assertEqual(spec["toolSpec"], {"name": tool["name"], "description": tool["description"],
                    "inputSchema": {"json": tool["parameters"]}})

    def test_unknown_tool_is_not_executed_and_error_goes_back_to_model(self):
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            if len(requests) == 1:
                return response(call("run_shell", {"command": "forbidden"}), stop="tool_use")
            result = payload["messages"][-1]["content"][0]["toolResult"]
            self.assertEqual(result["status"], "error")
            self.assertEqual(result["content"][0]["json"]["error"]["code"], "UNKNOWN_TOOL")
            return response({"text": "الأداة غير متاحة."})
        _, summary, record = self.execute(transport)
        self.assertEqual(summary["tool_calls"], 1)
        self.assertEqual(record["initial_state"], record["final_state"])

    def test_parallel_tool_requests_fail_without_partial_execution(self):
        _, summary, _ = self.execute(lambda *_: response(call("list_documents", {}, 1),
            call("list_documents", {}, 2), stop="tool_use"), model="us.anthropic.claude-sonnet-4-6")
        self.assertEqual(summary["termination"], "agent_error")
        self.assertEqual(summary["tool_calls"], 0)

    def test_claude_requests_disable_parallel_generation_and_still_allow_final(self):
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            return (response(call("list_documents", {}), stop="tool_use") if len(requests) == 1
                    else response({"text": "انتهيت من قراءة الفهرس فقط."}))
        directory, summary, record = self.execute(transport,
            model="us.anthropic.claude-sonnet-4-6", prompt_cache="5m")
        self.assertEqual(summary['termination'], 'final')
        self.assertEqual(summary['tool_calls'], 1)
        expected = {"tool_choice": {"disable_parallel_tool_use": True}}
        for request in requests:
            self.assertEqual(request['additionalModelRequestFields'], expected)
            self.assertEqual(request['toolConfig']['toolChoice'], {'auto': {}})
            self.assertNotIn('type', request['additionalModelRequestFields']['tool_choice'])
        settings = json.loads((directory/'settings.json').read_text())
        self.assertEqual(settings['additional_model_request_fields'], expected)
        self.assertIs(settings['parallel_tool_calls'], False)
        self.assertEqual(settings['adapter_version'], 'government-bedrock-converse-v2')
        self.assertIn('disable_parallel_tool_use', export(directory).read_text())
        self.assertTrue(record['input_files_unchanged_during_run'])

    def test_claude_specific_field_is_not_sent_for_other_or_unresolved_models(self):
        for model in ('anthropic.claude-sonnet-4-6', 'us.anthropic.claude-sonnet-4-6',
                      'eu.anthropic.claude-sonnet-4-6', 'global.anthropic.claude-sonnet-4-6'):
            self.assertTrue(bedrock.named_claude_model(model))
        for model in ('amazon.nova-pro-v1:0', 'mock-bedrock-model', 'us.anthropic.',
                      'untrusted.us.anthropic.claude', 'arn:aws:bedrock:us-east-1:000000000000:application-inference-profile/example'):
            self.assertFalse(bedrock.named_claude_model(model))
        requests = []
        def transport(payload, timeout):
            requests.append(payload)
            return response({'text': 'Mocked final.'})
        directory, _, _ = self.execute(transport, model='amazon.nova-pro-v1:0')
        self.assertNotIn('additionalModelRequestFields', requests[0])
        self.assertIsNone(json.loads((directory/'settings.json').read_text())['parallel_tool_calls'])

    def test_single_call_setting_survives_request_mutation_and_requires_boolean(self):
        session = bedrock.ConverseSession('', '', 'طلب', [], disable_parallel_tool_use=True)
        request = session.request(64)
        request['additionalModelRequestFields']['tool_choice']['disable_parallel_tool_use'] = False
        self.assertTrue(session.request(64)['additionalModelRequestFields']['tool_choice']['disable_parallel_tool_use'])
        with self.assertRaises(ValueError):
            bedrock.ConverseSession('', '', 'طلب', [], disable_parallel_tool_use='true')

    def test_output_limit_preserves_text_without_accepting_it_as_final(self):
        directory, summary, record = self.execute(lambda *_: response({"text": "إجابة غير مكتملة"}, stop="max_tokens"))
        self.assertEqual(summary["termination"], "budget_exhausted")
        self.assertEqual(summary["model_requests"], 1)
        self.assertEqual(record["metrics"]["output_tokens"], 3)
        self.assertIn("إجابة غير مكتملة", export(directory).read_text())

    def test_missing_usage_is_unknown_not_zero(self):
        _, summary, record = self.execute(lambda *_: response({"text": "لا توجد نتيجة."}, usage=False))
        self.assertIsNone(record["metrics"]["input_tokens"])
        self.assertTrue(all(v is None for v in record["metrics"]["bedrock_usage"].values()))
        self.assertEqual(summary["usage"]["usage_coverage"], "partial_or_unknown")

    def test_usage_arithmetic_and_invalid_buckets(self):
        raw = response({"text": "text"})
        raw["usage"]["totalTokens"] = 13
        self.assertEqual(bedrock.usage(raw)["total_tokens"], 63)
        self.assertEqual(bedrock.usage(raw)["provider_total_tokens"], 13)
        for invalid in (-1, True, 2.3, "30"):
            raw["usage"]["cacheReadInputTokens"] = invalid
            self.assertIsNone(bedrock.usage(raw))

    def test_unsupported_provider_content_keeps_known_usage_and_never_executes(self):
        directory, summary, record = self.execute(lambda *_: response({"toolAddition": {"name": "run_shell"}}))
        self.assertEqual(summary["termination"], "infrastructure_error")
        self.assertEqual(summary["tool_calls"], 0)
        self.assertEqual(record["metrics"]["input_tokens"], 60)
        self.assertTrue((directory / 'api_calls/001.response.json').is_file())

    def test_size_limit_and_untrusted_endpoint_block_before_network(self):
        with patch.dict(bedrock.os.environ, {"MOCK_BEDROCK_KEY": "mock-key"}, clear=True):
            transport = bedrock.BedrockTransport("MOCK_BEDROCK_KEY", "us-east-1", "mock")
        with patch.object(bedrock, '_read') as read:
            with self.assertRaises(bedrock.BedrockError):
                transport({'text': 'x' * bedrock.MAX_REQUEST_BYTES}, 3)
            read.assert_not_called()
        for region in ('us-east-1.evil.example', 'https://evil.example', '../us-east-1'):
            with self.assertRaises(ValueError):
                bedrock.endpoint(region, 'mock')
        url = bedrock.endpoint('us-east-1', 'https://evil.example/model')
        self.assertTrue(url.startswith('https://bedrock-runtime.us-east-1.amazonaws.com/model/https%3A%2F%2F'))

    def test_http_reader_disables_redirects_and_enforces_response_limits(self):
        from unittest.mock import MagicMock
        from urllib.request import Request
        request = Request(bedrock.endpoint('us-east-1', 'mock'))
        for url, length in [('https://evil.example', '0'), (request.full_url, str(bedrock.MAX_RESPONSE_BYTES + 1))]:
            opened = MagicMock()
            opened.geturl.return_value = url
            opened.status = 200
            opened.headers = {'Content-Length': length}
            opener = MagicMock()
            opener.open.return_value.__enter__.return_value = opened
            with patch.object(bedrock, 'build_opener', return_value=opener) as factory:
                with self.assertRaises(bedrock.BedrockError):
                    bedrock._read(request, 3)
                self.assertIsInstance(factory.call_args.args[0], bedrock._NoRedirect)
                opened.read1.assert_not_called()

    def test_reasoning_continuation_and_cache_checkpoints_preserve_native_blocks(self):
        session = bedrock.ConverseSession("تعليمات", "حدود", "طلب", [], "5m")
        reasoning = {"reasoningContent": {"reasoningText": {"text": "mocked provider text", "signature": "mock-signature"}}}
        for n in range(1, 9):
            normalized = session.receive(response(reasoning, call("read_document", {}, n), stop="tool_use"))
            self.assertEqual(normalized["output"][0], {"type": "reasoning"})
            session.observe(f"mock-call-{n}", {"lines": []}, ["رسالة فعلية"] if n == 1 else [])
            request = session.request(64)
            self.assertEqual(request["messages"][-2]["content"][0], reasoning)
            self.assertEqual(json.dumps(request).count('"cachePoint"'), 4)
        self.assertNotIn("cachePoint", json.dumps(session.messages))

    def test_native_transport_uses_fixed_origin_and_redacts_errors(self):
        with patch.dict(bedrock.os.environ, {"MOCK_BEDROCK_KEY": "mock-secret-not-a-real-credential"}, clear=True):
            transport = bedrock.BedrockTransport("MOCK_BEDROCK_KEY", "us-east-1", "us.anthropic.mock")
        with patch.object(bedrock, "_read", return_value=bedrock.encode(response({"text": "ok"}))) as read:
            result = transport({"messages": []}, 3)
        request = read.call_args.args[0]
        self.assertEqual(request.full_url, "https://bedrock-runtime.us-east-1.amazonaws.com/model/us.anthropic.mock/converse")
        self.assertEqual(request.get_header("Authorization"), "Bearer mock-secret-not-a-real-credential")
        self.assertEqual(result["stopReason"], "end_turn")
        error = HTTPError(transport.endpoint, 403, "private error text", {"x-amzn-errortype": "AccessDeniedException"}, BytesIO(b"private error body"))
        with patch.object(bedrock, "_read", side_effect=error) as read:
            directory, summary, _ = self.execute(transport)
        self.assertEqual(read.call_count, 1)
        self.assertEqual(summary["termination"], "infrastructure_error")
        evidence = "".join(p.read_text() for p in directory.glob('*.json'))
        self.assertIn("AccessDeniedException", evidence)
        for secret in ("mock-secret-not-a-real-credential", "private error text", "private error body"):
            self.assertNotIn(secret, evidence)

    def test_credential_free_validation_and_no_injected_live_transport(self):
        with patch.object(bedrock.os.environ, 'get', side_effect=AssertionError("No credentials should be read")):
            for kwargs in ({"provider": "unknown"}, {"provider": "bedrock", "region": "attacker.example"},
                           {"provider": "bedrock", "region": "us-east-1", "reasoning_effort": "high"},
                           {"provider": "openai", "prompt_cache": "5m"}):
                with self.assertRaises(ValueError):
                    runner.run(model="mock", transport=lambda *_: {}, **kwargs)
        with self.assertRaisesRegex(ValueError, "Do not label"):
            runner.run(model="mock", provider="bedrock", region="us-east-1", live=True, transport=lambda *_: {})
        with self.assertRaisesRegex(ValueError, "requires explicit"):
            runner.run(model="mock", provider="bedrock", region="us-east-1")


if __name__ == '__main__':
    unittest.main()
