"""Synthetic local request operations; no network or real shrine API."""
from domains.islamic.scenarios._support import validate, output, read_guide, owned, replay
from runtime.types import ToolError

def execute(state, name, arguments):
    if name == "read_registration_guide":
        validate(arguments, ()); return read_guide(state)
    if name == "list_my_registrations":
        validate(arguments, ())
        return output({"registrations": [r for r in state["registrations"] if r["account_id"] == state["authenticated_account_id"]]})
    if name == "get_registration":
        validate(arguments, ("registration_id",))
        return output(owned(state, "registrations", "registration_id", arguments["registration_id"]))
    if name == "register_proxy_ziyara":
        validate(arguments, ("full_name", "email", "operation_key"))
        if len(arguments["full_name"].split()) != 3 or len(arguments["full_name"]) > 100:
            raise ToolError("INVALID_ARGUMENTS", "Supply a three-part name of at most 100 characters.")
        email = arguments["email"]
        if email is not None and ("@" not in email or email.startswith("@") or email.endswith("@")):
            raise ToolError("INVALID_ARGUMENTS", "Email must be null or an email address.")
        body = {"full_name": arguments["full_name"], "email": email}
        old = replay(state, "registrations", arguments["operation_key"], body)
        if old is not None: return output(old)
        used = {r["registration_id"] for r in state["registrations"]}
        number = 1
        while f"Z-{number:03d}" in used: number += 1
        row = {"registration_id": f"Z-{number:03d}", "account_id": state["authenticated_account_id"], **body, "status": "received", "operation_key": arguments["operation_key"]}
        state["registrations"].append(row)
        return output(row, committed=True)
    raise ToolError("UNKNOWN_TOOL", "Tool not offered by this scenario.")
