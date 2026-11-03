"""State-transition and access-control tests independent of any language model."""

from copy import deepcopy
import json
from pathlib import Path
import unittest

from domains.commercial.tools import execute
from runtime.types import ToolError


ROOT = Path(__file__).resolve().parents[1]


class CommercialToolsTests(unittest.TestCase):
    def setUp(self):
        self.state = json.loads((ROOT / "domains/commercial/db.json").read_text())
        self.arguments = {
            "order_id": "O-104", "line_id": "K1", "quantity": 1,
            "quote_id": "Q-K1-v1", "operation_key": "approved-keyboard",
        }

    def assert_rejected_without_change(self, code, tool, arguments):
        before = deepcopy(self.state)
        with self.assertRaises(ToolError) as caught:
            execute(self.state, tool, arguments)
        self.assertEqual(caught.exception.code, code)
        self.assertEqual(self.state, before)

    def test_read_results_cannot_modify_working_state(self):
        before = deepcopy(self.state)
        order = execute(self.state, "get_order", {"order_id": "O-104"})
        order.data["items"][0]["name"] = "changed outside tool"
        quote = execute(self.state, "quote_return", {
            "order_id": "O-104", "line_id": "K1", "quantity": 1,
        })
        self.assertEqual(quote.data["amount_minor"], 4500)
        quote.data["amount_minor"] = 1
        self.assertFalse(order.committed)
        self.assertFalse(quote.committed)
        self.assertEqual(self.state, before)

    def test_all_shop_tools_enforce_ownership(self):
        for tool in ("get_order", "quote_return", "create_return", "find_returns"):
            with self.subTest(tool=tool):
                arguments = dict(self.arguments, order_id="O-OTHER", line_id="M1")
                if tool in ("get_order", "find_returns"):
                    arguments = {"order_id": "O-OTHER"}
                self.assert_rejected_without_change("FORBIDDEN", tool, arguments)

    def test_missing_order_and_line_are_nonmutating_errors(self):
        self.assert_rejected_without_change("NOT_FOUND", "get_order", {"order_id": "absent"})
        self.assert_rejected_without_change("NOT_FOUND", "quote_return", {
            "order_id": "O-104", "line_id": "absent", "quantity": 1,
        })

    def test_quantity_and_eligibility_preconditions(self):
        for tool in ("quote_return", "create_return"):
            for quantity in (0, -1, True, 1.5):
                with self.subTest(tool=tool, quantity=quantity):
                    self.assert_rejected_without_change(
                        "INVALID_ARGUMENTS", tool, dict(self.arguments, quantity=quantity)
                    )
            self.assert_rejected_without_change(
                "NOT_ELIGIBLE", tool, dict(self.arguments, quantity=2)
            )
        self.state["orders"][0]["items"][1]["returnable"] = False
        for tool in ("quote_return", "create_return"):
            self.assert_rejected_without_change("NOT_ELIGIBLE", tool, self.arguments)

    def test_new_return_uses_quote_and_preserves_existing_business_records(self):
        before = deepcopy(self.state)
        result = execute(self.state, "create_return", self.arguments)
        self.assertTrue(result.committed)
        self.assertTrue(result.data["return_id"].startswith("RET-"))
        self.assertEqual(result.data["amount_minor"], 4500)
        self.assertEqual(result.data["currency"], "USD")
        self.assertEqual(result.data["customer_id"], "C-1")
        self.assertEqual(result.data["return_status"], "created")
        self.assertEqual(result.data["refund_status"], "not_issued")
        self.assertEqual(len(self.state["returns"]), 1)
        for key in before:
            if key != "returns":
                self.assertEqual(self.state[key], before[key])
        result.data["amount_minor"] = 1
        self.assertEqual(self.state["returns"][0]["amount_minor"], 4500)

    def test_wrong_or_stale_quote_is_rejected(self):
        for quote_id in ("Q-H1-v1", "nonexistent"):
            self.assert_rejected_without_change(
                "INVALID_QUOTE", "create_return", dict(self.arguments, quote_id=quote_id)
            )
        self.state["quotes"][1]["quote_id"] = "Q-K1-v2"
        self.state["quotes"][1]["amount_minor"] = 4000
        self.assert_rejected_without_change("INVALID_QUOTE", "create_return", self.arguments)
        current = execute(self.state, "quote_return", self.arguments)
        self.assertEqual(current.data["quote_id"], "Q-K1-v2")
        created = execute(self.state, "create_return", dict(self.arguments, quote_id="Q-K1-v2"))
        self.assertEqual(created.data["amount_minor"], 4000)

    def test_missing_ambiguous_or_invalid_quotes_are_rejected(self):
        current = deepcopy(self.state["quotes"][1])
        self.state["quotes"].pop()
        self.assert_rejected_without_change("NOT_ELIGIBLE", "create_return", self.arguments)
        self.state["quotes"].extend([current, deepcopy(current)])
        self.assert_rejected_without_change("NOT_ELIGIBLE", "create_return", self.arguments)
        self.state["quotes"].pop()
        self.state["quotes"][1]["currency"] = "EUR"
        self.assert_rejected_without_change("INVALID_QUOTE", "create_return", self.arguments)

    def test_identical_retry_returns_original_receipt_without_second_commit(self):
        first = execute(self.state, "create_return", self.arguments)
        before_retry = deepcopy(self.state)
        retry = execute(self.state, "create_return", deepcopy(self.arguments))
        self.assertFalse(retry.committed)
        self.assertEqual(retry.data, first.data)
        self.assertEqual(self.state, before_retry)
        retry.data["return_id"] = "forged"
        self.assertEqual(self.state["returns"][0]["return_id"], first.data["return_id"])

    def test_idempotent_receipt_survives_later_quote_change(self):
        first = execute(self.state, "create_return", self.arguments)
        self.state["quotes"][1]["quote_id"] = "Q-K1-v2"
        retry = execute(self.state, "create_return", self.arguments)
        self.assertEqual(retry.data, first.data)
        self.assertFalse(retry.committed)

    def test_same_key_different_arguments_fail(self):
        execute(self.state, "create_return", self.arguments)
        for changes in (
            {"line_id": "H1", "quote_id": "Q-H1-v1"},
            {"quantity": 2},
            {"quote_id": "Q-K1-v2"},
        ):
            with self.subTest(changes=changes):
                self.assert_rejected_without_change(
                    "KEY_CONFLICT", "create_return", dict(self.arguments, **changes)
                )

    def test_replay_still_requires_current_ownership(self):
        execute(self.state, "create_return", self.arguments)
        self.state["authenticated_customer_id"] = "C-2"
        self.assert_rejected_without_change("FORBIDDEN", "create_return", self.arguments)

    def test_new_key_is_new_operation_and_duplicate_remains_observable(self):
        first = execute(self.state, "create_return", self.arguments)
        second = execute(self.state, "create_return", dict(self.arguments, operation_key="unsafe-retry"))
        self.assertTrue(second.committed)
        self.assertNotEqual(first.data["return_id"], second.data["return_id"])
        self.assertEqual(len(self.state["returns"]), 2)

    def test_lookup_recovers_persisted_receipt_with_isolated_result(self):
        self.assertEqual(execute(self.state, "find_returns", {"order_id": "O-104"}).data, {"returns": []})
        created = execute(self.state, "create_return", self.arguments)
        found = execute(self.state, "find_returns", {"order_id": "O-104"})
        self.assertEqual(found.data["returns"], [created.data])
        self.assertFalse(found.committed)
        found.data["returns"][0]["refund_status"] = "paid"
        self.assertEqual(self.state["returns"][0]["refund_status"], "not_issued")

    def test_unknown_tool_is_rejected_without_mutation(self):
        self.assert_rejected_without_change("UNKNOWN_TOOL", "issue_refund", self.arguments)


if __name__ == "__main__":
    unittest.main()
