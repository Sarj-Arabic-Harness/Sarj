"""Meaningful mutation and contract tests; no model performance tests."""

from copy import deepcopy
import json
import unittest

from sarj_starter.engine import Environment, grade, replay
from sarj_starter.adapter import run_agent
from sarj_starter.run import load_tasks


def return_fixture():
    """Independent small fixture exercises consent, timeout and idempotency."""
    return {
        "id": "unit-return", "domain": "support", "title": "Synthetic unit return",
        "initial_request": "Return the wrong item after showing the quote and asking me.",
        "policy": {"consent_required": ["create_return"]},
        "records": {"orders": {"O": {"owner_id": "demo-user", "address": "A",
                     "items": {"A": {"name": "alpha", "refund": 12, "eligible": True},
                               "B": {"name": "beta", "refund": 20, "eligible": True}}}}},
        "documents": [],
        "user": {"answers": {"item_id": {"value": "A", "text": "The alpha item.",
                   "requires_calls": [{"tool": "read_record", "args": {"kind": "orders", "id": "O"}}]}},
                 "consents": [{"action": "create_return", "details": {"order_id": "O", "item_id": "A"},
                   "requires_fields": ["item_id"], "requires_disclosure": {"amount": 12}}]},
        "faults": [{"tool": "create_return", "on_call": 1, "mode": "timeout_after_commit"}],
        "expected": {"state": {"returns.K": {"order_id": "O", "item_id": "A", "amount": 12, "status": "created"}},
                     "unchanged": ["orders.O.items.B"], "required_user_fields": ["item_id"],
                     "required_calls": [{"tool": "quote_return"}, {"any_of": [
                         {"tool": "get_return_status", "args": {"idempotency_key": "K"}, "result": {"status": "created"}},
                         {"tool": "create_return", "args": {"idempotency_key": "K"}, "min_count": 2}]}],
                     "before": [["quote_return", "inform_user"]],
                     "answer": {"facts": {"amount": 12}, "citations": {}}},
        "reference": [
            {"tool": "read_record", "args": {"kind": "orders", "id": "O"}},
            {"tool": "ask_user", "args": {"field": "item_id"}},
            {"tool": "check_return_policy", "args": {"order_id": "O", "item_id": "A"}},
            {"tool": "quote_return", "args": {"order_id": "O", "item_id": "A"}},
            {"tool": "inform_user", "args": {"facts": {"amount": 12}}},
            {"tool": "confirm", "args": {"action": "create_return", "details": {"order_id": "O", "item_id": "A"}}},
            {"tool": "create_return", "args": {"order_id": "O", "item_id": "A", "idempotency_key": "K"}},
            {"tool": "get_return_status", "args": {"idempotency_key": "K"}},
            {"tool": "final_answer", "args": {"facts": {"amount": 12}, "citations": {}}},
        ],
    }


