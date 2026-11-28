import json
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from unittest import TestCase
from unittest.mock import Mock, patch

from evaluation.offline_judge import ENDPOINTS, make_messages, request_verdict


class JudgeTransportIsolationTests(TestCase):
    def test_overlapping_calls_keep_transports_and_credentials_separate(self):
        packet = {"checks": {"delivery": {"rule": "Was a response delivered?"}},
                  "quality": {}, "evidence": {"observation": {"delivered": True}}}
        verdict = {"checks": {"delivery": {"verdict": "pass", "reason": "Delivery recorded.",
                                           "evidence_ids": ["observation"]}}, "quality": {}}
        barrier = Barrier(2)

        def complete(provider):
            connection = Mock()
            body = {"choices": [{"finish_reason": "stop",
                                 "message": {"role": "assistant", "content": json.dumps(verdict)}}]}
            connection.getresponse.return_value = Mock(status=200, read=lambda: json.dumps(body).encode())

            def connect(host, *, timeout):
                self.assertEqual((host, timeout), (ENDPOINTS[provider][0], 8))
                barrier.wait(timeout=5)
                return connection

            result = request_verdict(packet, model="fixture", api_key=f"{provider}-test-key",
                                     provider=provider, timeout=8, connection_factory=connect)
            self.assertEqual(result, verdict)
            args, kwargs = connection.request.call_args
            self.assertEqual(args, ("POST", ENDPOINTS[provider][1]))
            self.assertEqual(kwargs["headers"]["Authorization"], f"Bearer {provider}-test-key")
            self.assertEqual(json.loads(kwargs["body"])["messages"], make_messages(packet))
            connection.close.assert_called_once()

        with patch("evaluation.offline_judge.http.client.HTTPSConnection") as default:
            with ThreadPoolExecutor(max_workers=2) as workers:
                list(workers.map(complete, ENDPOINTS))
            default.assert_not_called()
