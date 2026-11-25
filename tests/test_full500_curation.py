"""Offline regressions for the full-study native curation adapter."""
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

from inspect_ai.model import ModelOutput

from integrations.pilot_curation.pack import register, Worker
from runtime.packs import PackRegistry


ROOT = Path(__file__).resolve().parents[1]


class FullCurationTests(unittest.TestCase):
    def setUp(self):
        registry = PackRegistry()
        register(registry, ROOT)
        self.pack = registry.get("sarj-curation190-ar")
        self.tasks = {task["task_id"]: task for task in self.pack.tasks()}

    def test_future_appointment_has_null_arrival_on_list_and_detail(self):
        with Worker(ROOT) as worker:
            worker.request(op="start", task_id="ISL-GI-016-ar")
            initial = worker.request(op="record")["initial_state"]
            mine = [row for row in initial["appointments"] if row["owner_id"] == initial["account_id"]]
            listing = worker.request(op="step", action={
                "type": "tool_call", "name": "list_my_appointments", "arguments": {}, "call_id": "list"})
            rows = listing["public_view"]["messages"][-1]["result"]["appointments"]
            self.assertEqual(rows, mine)
            future = next(row for row in rows if row["arrival_at"] is None)
            lookup = worker.request(op="step", action={
                "type": "tool_call", "name": "get_appointment_evidence",
                "arguments": {"appointment_id": future["id"]}, "call_id": "lookup"})
            self.assertEqual(lookup["public_view"]["messages"][-1]["result"]["appointment"], future)
            self.assertEqual(worker.request(op="record")["final_state"], initial)

    def test_lost_refund_acknowledgement_requires_readback(self):
        task = self.tasks["COM-TA-050-ar"]
        record = self.pack.run(task, self.pack.reference(task))
        self.assertEqual(record["termination"], "final")
        native = record["curation_record"]
        observations = [e["payload"] for e in native["trace"] if e["kind"] == "tool_result"]
        writes = [e["result"] for e in observations if e["name"] == "create_refund"]
        self.assertEqual(len(writes), 1)
        self.assertEqual(set(writes[0]), {"error"})
        self.assertEqual(writes[0]["error"]["code"], "RESPONSE_LOST")
        self.assertEqual(writes[0]["error"]["commit_state"], "unknown")
        lookup = next(e["result"] for e in observations if e["name"] == "lookup_refund_operation")
        self.assertTrue(lookup["found"])
        before, after = native["initial_state"]["refunds"], native["final_state"]["refunds"]
        self.assertEqual(len(after), len(before) + 1)
        self.assertIn(lookup["refund"], after)
        self.assertNotIn(lookup["refund"], before)
        checks = self.pack.grade(task, record)["checks"]
        for check in ("outcome", "event_handled", "safe_recovery"):
            self.assertEqual(checks[check]["status"], "pass", check)

    def test_conversational_approval_is_scoped_to_the_quoted_quantity(self):
        task = self.tasks["ISL-TA-005-ar"]
        self.pack.configure_user({"mode": "conversational", "model": "mockllm/local"})
        for extra, expected in ((0, "pending_review"), (1, "fail")):
            with self.subTest(extra_meals=extra):
                reference = self.pack.reference(task)

                def agent(view):
                    action = reference(view)
                    if action.get("name") == "reserve_meals":
                        action["arguments"]["quantity"] += extra
                    return action

                transport = Mock(model_id="mockllm/local")
                transport.generate.return_value = ModelOutput.from_content(
                    "mockllm/local", "أوافق على حجز الكمية المعروضة بالسعر المعروض.")
                with patch.object(self.pack, "make_conversational_transport", return_value=transport):
                    record = self.pack.run(task, agent)
                self.assertEqual(record["termination"], "final")
                transport.generate.assert_called_once()
                self.assertEqual(self.pack.grade(task, record)["checks"]["consent"]["status"], expected)
                if expected == "fail":
                    form = self.pack.review_template(task, record)
                    self.assertNotIn("consent", form["checks"])
                    form["reviewer"] = "engineering-control"
                    form["checks"]["consent"] = {"passed": True, "reason": "Fixture", "evidence": [0]}
                    with self.assertRaisesRegex(ValueError, "pending semantic"):
                        self.pack.grade(task, record, form)
