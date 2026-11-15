"""Exercise real provider SDKs against a local HTTP fixture, with no paid calls."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import threading
import unittest
from unittest.mock import patch

from runtime.adapters import InspectTransport, ModelAgent, attach_agent_usage
from runtime.packs import builtin_registry


class LocalProviderTests(unittest.TestCase):
    def setUp(self):
        self.requests = []
        self.failure = False
        self.cached = False
        parent = self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass
            def do_POST(self):
                payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                parent.requests.append((self.path, payload))
                action = json.dumps({"type": "final", "content": "رد عربي لاختبار الاتصال المحلي فقط"}, ensure_ascii=False)
                if parent.failure:
                    self.send_response(503)
                    response = {"error": {"message": "PRIVATE-PROVIDER-ERROR-DO-NOT-LOG", "type": "server_error"}}
                elif self.path.endswith("messages"):
                    self.send_response(200)
                    response = {"id": "msg_local_test", "type": "message", "role": "assistant", "model": "local-fixture",
                                "content": [{"type": "text", "text": action}], "stop_reason": "end_turn", "stop_sequence": None,
                                "usage": {"input_tokens": 20, "output_tokens": 8}}
                else:
                    self.send_response(200)
                    response = {"id": "local_test", "object": "chat.completion", "created": 1, "model": "local-fixture",
                                "choices": [{"index": 0, "message": {"role": "assistant", "content": action}, "finish_reason": "stop"}],
                                "usage": {"prompt_tokens": 20, "completion_tokens": 8, "total_tokens": 28}}
                    if parent.cached:
                        response["usage"]["prompt_tokens_details"] = {"cached_tokens": 12}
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

    def run_provider(self, provider):
        pack = builtin_registry().get("education")
        task = pack.tasks()[0]
        task["evaluation"]["private_canary"] = "SECRET-GOLD-NOT-PUBLIC"
        base = f"http://127.0.0.1:{self.server.server_port}"
        if provider == "vllm":
            base += "/v1"
        with patch.dict(os.environ, {"VLLM_API_KEY": "local-test-key", "ANTHROPIC_API_KEY": "local-test-key"}):
            agent = ModelAgent(InspectTransport(provider + "/local-fixture", base_url=base,
                                               generation={"timeout": 3, "max_tokens": 100}))
            try:
                record = pack.run(task, agent)
                attach_agent_usage(record, agent)
            finally:
                agent.close()
        return record

    def test_local_vllm_compatible_server_and_reported_usage(self):
        record = self.run_provider("vllm")
        self.assertEqual(record["termination"], "final")
        self.assertEqual(record["metrics"]["total_tokens"], 28)
        self.assertEqual(len(self.requests), 1)
        self.assertTrue(self.requests[0][0].endswith("chat/completions"))
        self.assertNotIn("SECRET-GOLD-NOT-PUBLIC", json.dumps(self.requests))
        evidence = record["agent"]["inference_calls"][0]
        self.assertEqual(evidence["provider_receipt"]["capture_level"], "inspect_provider_call")
        self.assertEqual(evidence["provider_receipt"]["request"]["messages"], self.requests[0][1]["messages"])
        self.assertEqual(evidence["provider_receipt"]["request"]["max_tokens"], self.requests[0][1]["max_tokens"])
        self.assertNotIn("local-test-key", json.dumps(evidence))

    def test_hosted_anthropic_adapter_against_local_http_fixture(self):
        record = self.run_provider("anthropic")
        self.assertEqual(record["termination"], "final")
        self.assertEqual(record["metrics"]["input_tokens"], 20)
        self.assertEqual(record["metrics"]["output_tokens"], 8)
        self.assertEqual(len(self.requests), 1)
        self.assertTrue(self.requests[0][0].endswith("messages"))

    def test_cached_provider_input_is_not_undercounted(self):
        self.cached = True
        record = self.run_provider("vllm")
        self.assertEqual(record["metrics"]["input_tokens"], 20)
        self.assertEqual(record["metrics"]["total_tokens"], 28)
        call = record["agent"]["inference_calls"][0]
        self.assertEqual(call["input_tokens_uncached"], 8)
        self.assertEqual(call["input_tokens_cache_read"], 12)

    def test_provider_outage_is_unscored_infrastructure_without_hidden_retry_or_body_leak(self):
        self.failure = True
        record = self.run_provider("vllm")
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(len(self.requests), 1)
        self.assertIsNone(record["metrics"]["total_tokens"])
        self.assertEqual(record["agent"]["inference_calls"][0]["http_status"], 503)
        self.assertNotIn("PRIVATE-PROVIDER-ERROR-DO-NOT-LOG", json.dumps(record))


if __name__ == "__main__":
    unittest.main()
