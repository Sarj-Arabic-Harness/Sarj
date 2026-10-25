"""Read-only synthetic sponsorship inquiry operations."""
from domains.islamic.scenarios._support import validate, output, read_guide, owned
from runtime.types import ToolError

def execute(state, name, arguments):
    if name == "read_sponsorship_guide":
        validate(arguments, ()); return read_guide(state)
    if name == "list_my_sponsorship_requests":
        validate(arguments, ())
        return output({"requests": [{"request_id":r["request_id"], "status":r["status"]} for r in state["requests"] if r["account_id"] == state["authenticated_account_id"]]})
    if name == "get_sponsorship_request":
        validate(arguments, ("request_id",))
        return output(owned(state, "requests", "request_id", arguments["request_id"]))
    raise ToolError("UNKNOWN_TOOL", "Tool not offered by this scenario.")
