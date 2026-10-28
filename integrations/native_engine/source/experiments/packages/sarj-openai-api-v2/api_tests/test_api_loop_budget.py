"""Offline boundary checks: budget stops must not masquerade as model calls."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "snapshot"))
from runtime.runner import load_scripted_trial
from api_budget import BudgetLedger, request_envelope
from api_protocol import build_payload, phase_aware_messages
from api_loop import run_api_loop, public_case
from combined_protocol import build_initial_messages
from api_transport import post_response


class Clock:
    def __init__(self):
        self.value = 0.0
    def __call__(self):
        return self.value


class LoopBudgetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.clock = Clock()
        self.trial = load_scripted_trial("ISL-TA-001-ar", monotonic=self.clock)
        self.calls = 0
        network = patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("No live API in tests"))
        network.start()
        self.addCleanup(network.stop)

    def fake_reader(self, folder):
        def read(request, timeout):
            self.calls += 1
            (folder / "request.json").write_bytes(request.data)
            body = {"id": "resp_offline", "model": "gpt-6.1-sol", "status": "completed",
                    "usage": {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120,
                              "input_tokens_details": {"cached_tokens": 0},
                              "output_tokens_details": {"reasoning_tokens": 0}},
                    "output": [{"type": "message", "role": "assistant", "status": "completed", "content": [
                        {"type": "output_text", "text": json.dumps(
                            {"type": "assistant_message", "content": "أ" * 500}, ensure_ascii=False)}]}]}
            raw = json.dumps(body, ensure_ascii=False).encode()
            (folder / "response.raw.json").write_bytes(raw)
            return raw
        return read

    def run_loop(self, ledger, reader_factory=None):
        def post(payload, folder, endpoint, timeout):
            return post_response(payload, folder, "sk-offline", ledger, timeout,
                                 reader_factory=reader_factory or self.fake_reader)
        with redirect_stdout(io.StringIO()):
            result = run_api_loop(self.trial, self.root / "run", model="gpt-6.1-sol", post=post)
        record = json.loads((self.root / "run/record.json").read_text())
        return result, record

    def test_less_than_one_second_remaining_is_unscored_with_no_reservation(self):
        self.clock.value = self.trial.task["protocol"]["limits"]["max_wall_seconds"] - .5
        ledger = BudgetLedger(self.root / "budget.json")
        summary, record = self.run_loop(ledger)
        self.assertEqual(summary["termination"]["status"], "insufficient_request_time")
        self.assertEqual(summary["model_calls"], 0)
        self.assertEqual(summary["adapter_request_attempts"], 0)
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "not_measured")
        self.assertFalse(record["evaluation_eligible"])
        self.assertEqual(ledger.summary()["requests_reserved"], 0)
        self.assertFalse(ledger.halted)
        self.assertEqual(self.calls, 0)

    def test_budget_denial_is_not_recorded_as_paid_inference(self):
        ledger = BudgetLedger(self.root / "budget.json", .000001)
        summary, record = self.run_loop(ledger)
        self.assertEqual(summary["termination"]["status"], "api_budget_stop")
        self.assertEqual(summary["model_calls"], 0)
        self.assertEqual(summary["model_responses_with_usage"], 0)
        self.assertEqual(summary["adapter_request_attempts"], 1)
        self.assertEqual(summary["agent_usage"]["calls"], 0)
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "not_measured")
        self.assertFalse(record["agent_inference"][0]["request_attempted"])
        self.assertFalse(record["evaluation_eligible"])
        self.assertTrue(ledger.halted)
        self.assertEqual(self.calls, 0)

    def test_later_budget_denial_keeps_complete_usage_for_only_actual_request(self):
        initial = build_payload(phase_aware_messages(build_initial_messages(public_case(self.trial))), "gpt-6.1-sol")
        maximum = request_envelope("gpt-6.1-sol", initial)["reserved_micro_usd"] / 1000000
        ledger = BudgetLedger(self.root / "budget.json", maximum)
        summary, record = self.run_loop(ledger)
        self.assertEqual(summary["termination"]["status"], "api_budget_stop")
        self.assertEqual(summary["model_calls"], 1)
        self.assertEqual(summary["adapter_request_attempts"], 2)
        self.assertEqual(summary["model_responses_with_usage"], 1)
        self.assertEqual(summary["agent_usage"]["calls"], 1)
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "complete")
        self.assertEqual(summary["agent_usage"]["total_tokens"], 120)
        self.assertTrue(record["agent_inference"][0]["request_attempted"])
        self.assertFalse(record["agent_inference"][1]["request_attempted"])
        self.assertFalse(record["evaluation_eligible"])
        self.assertEqual(self.calls, 1)

    def test_unresolved_sent_request_is_counted_but_usage_stays_unknown(self):
        def failing_factory(folder):
            def read(request, timeout):
                self.calls += 1
                (folder / "request.json").write_bytes(request.data)
                (folder / "response.raw.json").write_bytes(b"")
                raise TimeoutError("offline timeout")
            return read
        ledger = BudgetLedger(self.root / "budget.json")
        summary, record = self.run_loop(ledger, failing_factory)
        self.assertEqual(summary["model_calls"], 1)
        self.assertEqual(summary["model_responses_with_usage"], 0)
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "partial")
        self.assertIsNone(summary["agent_usage"]["total_tokens"])
        self.assertEqual(summary["agent_usage"]["known_total_tokens"], 0)
        self.assertFalse(record["evaluation_eligible"])
        self.assertTrue(ledger.halted)
        self.assertGreater(ledger.summary()["pending_reserved_usd"], 0)
        self.assertEqual(self.calls, 1)


if __name__ == "__main__":
    unittest.main()
