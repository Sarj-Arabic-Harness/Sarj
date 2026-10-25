from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api_budget import (BudgetLedger, BudgetExceeded, BudgetUncertain,
                        FRAMING_TOKEN_ALLOWANCE, encode_payload, request_envelope)


def payload(model="gpt-6-luna", **changes):
    value = {"model": model, "store": False, "service_tier": "default",
             "input": "مرحبا", "max_output_tokens": 8192,
             "reasoning": {"effort": "low"}}
    value.update(changes)
    return value


def response(model="gpt-6-luna", input_tokens=1000, output_tokens=100,
             cached=200, reasoning=50, **changes):
    value = {"id": "resp_offline", "model": model, "status": "completed",
             "service_tier": "default", "usage": {
                 "input_tokens": input_tokens, "output_tokens": output_tokens,
                 "total_tokens": input_tokens + output_tokens,
                 "input_tokens_details": {"cached_tokens": cached},
                 "output_tokens_details": {"reasoning_tokens": reasoning}}}
    value.update(changes)
    return value


class BudgetTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.path = Path(self.temporary.name) / "budget.json"
        self.ledger = BudgetLedger(self.path)

    def reserve(self, model="gpt-6-luna", **changes):
        return self.ledger.reserve(model, payload(model, **changes), "agent:step-001")

    def test_utf8_reservation_uses_conservative_input_rate_and_output_cap(self):
        data = payload()
        envelope = request_envelope("gpt-6-luna", data)
        bound = len(encode_payload(data)) + FRAMING_TOKEN_ALLOWANCE
        self.assertEqual(envelope["input_token_upper_estimate"], bound)
        self.assertEqual(envelope["input_bound_rate_per_million"], "0.25")
        self.assertEqual(envelope["reserved_micro_usd"], (bound + 3) // 4 + 4096)

    def test_all_model_rates_and_reasoning_not_double_billed(self):
        expected = {"gpt-6-luna": (300, 132), "gpt-6.1-sol": (6000, 2620),
                    "gpt-5.4-mini-2026-03-17": (1200, 1065)}
        for model, (bound, standard) in expected.items():
            with self.subTest(model=model):
                ticket = self.reserve(model)
                result = self.ledger.settle(ticket, response(model))
                self.assertEqual(result["accounted_micro_usd"], bound)
                self.assertEqual(result["estimated_standard_micro_usd"], standard)
                self.assertEqual(result["usage"]["reasoning_tokens"], 50)
                self.assertEqual(result["usage"]["output_tokens"], 100)

    def test_estimates_and_role_breakdown_are_separate(self):
        self.ledger.settle(self.reserve(), response())
        mini = "gpt-5.4-mini-2026-03-17"
        ticket = self.ledger.reserve(mini, payload(mini), "interpreter:turn-001")
        self.ledger.settle(ticket, response(mini))
        summary = self.ledger.summary()
        self.assertEqual(summary["roles"]["agent"]["requests_reserved"], 1)
        self.assertEqual(summary["roles"]["interpreter"]["requests_reserved"], 1)
        self.assertEqual(summary["conservative_accounted_usd"], .0015)
        self.assertTrue(summary["estimate_complete"])
        self.assertEqual(summary["pending_reserved_usd"], 0)

    def test_budget_exhaustion_is_persisted_and_does_not_reserve(self):
        tiny = BudgetLedger(self.path.parent / "tiny.json", limit_usd="0.000001")
        with self.assertRaises(BudgetExceeded):
            tiny.reserve("gpt-6-luna", payload(), "agent:one")
        self.assertTrue(tiny.halted)
        self.assertEqual(tiny.summary()["halt_reason"], "budget_exhausted")
        self.assertEqual(tiny.summary()["requests_reserved"], 0)
        with self.assertRaises(BudgetUncertain):
            tiny.reserve("gpt-6-luna", payload(), "agent:two")

    def test_large_input_bound_halts_without_paid_request(self):
        with self.assertRaises(BudgetExceeded):
            self.reserve(input="x" * 200000)
        self.assertTrue(self.ledger.halted)
        self.assertEqual(self.ledger.summary()["requests_reserved"], 0)

    def test_unknown_cost_retains_full_reservation_and_blocks_followups(self):
        ticket = self.reserve()
        reserved = self.ledger.summary()["conservative_accounted_usd"]
        self.ledger.mark_uncertain(ticket, "transport_outcome_unknown")
        self.assertTrue(self.ledger.halted)
        self.assertEqual(self.ledger.summary()["conservative_accounted_usd"], reserved)
        self.assertEqual(self.ledger.summary()["pending_reserved_usd"], reserved)
        self.assertIsNone(self.ledger.summary()["estimated_standard_usd"])
        with self.assertRaises(BudgetUncertain):
            self.reserve()

    def test_reopening_pending_ledger_halts_instead_of_resetting(self):
        self.reserve()
        prior = self.ledger.summary()["conservative_accounted_usd"]
        reopened = BudgetLedger(self.path)
        self.assertTrue(reopened.halted)
        self.assertEqual(reopened.summary()["conservative_accounted_usd"], prior)

    def test_settled_ledger_reopens_without_reset_or_budget_change(self):
        self.ledger.settle(self.reserve(), response())
        reopened = BudgetLedger(self.path)
        self.assertFalse(reopened.halted)
        self.assertEqual(reopened.summary()["requests_settled"], 1)
        with self.assertRaises(ValueError):
            BudgetLedger(self.path, limit_usd=10)

    def test_a_second_unsettled_request_cannot_be_reserved(self):
        self.reserve()
        with self.assertRaises(BudgetUncertain):
            self.reserve()
        self.assertEqual(self.ledger.summary()["requests_reserved"], 1)

    def test_double_settlement_does_not_double_charge(self):
        ticket = self.reserve()
        self.ledger.settle(ticket, response())
        with self.assertRaises(BudgetUncertain):
            self.ledger.settle(ticket, response())
        self.assertEqual(self.ledger.summary()["conservative_accounted_usd"], .0003)

    def test_missing_cache_and_reasoning_details_keep_known_cost_but_unknown_details(self):
        result = response()
        result["usage"].pop("input_tokens_details")
        result["usage"].pop("output_tokens_details")
        settled = self.ledger.settle(self.reserve(), result)
        self.assertEqual(settled["accounted_micro_usd"], 300)
        self.assertIsNone(settled["usage"]["cached_input_tokens"])
        self.assertIsNone(settled["usage"]["reasoning_tokens"])
        self.assertIsNone(settled["estimated_standard_cost_usd"])
        self.assertFalse(self.ledger.halted)
        summary = self.ledger.summary()
        self.assertFalse(summary["estimate_complete"])
        self.assertIsNone(summary["estimated_standard_usd"])
        self.assertEqual(summary["known_standard_estimate_usd"], 0)

    def test_incomplete_generation_still_settles_known_usage(self):
        self.ledger.settle(self.reserve(), response(status="incomplete"))
        self.assertEqual(self.ledger.summary()["requests_settled"], 1)
        self.assertFalse(self.ledger.halted)

    def test_invalid_usage_or_model_halts_without_zero_charge(self):
        invalid = []
        for key, value in (("input_tokens", -1), ("output_tokens", True),
                           ("total_tokens", 0), ("input_tokens", 1000000)):
            item = response()
            item["usage"][key] = value
            invalid.append(item)
        for key, value in (("usage", None), ("model", "other-model"),
                           ("model", "gpt-6-luna-2026-10-01"),
                           ("status", "failed"), ("service_tier", "priority")):
            invalid.append(response(**{key: value}))
        item = response()
        item["usage"]["input_tokens_details"]["cached_tokens"] = 1001
        invalid.append(item)
        item = response()
        item["usage"]["output_tokens_details"]["reasoning_tokens"] = 101
        invalid.append(item)
        invalid.append(response(output_tokens=8193))
        for index, item in enumerate(invalid):
            with self.subTest(index=index):
                ledger = BudgetLedger(self.path.parent / f"invalid-{index}.json")
                ticket = ledger.reserve("gpt-6-luna", payload(), "agent:one")
                before = ledger.summary()["conservative_accounted_usd"]
                with self.assertRaises(BudgetUncertain):
                    ledger.settle(ticket, item)
                self.assertTrue(ledger.halted)
                self.assertEqual(ledger.summary()["conservative_accounted_usd"], before)

    def test_unpriced_settings_rejected_before_reservation(self):
        variants = [{"model": "gpt-unknown"}, {"service_tier": "flex"}, {"service_tier": None},
                    {"store": True}, {"stream": True}, {"previous_response_id": "x"},
                    {"conversation": "x"}, {"tools": [{"type": "web_search"}]},
                    {"reasoning": {"mode": "pro"}}, {"max_output_tokens": True},
                    {"max_output_tokens": 0}, {"prompt_cache_retention": "forever"},
                    {"prompt": {"id": "stored-prompt"}},
                    {"input": [{"type": "input_image", "image_url": "https://example.com/image.png"}]},
                    {"input": [{"type": "item_reference", "id": "stored-history"}]}]
        for change in variants:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.ledger.reserve("gpt-6-luna", payload(**change), "agent:one")
        self.assertEqual(self.ledger.summary()["requests_reserved"], 0)

    def test_positive_finite_microdollar_budget_required(self):
        for index, value in enumerate([0, -1, "NaN", "Infinity", "bad", None, .0000001]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                BudgetLedger(self.path.parent / f"bad-{index}.json", value)

    def test_corrupt_ledger_fails_closed(self):
        for text in ("[]", "{bad", "{}", '{"schema_version":"wrong"}'):
            self.path.write_text(text)
            with self.assertRaises(BudgetUncertain):
                BudgetLedger(self.path)

    def test_ledger_contains_no_prompt_or_response_body_and_sanitizes_reason(self):
        ticket = self.reserve(input="SECRET_PRIVATE_PROMPT")
        self.ledger.mark_uncertain(ticket, "SECRET_PROVIDER_ERROR")
        saved = self.path.read_text()
        self.assertNotIn("SECRET_PRIVATE_PROMPT", saved)
        self.assertNotIn("SECRET_PROVIDER_ERROR", saved)
        self.assertIn("unresolved_api_outcome", saved)


if __name__ == "__main__":
    unittest.main()