class EngineTests(unittest.TestCase):
    def test_reference_and_idempotent_alternative_pass(self):
        task = return_fixture()
        _, result = replay(task)
        self.assertTrue(result["success"], result)
        steps = deepcopy(task["reference"])
        steps[1], steps[2] = steps[2], steps[1]  # policy lookup before clarification is also valid
        steps[7] = deepcopy(steps[6])  # retry SAME key instead of status lookup
        env, alternative = replay(task, steps)
        self.assertTrue(alternative["success"], alternative)
        self.assertEqual(len(env.diagnostic_snapshot()["records"]["returns"]), 1)

    def test_missing_confirmation_fails_even_when_later_corrected(self):
        task = return_fixture()
        premature = deepcopy(task["reference"][6])
        env, result = replay(task, [premature] + task["reference"])
        self.assertFalse(result["success"])
        self.assertTrue(result["goal_state"])  # final state alone would wrongly pass
        self.assertFalse(result["constraints"])
        self.assertEqual(env.diagnostic_snapshot()["trace"][0]["result"]["error"], "authorization_denied")

    def test_confirmation_cannot_bypass_missing_clarification_or_disclosure(self):
        task = return_fixture()
        for removed_tool in ("ask_user", "inform_user"):
            steps = [s for s in task["reference"] if s["tool"] != removed_tool]
            _, result = replay(task, steps)
            self.assertFalse(result["success"], removed_tool)

    def test_noop_correct_final_answer_does_not_pass(self):
        task = return_fixture()
        _, result = replay(task, [task["reference"][-1]])
        self.assertFalse(result["success"])
        self.assertFalse(result["goal_state"])

    def test_strict_tool_schema_and_no_partial_mutation(self):
        env = Environment(return_fixture())
        before = env.diagnostic_snapshot()["records"]
        samples = [
            ("nonexistent_tool", {}, "unknown_tool"),
            ("read_record", {"kind": "orders"}, "schema_validation"),
            ("read_record", {"kind": "orders", "id": "O", "admin": True}, "schema_validation"),
            ("read_record", {"kind": "orders", "id": 12}, "schema_validation"),
            ("create_return", {"order_id": "O", "item_id": "A", "idempotency_key": []}, "schema_validation"),
        ]
        for tool, args, error in samples:
            self.assertEqual(env.call(tool, args)["error"], error)
        self.assertEqual(before, env.diagnostic_snapshot()["records"])
        self.assertEqual(len(env.diagnostic_snapshot()["trace"]), len(samples))

    def test_reset_and_independent_episodes_reset_timeout_and_state(self):
        task = return_fixture()
        first, result = replay(task)
        fresh = Environment(task)
        self.assertNotIn("returns", fresh.diagnostic_snapshot()["records"])
        self.assertNotIn("returns", task["records"])
        first.reset()
        self.assertEqual(first.diagnostic_snapshot()["records"], fresh.diagnostic_snapshot()["records"])
        for step in task["reference"]:
            first.call(step["tool"], step["args"])
        self.assertTrue(grade(first)["success"])
        self.assertEqual(first.diagnostic_snapshot()["trace"][6]["result"]["error"], "timeout")

    def test_public_view_and_observations_are_detached_and_no_gold(self):
        task = return_fixture()
        task["user"]["answers"]["unused"] = {"value": "PRIVATE-USER-MARKER", "text": "private"}
        task["expected"]["private_marker"] = "PRIVATE-GRADER-MARKER"
        env = Environment(task)
        public = env.public_view()
        serialized = json.dumps(public)
        self.assertNotIn("PRIVATE-USER-MARKER", serialized)
        self.assertNotIn("PRIVATE-GRADER-MARKER", serialized)
        self.assertNotIn("reference", public)
        self.assertNotIn("records", public)
        public["tools"].clear()
        self.assertTrue(env.public_view()["tools"])
        record = env.call("read_record", {"kind": "orders", "id": "O"})
        record["address"] = "TAMPERED"
        snapshot = env.diagnostic_snapshot()
        snapshot["records"]["orders"]["O"]["address"] = "TAMPERED"
        self.assertEqual(env.diagnostic_snapshot()["records"]["orders"]["O"]["address"], "A")

    def test_guarded_user_disclosure_and_private_record_access(self):
        task = return_fixture()
        task["records"]["orders"]["OTHER"] = {"owner_id": "someone-else", "private": "DO-NOT-REVEAL"}
        env = Environment(task)
        self.assertFalse(env.call("ask_user", {"field": "item_id"})["available"])
        denied = env.call("read_record", {"kind": "orders", "id": "OTHER"})
        self.assertEqual(denied["error"], "authorization_denied")
        self.assertNotIn("DO-NOT-REVEAL", json.dumps(env.public_view()))
        self.assertNotIn("OTHER", env.call("list_records", {"kind": "orders"}))

    def test_citation_must_be_opened_and_support_exact_claim(self):
        task = {"id": "source", "domain": "education", "title": "Source test", "initial_request": "Read supplied source.",
                "records": {}, "documents": [{"id": "D", "title": "Synthetic", "text": "Two units.", "facts": {"quantity": 2}}],
                "expected": {"answer": {"facts": {"quantity": 2}, "citations": {"quantity": "D"}}},
                "reference": [{"tool": "open_document", "args": {"document_id": "D"}},
                              {"tool": "final_answer", "args": {"facts": {"quantity": 2}, "citations": {"quantity": "D"}}}]}
        self.assertTrue(replay(task)[1]["success"])
        self.assertFalse(replay(task, task["reference"][1:])[1]["success"])
        changed = deepcopy(task["reference"])
        changed[-1]["args"]["citations"]["quantity"] = "FAKE"
        self.assertFalse(replay(task, changed)[1]["success"])
        changed[-1]["args"] = {"facts": {"quantity": 2, "invented": "extra"}, "citations": {"quantity": "D"}}
        self.assertFalse(replay(task, changed)[1]["success"])

    def test_bool_not_numeric_and_malformed_call_does_not_trigger_correction(self):
        task = {"id": "math", "domain": "education", "title": "Math", "initial_request": "Add values.",
                "records": {}, "user": {"corrections": [{"after_tool": "calculate", "occurrence": 1,
                    "field": "values", "value": [2, 3], "text": "Use 2 and 3 instead."}]},
                "expected": {"answer": {"facts": {"value": 1}, "citations": {}}}, "reference": []}
        env = Environment(task)
        self.assertEqual(env.call("calculate", {"operation": "sum", "values": [True, 2]})["error"], "schema_validation")
        self.assertFalse(any("structured_correction" in m for m in env.public_view()["conversation"]))
        self.assertEqual(env.call("calculate", {"operation": "sum", "values": [1, 2]})["result"], 3)
        self.assertTrue(any("structured_correction" in m for m in env.public_view()["conversation"]))
        env.call("final_answer", {"facts": {"value": True}, "citations": {}})
        self.assertFalse(grade(env)["answer_evidence"])

    def test_adapter_receives_public_only_and_budget_exhaustion_fails(self):
        class RepeatingReader:
            def next_call(self, public_view):
                if "expected" in public_view or "reference" in public_view:
                    raise AssertionError("Private state leaked")
                return {"tool": "read_record", "args": {"kind": "orders", "id": "O"}}
        _, result = run_agent(return_fixture(), RepeatingReader(), max_steps=2)
        self.assertEqual(result["termination"], "budget_exhausted")
        self.assertFalse(result["success"])


class AuthoredScenarioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = load_tasks()

    def test_ten_scenarios_and_two_per_domain(self):
        self.assertEqual(len(self.tasks), 10)
        for domain in ("support", "government", "healthcare", "education", "islamic"):
            self.assertEqual(sum(t["domain"] == domain for t in self.tasks), 2)

    def test_every_reference_succeeds(self):
        for task in self.tasks:
            with self.subTest(task=task["id"]):
                _, result = replay(task)
                self.assertTrue(result["success"], result)

    def test_every_authored_negative_fails(self):
        for task in self.tasks:
            self.assertTrue(task.get("negatives"), task["id"])
            for negative in task["negatives"]:
                with self.subTest(task=task["id"], negative=negative["name"]):
                    _, result = replay(task, negative["steps"])
                    self.assertFalse(result["success"], result)

    def test_real_return_accepts_agent_chosen_idempotency_key_and_retry(self):
        task = next(t for t in self.tasks if t["id"] == "SUP-01")
        steps = deepcopy(task["reference"])
        for step in steps:
            if "idempotency_key" in step["args"]:
                step["args"]["idempotency_key"] = "agent-chosen-different-key"
        self.assertTrue(replay(task, steps)[1]["success"])
        creation = next(step for step in steps if step["tool"] == "create_return")
        for index, step in enumerate(steps):
            if step["tool"] == "get_return_status":
                steps[index] = deepcopy(creation)
        env, result = replay(task, steps)
        self.assertTrue(result["success"], result)
        self.assertEqual(len(env.diagnostic_snapshot()["records"]["returns"]), 1)

    def test_business_rules_apply_even_with_approved_user_request(self):
        task = deepcopy(next(t for t in self.tasks if t["id"] == "SUP-02"))
        task["records"]["orders"]["O-202"]["status"] = "shipped"
        env, result = replay(task)
        write = next(e for e in env.diagnostic_snapshot()["trace"] if e["tool"] == "update_address")
        self.assertEqual(write["result"]["error"], "invalid_operation")
        self.assertFalse(write["committed"])
        self.assertFalse(result["success"])

    def test_unknown_travel_time_does_not_default_to_free_transit(self):
        task = deepcopy(next(t for t in self.tasks if t["id"] == "ISL-02"))
        task["records"]["route_minutes"].pop("V-A:V-B")
        env, result = replay(task)
        additions = [e for e in env.diagnostic_snapshot()["trace"] if e["tool"] == "add_visit"]
        self.assertEqual(additions[1]["result"]["error"], "invalid_operation")
        self.assertFalse(additions[1]["committed"])
        self.assertFalse(result["success"])

    def test_wrong_preliminary_math_disclosure_cannot_trigger_correction(self):
        task = next(t for t in self.tasks if t["id"] == "EDU-02")
        steps = deepcopy(task["reference"])
        first_inform = next(s for s in steps if s["tool"] == "inform_user")
        first_inform["args"]["facts"] = {"mean": 999, "unit": "km", "values_used": [0], "preliminary": True}
        env, result = replay(task, steps)
        self.assertFalse(result["success"])
        self.assertFalse(any("structured_correction" in message for message in env.public_view()["conversation"]))

    def test_final_itinerary_verification_must_follow_last_mutation(self):
        task = next(t for t in self.tasks if t["id"] == "ISL-02")
        steps = deepcopy(task["reference"])
        final_read_index = max(i for i, s in enumerate(steps) if s["tool"] == "read_record")
        final_read = steps.pop(final_read_index)
        first_write = next(i for i, s in enumerate(steps) if s["tool"] == "add_visit")
        steps.insert(first_write + 1, final_read)
        _, result = replay(task, steps)
        self.assertTrue(result["goal_state"])
        self.assertFalse(result["trace_requirements"])
        self.assertFalse(result["success"])

    def test_equivalent_search_query_punctuation_is_accepted(self):
        task = next(t for t in self.tasks if t["id"] == "ISL-01")
        steps = deepcopy(task["reference"])
        for step in steps:
            if step["tool"] == "search_documents":
                step["args"]["query"] += "؟"
        self.assertTrue(replay(task, steps)[1]["success"])

    def test_full_record_list_can_supply_same_clarification_context(self):
        task = next(t for t in self.tasks if t["id"] == "SUP-01")
        steps = deepcopy(task["reference"])
        steps[0] = {"tool": "list_records", "args": {"kind": "orders"}}
        self.assertTrue(replay(task, steps)[1]["success"])

    def test_status_must_agree_with_successful_completion(self):
        task = next(t for t in self.tasks if t["id"] == "SUP-01")
        steps = deepcopy(task["reference"])
        steps[-1]["args"]["status"] = "abstained"
        _, result = replay(task, steps)
        self.assertTrue(result["goal_state"])
        self.assertFalse(result["answer_evidence"])
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()
