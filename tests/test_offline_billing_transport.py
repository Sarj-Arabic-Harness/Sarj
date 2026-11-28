import http.client
import json
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import Mock, patch

from evaluation import offline_judge
from evaluation.offline_billing_transport import (
    BillingExhausted, TemporaryProviderError, checked_judge_connection,
)


class BillingTransportTests(unittest.TestCase):
    def test_concurrent_provider_errors_keep_distinct_requests_and_retry_decisions(self):
        routes = {
            "openrouter.ai": ("openrouter", "rate_limit_exceeded", "7"),
            "api.openai.com": ("openai", "insufficient_quota", None),
        }
        barrier = threading.Barrier(len(routes), timeout=5)
        connections = {}
        for host, (_, code, delay) in routes.items():
            response = Mock(status=429)
            response.getheader.return_value = delay
            response.read.return_value = json.dumps(
                {"error": {"code": code, "message": "private test payload"}}
            ).encode()
            conn = Mock()
            conn.getresponse.return_value = response
            conn.request.side_effect = lambda *args, **kwargs: barrier.wait()
            connections[host] = conn

        def submit(provider):
            return offline_judge.request_verdict(
                {"checks": {}, "quality": {}, "evidence": {}}, provider=provider,
                model="fixture", api_key="test-token", connection_factory=checked_judge_connection,
            )

        with patch.object(http.client, "HTTPSConnection", side_effect=lambda host, **_: connections[host]):
            with ThreadPoolExecutor(max_workers=len(routes)) as pool:
                router = pool.submit(submit, "openrouter")
                direct = pool.submit(submit, "openai")
                with self.assertRaises(TemporaryProviderError) as limited:
                    router.result()
                with self.assertRaises(BillingExhausted) as exhausted:
                    direct.result()
        self.assertEqual(limited.exception.retry_after, 7)
        self.assertNotIn("private test payload", str(limited.exception) + str(exhausted.exception))
        for conn in connections.values():
            conn.close.assert_called_once()
            conn.request.assert_called_once()
        router_args = connections["openrouter.ai"].request.call_args
        direct_args = connections["api.openai.com"].request.call_args
        self.assertEqual(router_args.args, ("POST", "/api/v1/chat/completions"))
        self.assertEqual(direct_args.args, ("POST", "/v1/chat/completions"))
        self.assertEqual(json.loads(router_args.kwargs["body"])["provider"]["data_collection"], "deny")
        self.assertFalse(json.loads(direct_args.kwargs["body"])["store"])

    def test_rejects_unregistered_host_before_connecting(self):
        with patch.object(http.client, "HTTPSConnection") as connect:
            with self.assertRaisesRegex(ValueError, "^Unknown judge provider endpoint$"):
                checked_judge_connection("invalid.example", timeout=10)
            connect.assert_not_called()
