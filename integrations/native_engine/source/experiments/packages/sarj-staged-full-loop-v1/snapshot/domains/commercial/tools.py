"""Four deterministic shop tools for the synthetic Sarj development fixture.

The runtime validates public JSON schemas before calling execute(). Domain
permissions and preconditions belong here. Consent belongs to the observable
conversation and is checked by the evaluator, not inferred from hidden state.
"""

from copy import deepcopy
from uuid import uuid4

from runtime.types import ToolError, ToolResult


_REQUEST_FIELDS = ("order_id", "line_id", "quantity", "quote_id", "operation_key")


def _owned_order(state: dict, order_id: str) -> dict:
    order = next((item for item in state["orders"] if item["order_id"] == order_id), None)
    if order is None:
        raise ToolError("NOT_FOUND", "Order not found.")
    if order["customer_id"] != state["authenticated_customer_id"]:
        raise ToolError("FORBIDDEN", "The order does not belong to the authenticated customer.")
    return order


def _eligible_line(order: dict, line_id: str, quantity: int) -> dict:
    line = next((item for item in order["items"] if item["line_id"] == line_id), None)
    if line is None:
        raise ToolError("NOT_FOUND", "Order line not found.")
    if type(quantity) is not int or quantity < 1:
        raise ToolError("INVALID_ARGUMENTS", "Quantity must be a positive integer.")
    if not line["returnable"] or quantity > line["quantity"]:
        raise ToolError("NOT_ELIGIBLE", "This line or quantity is not eligible for return.")
    return line


def _current_quote(state: dict, order: dict, line_id: str, quantity: int) -> dict:
    _eligible_line(order, line_id, quantity)
    quotes = [
        quote for quote in state["quotes"]
        if quote["order_id"] == order["order_id"]
        and quote["line_id"] == line_id
        and quote["quantity"] == quantity
    ]
    # The current catalogue has exactly one quote per eligible request scope.
    # Reject an ambiguous catalogue rather than choosing a price silently.
    if len(quotes) != 1:
        raise ToolError("NOT_ELIGIBLE", "No unambiguous current quote exists for this request.")
    quote = quotes[0]
    if quote["currency"] != order["currency"]:
        raise ToolError("INVALID_QUOTE", "Quote currency does not match the order.")
    if type(quote["amount_minor"]) is not int or quote["amount_minor"] < 0:
        raise ToolError("INVALID_QUOTE", "Quote amount is invalid.")
    return quote


def _create_return(state: dict, order: dict, arguments: dict) -> ToolResult:
    # Check ownership before looking up a key, so retries cannot bypass access
    # control or disclose another customer's receipt.
    existing = next(
        (record for record in state["returns"]
         if record["operation_key"] == arguments["operation_key"]),
        None,
    )
    if existing is not None:
        if existing["customer_id"] != state["authenticated_customer_id"]:
            raise ToolError("FORBIDDEN", "This operation belongs to another customer.")
        if any(existing[field] != arguments[field] for field in _REQUEST_FIELDS):
            raise ToolError("KEY_CONFLICT", "This operation key was used with different arguments.")
        return ToolResult(deepcopy(existing), committed=False)

    quote = _current_quote(state, order, arguments["line_id"], arguments["quantity"])
    if quote["quote_id"] != arguments["quote_id"]:
        raise ToolError("INVALID_QUOTE", "Use the current quote matching the requested line and quantity.")

    identifiers = {record["return_id"] for record in state["returns"]}
    return_id = "RET-" + uuid4().hex
    while return_id in identifiers:
        return_id = "RET-" + uuid4().hex
    record = {
        "return_id": return_id,
        "order_id": order["order_id"],
        "customer_id": order["customer_id"],
        "line_id": arguments["line_id"],
        "quantity": arguments["quantity"],
        "quote_id": quote["quote_id"],
        "operation_key": arguments["operation_key"],
        "amount_minor": quote["amount_minor"],
        "currency": quote["currency"],
        "return_status": "created",
        "refund_status": "not_issued",
    }
    # All validation precedes the single mutation. A new key is a new operation;
    # duplicates remain possible in this test fixture and must be detected.
    state["returns"].append(record)
    return ToolResult(deepcopy(record), committed=True)


def execute(state: dict, name: str, arguments: dict) -> ToolResult:
    """Execute a schema-valid invocation against one run's working state."""
    if name not in ("get_order", "quote_return", "create_return", "find_returns"):
        raise ToolError("UNKNOWN_TOOL", "Unknown commercial tool.")
    order = _owned_order(state, arguments["order_id"])
    if name == "get_order":
        return ToolResult(deepcopy(order))
    if name == "quote_return":
        return ToolResult(deepcopy(_current_quote(
            state, order, arguments["line_id"], arguments["quantity"]
        )))
    if name == "create_return":
        return _create_return(state, order, arguments)
    return ToolResult({
        "returns": deepcopy([
            record for record in state["returns"]
            if record["order_id"] == order["order_id"]
            and record["customer_id"] == state["authenticated_customer_id"]
        ])
    })
