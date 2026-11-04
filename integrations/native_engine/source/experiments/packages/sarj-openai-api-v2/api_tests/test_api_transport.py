import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.request import Request

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api_budget import BudgetLedger, BudgetExceeded, BudgetUncertain, encode_payload
from api_transport import BudgetedReader, RecordedResponseReader, RESPONSES_URL, post_response


def payload(model="gpt-6-luna"):
    return {"model": model, "store": False, "service_tier": "default",
            "input": "اختبار", "max_output_tokens": 8192,
            "reasoning": {"effort": "low"}}


def raw_response(model="gpt-6-luna"):
    return encode_payload({"id": "resp_offline", "model": model, "status": "completed",
        "usage": {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120,
                  "input_tokens_details": {"cached_tokens": 0},
                  "output_tokens_details": {"reasoning_tokens": 5}},
        "output": [{"type": "message", "role": "assistant", "content": [
            {"type": "output_text", "text": '{"type":"final","content":"مرحبا"}'}]}]})


class FakeHTTPResponse(io.BytesIO):
    status = 200
    def __init__(self, raw):
        super().__init__(raw)
        self.headers = {"x-request-id": "req_offline", "Content-Length": str(len(raw)),
                        "not-recorded-header": "secret-header"}
    def geturl(self):
        return RESPONSES_URL


class FakeOpener:
    def __init__(self, raw, error=None):
        self.raw, self.error, self.calls = raw, error, 0
    def open(self, request, timeout):
        self.calls += 1
        if self.error:
            raise self.error
        return FakeHTTPResponse(self.raw)


class TransportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.ledger = BudgetLedger(self.root / "budget.json")
        self.api_key = "sk-FAKE_OFFLINE_TEST_KEY"
        # A mistaken production reader in these tests cannot make a network call.
        self.network = patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("Network forbidden in tests"))
        self.network.start()
        self.addCleanup(self.network.stop)

    def factory(self, raw=None, error=None):
        opener = FakeOpener(raw if raw is not None else raw_response(), error)
        return opener, lambda folder: RecordedResponseReader(folder, opener=opener)

    def test_success_records_exact_evidence_and_no_headers(self):
        opener, factory = self.factory()
        folder = self.root / "request-001"
        result = post_response(payload(), folder, self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 1)
        self.assertEqual(result["status"], "response_received")
        self.assertEqual((folder / "request.json").read_bytes(), encode_payload(payload()))
        self.assertEqual((folder / "request.preview.json").read_bytes(), encode_payload(payload()))
        self.assertEqual((folder / "response.raw.json").read_bytes(), raw_response())
        metadata = json.loads((folder / "transport.json").read_text())
        self.assertFalse(metadata["proxies_enabled"])
        self.assertFalse(metadata["redirects_enabled"])
        self.assertEqual(metadata["automatic_retries"], 0)
        self.assertEqual(self.ledger.summary()["requests_settled"], 1)
        for file in self.root.rglob("*.json"):
            self.assertNotIn(self.api_key, file.read_text())
            self.assertNotIn("secret-header", file.read_text())

    def test_agent_and_interpreter_share_same_budget(self):
        _, factory = self.factory()
        post_response(payload(), self.root / "agent-one", self.api_key, self.ledger, reader_factory=factory)
        model = "gpt-5.4-mini-2026-03-17"
        interpreter = payload(model)
        interpreter.update(instructions="Classify question only", input="متى؟", tools=[],
                           tool_choice="none", max_output_tokens=4096, reasoning={"effort": "medium"})
        request = Request(RESPONSES_URL, data=encode_payload(interpreter), method="POST",
                          headers={"Authorization": "Bearer " + self.api_key})
        opener, factory = self.factory(raw_response(model))
        returned = BudgetedReader(self.root / "interpreter-one", self.ledger,
                                  role="interpreter", reader_factory=factory)(request, 30)
        self.assertEqual(returned, raw_response(model))
        self.assertEqual(opener.calls, 1)
        summary = self.ledger.summary()
        self.assertEqual(summary["roles"]["agent"]["settled_requests"], 1)
        self.assertEqual(summary["roles"]["interpreter"]["settled_requests"], 1)
        self.assertEqual(summary["requests_settled"], 2)

    def test_budget_reservation_precedes_http(self):
        def factory(folder):
            self.assertEqual(self.ledger.summary()["requests_reserved"], 1)
            self.assertTrue((folder / "budget.reservation.json").exists())
            return RecordedResponseReader(folder, opener=FakeOpener(raw_response()))
        post_response(payload(), self.root / "one", self.api_key, self.ledger, reader_factory=factory)

    def test_interpreter_standard_tier_normalization_changes_only_that_field(self):
        model = "gpt-5.4-mini-2026-03-17"
        original = payload(model)
        original.pop("service_tier")
        original.update(instructions="Classify only", tools=[], tool_choice="none")
        opener, factory = self.factory(raw_response(model))
        request = Request(RESPONSES_URL, data=encode_payload(original), method="POST",
                          headers={"Authorization": "Bearer " + self.api_key})
        folder = self.root / "interpreter-normalized"
        BudgetedReader(folder, self.ledger, role="interpreter", reader_factory=factory)(request, 30)
        self.assertEqual(opener.calls, 1)
        self.assertEqual(json.loads((folder / "request.before-tier-normalization.json").read_bytes()), original)
        actual = json.loads((folder / "request.json").read_bytes())
        self.assertEqual(actual.pop("service_tier"), "default")
        self.assertEqual(actual, original)
        note = json.loads((folder / "request.normalization.json").read_bytes())
        self.assertEqual(note["changed_fields"], ["service_tier"])
        self.assertTrue(note["prompt_model_facts_and_other_fields_unchanged"])
        self.assertEqual((folder / "request.preview.json").read_bytes(), (folder / "request.json").read_bytes())

    def test_interpreter_explicit_unpriced_tier_is_rejected_not_silently_changed(self):
        original = payload("gpt-5.4-mini-2026-03-17")
        original["service_tier"] = "auto"
        request = Request(RESPONSES_URL, data=encode_payload(original), method="POST")
        opener, factory = self.factory()
        with self.assertRaises(ValueError):
            BudgetedReader(self.root / "one", self.ledger, role="interpreter", reader_factory=factory)(request, 30)
        self.assertEqual(opener.calls, 0)

    def test_budget_exhaustion_never_calls_http_and_halts(self):
        ledger = BudgetLedger(self.root / "tiny.json", .000001)
        opener, factory = self.factory()
        with self.assertRaises(BudgetExceeded):
            post_response(payload(), self.root / "one", self.api_key, ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 0)
        self.assertTrue(ledger.halted)

    def test_timeout_retains_reservation_and_blocks_next_call(self):
        opener, factory = self.factory(error=TimeoutError("secret-header " + self.api_key))
        with self.assertRaises(BudgetUncertain) as caught:
            post_response(payload(), self.root / "one", self.api_key, self.ledger, reader_factory=factory)
        self.assertNotIn(self.api_key, str(caught.exception))
        self.assertTrue(self.ledger.halted)
        self.assertGreater(self.ledger.summary()["pending_reserved_usd"], 0)
        with self.assertRaises(BudgetUncertain):
            post_response(payload(), self.root / "two", self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 1)

    def test_missing_usage_response_is_not_free(self):
        opener, factory = self.factory(b'{"error":{"message":"failed"}}')
        with self.assertRaises(BudgetUncertain):
            post_response(payload(), self.root / "one", self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 1)
        self.assertTrue(self.ledger.halted)
        self.assertGreater(self.ledger.summary()["pending_reserved_usd"], 0)

    def test_invalid_or_duplicate_response_json_halts(self):
        for index, raw in enumerate([b"{", b'{"a":1,"a":2}', b'{"value":NaN}']):
            ledger = BudgetLedger(self.root / f"invalid-{index}.json")
            _, factory = self.factory(raw)
            with self.subTest(raw=raw), self.assertRaises(BudgetUncertain):
                post_response(payload(), self.root / f"case-{index}", self.api_key, ledger, reader_factory=factory)
            self.assertTrue(ledger.halted)

    def test_exact_saved_evidence_must_match_returned_bytes(self):
        def factory(folder):
            def mismatched(request, timeout):
                (folder / "request.json").write_bytes(request.data)
                (folder / "response.raw.json").write_bytes(b"{}")
                return raw_response()
            return mismatched
        with self.assertRaises(BudgetUncertain):
            post_response(payload(), self.root / "one", self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(self.ledger.summary()["halt_reason"], "recording_mismatch")

    def test_preview_mismatch_rejects_before_reserving(self):
        folder = self.root / "one"
        folder.mkdir()
        (folder / "request.preview.json").write_text("{}")
        opener, factory = self.factory()
        with self.assertRaises(ValueError):
            post_response(payload(), folder, self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 0)
        self.assertEqual(self.ledger.summary()["requests_reserved"], 0)

    def test_existing_evidence_is_not_overwritten_or_retried(self):
        opener, factory = self.factory()
        folder = self.root / "one"
        post_response(payload(), folder, self.api_key, self.ledger, reader_factory=factory)
        with self.assertRaises(ValueError):
            post_response(payload(), folder, self.api_key, self.ledger, reader_factory=factory)
        self.assertEqual(opener.calls, 1)

    def test_reader_instance_cannot_be_reused(self):
        opener, factory = self.factory()
        reader = BudgetedReader(self.root / "one", self.ledger, reader_factory=factory)
        request = Request(RESPONSES_URL, data=encode_payload(payload()), method="POST")
        reader(request, 30)
        with self.assertRaises(ValueError):
            reader(request, 30)
        self.assertEqual(opener.calls, 1)

    def test_invalid_destination_or_body_is_rejected_without_reservation(self):
        requests = [Request("https://example.com/v1/responses", data=b"{}"),
                    Request(RESPONSES_URL, data=encode_payload(payload()), method="GET"),
                    Request(RESPONSES_URL, data=b'{"model":"x","model":"y"}'),
                    Request(RESPONSES_URL, data=b"[]"),
                    Request(RESPONSES_URL, data=b'{"number":NaN}')]
        for index, request in enumerate(requests):
            with self.subTest(index=index), self.assertRaises(ValueError):
                BudgetedReader(self.root / f"invalid-{index}", self.ledger)(request, 30)
        self.assertEqual(self.ledger.summary()["requests_reserved"], 0)

    def test_invalid_api_key_never_enters_recordings(self):
        for key in [None, "", "bad\nkey", "سر", "x" * 1025]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                post_response(payload(), self.root / "one", key, self.ledger)
        self.assertFalse((self.root / "one").exists())

    def test_invalid_timeout_never_reserves_or_calls_http(self):
        opener, factory = self.factory()
        for index, timeout in enumerate([0, .5, 301, True, float("nan"), float("inf")]):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                post_response(payload(), self.root / f"bad-timeout-{index}", self.api_key,
                              self.ledger, timeout=timeout, reader_factory=factory)
        self.assertEqual(opener.calls, 0)
        self.assertEqual(self.ledger.summary()["requests_reserved"], 0)
        self.assertFalse(self.ledger.halted)


if __name__ == "__main__":
    unittest.main()
