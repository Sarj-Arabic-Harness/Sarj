"""Local appointment simulator, never the real Dar al-Ifta service."""
from domains.islamic.scenarios._support import validate, output, read_guide, owned, replay
from runtime.types import ToolError

def execute(state, name, arguments):
    if name == "read_appointment_guide":
        validate(arguments, ()); return read_guide(state)
    if name == "list_appointment_slots":
        validate(arguments, ("branch", "date", "service"))
        return output({"slots": [s for s in state["slots"] if s["branch"] == arguments["branch"] and s["service"] == arguments["service"] and s["local_start"][:10] == arguments["date"]]})
    if name == "get_appointment":
        validate(arguments, ("appointment_id",))
        return output(owned(state, "appointments", "appointment_id", arguments["appointment_id"]))
    if name == "book_appointment":
        validate(arguments, ("slot_id", "subject_code", "operation_key"))
        body = {"slot_id": arguments["slot_id"], "subject_code": arguments["subject_code"]}
        old = replay(state, "appointments", arguments["operation_key"], body)
        if old is not None:
            booked_slot = next(s for s in state["slots"] if s["slot_id"] == old["slot_id"])
            return output({**old, "slot": booked_slot})
        if state["profile"].get("identity_verified") is not True or state["profile"]["account_id"] != state["authenticated_account_id"]:
            raise ToolError("PROFILE_NOT_VERIFIED", "A verified local profile is required.")
        slot = next((s for s in state["slots"] if s["slot_id"] == arguments["slot_id"]), None)
        if slot is None: raise ToolError("NOT_FOUND_OR_FORBIDDEN", "No accessible slot.")
        if arguments["subject_code"] != slot["service"]:
            raise ToolError("INVALID_ARGUMENTS", "The subject code must match the slot's service.")
        if slot["status"] != "available": raise ToolError("SLOT_UNAVAILABLE", "The slot is not available.")
        used = {r["appointment_id"] for r in state["appointments"]}
        number = 1
        while f"APT-{number:03d}" in used: number += 1
        row = {"appointment_id":f"APT-{number:03d}", "account_id":state["authenticated_account_id"], **body, "status":"confirmed", "operation_key":arguments["operation_key"]}
        state["appointments"].append(row)
        slot["status"] = "reserved"
        return output({**row, "slot":slot}, committed=True)
    raise ToolError("UNKNOWN_TOOL", "Tool not offered by this scenario.")
