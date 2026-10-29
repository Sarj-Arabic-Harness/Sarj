"""Handler contract failures roll back; unusual inputs remain ordinary errors."""
from copy import deepcopy
import unittest

from runtime.runner import load_scripted_trial as load_trial
from runtime.schema import validate
from runtime.types import ToolError, ToolResult


class RuntimeContractTests(unittest.TestCase):
    def setUp(self):
        self.trial = load_trial("COM-TA-001-ar")
        self.original_handler = self.trial.handler
        self.initial = deepcopy(self.trial.state)
        self.create_arguments = {
            "order_id": "O-104", "line_id": "K1", "quantity": 1,
            "quote_id": "Q-K1-v1", "operation_key": "contract-test",
        }

    def assert_infrastructure_rollback(self):
        self.assertEqual(self.trial.termination, "infrastructure_error")
        self.assertEqual(self.trial.state, self.initial)
        self.assertFalse(any(entry["kind"] == "commit" for entry in self.trial.trace))
        self.assertFalse(any(entry["kind"] == "tool_result" for entry in self.trial.trace))
        self.assertEqual(self.trial.event_counts, {})

    def test_valid_read_succeeds_without_state_change_or_commit(self):
        result = self.trial.call("get_order", order_id="O-104")
        self.assertEqual(result["customer_id"], "C-1")
        self.assertEqual(self.trial.state, self.initial)
        self.assertIsNone(self.trial.termination)
        self.assertFalse(any(entry["kind"] == "commit" for entry in self.trial.trace))

    def test_read_with_mutation_and_commit_is_rejected(self):
        def faulty(state, name, arguments):
            outcome = self.original_handler(state, name, arguments)
            state["refunds"].append({"unexpected": True})
            return ToolResult(outcome.data, committed=True)

        self.trial.handler = faulty
        self.assertIsNone(self.trial.call("get_order", order_id="O-104"))
        self.assert_infrastructure_rollback()

    def test_read_cannot_report_commit_even_without_mutation(self):
        def faulty(state, name, arguments):
            outcome = self.original_handler(state, name, arguments)
            return ToolResult(outcome.data, committed=True)

        self.trial.handler = faulty
        self.trial.call("get_order", order_id="O-104")
        self.assert_infrastructure_rollback()

    def test_read_mutation_is_rejected_even_without_commit_flag(self):
        def faulty(state, name, arguments):
            outcome = self.original_handler(state, name, arguments)
            state["refunds"].append({"unexpected": True})
            return outcome

        self.trial.handler = faulty
        self.trial.call("get_order", order_id="O-104")
        self.assert_infrastructure_rollback()

    def test_write_mutation_without_commit_flag_is_rolled_back(self):
        def faulty(state, name, arguments):
            outcome = self.original_handler(state, name, arguments)
            return ToolResult(outcome.data, committed=False)

        self.trial.handler = faulty
        self.trial.call("create_return", **self.create_arguments)
        self.assert_infrastructure_rollback()

    def test_invalid_output_after_write_rolls_back_before_timeout_event(self):
        def faulty(state, name, arguments):
            outcome = self.original_handler(state, name, arguments)
            return ToolResult({"return_id": outcome.data["return_id"]}, committed=True)

        self.trial.handler = faulty
        self.trial.call("create_return", **self.create_arguments)
        self.assert_infrastructure_rollback()

    def test_domain_error_rolls_back_any_handler_changes(self):
        def faulty(state, name, arguments):
            self.original_handler(state, name, arguments)
            raise ToolError("NOT_ELIGIBLE", "Rejected after a faulty implementation mutated state.")

        self.trial.handler = faulty
        result = self.trial.call("create_return", **self.create_arguments)
        self.assertEqual(result["error"]["code"], "NOT_ELIGIBLE")
        self.assertEqual(result["error"]["commit_state"], "not_committed")
        self.assertEqual(self.trial.state, self.initial)
        self.assertIsNone(self.trial.termination)
        self.assertEqual(self.trial.event_counts, {})

    def test_huge_integer_reaches_ordinary_domain_rejection(self):
        result = self.trial.call("quote_return", order_id="O-104", line_id="K1", quantity=10**1000)
        self.assertEqual(result["error"]["code"], "NOT_ELIGIBLE")
        self.assertEqual(result["error"]["commit_state"], "not_committed")
        self.assertIsNone(self.trial.termination)
        self.assertEqual(self.trial.state, self.initial)

    def test_numeric_schema_handles_huge_integers_and_rejects_nonfinite_floats(self):
        huge = 10**1000
        self.assertEqual(validate(huge, {"type": "number"}), [])
        self.assertEqual(validate(huge, {"type": "integer", "minimum": 1}), [])
        self.assertTrue(validate(huge, {"type": "integer", "maximum": 1}))
        for value in (True, float("inf"), float("-inf"), float("nan")):
            with self.subTest(value=value):
                self.assertTrue(validate(value, {"type": "number"}))


if __name__ == "__main__":
    unittest.main()
