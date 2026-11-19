"""Add authenticated record discovery without editing frozen source packages.

The account comes exclusively from trusted environment state. The tools expose
owned record identifiers; all existing lookup, consent and write checks remain
in the source handlers. No target record identifier is encoded in this overlay.
"""
from copy import deepcopy


VERSION = "curation-owned-id-discovery-v1"
DISCOVERY = {
    "ISL-TA-017-ar": ("list_my_calendars", "calendars", "get_calendar"),
    "ISL-TA-027-ar": ("list_my_learners", "learners", "get_learning_status"),
    "COM-TA-026-ar": ("list_my_preferences", "preferences", "get_preferences"),
}


class DiscoveryRejected(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code, self.message = code, message


def contracts(task_id):
    """Return the additive public contracts for this repaired task version."""
    spec = DISCOVERY.get(task_id)
    if spec is None:
        return []
    name, collection, lookup = spec
    return [{
        "name": name,
        "app": "authenticated_account",
        "description": (
            f"List {collection} belonging to the authenticated account. Returns "
            f"record IDs for use with {lookup}; no account or record ID is needed."
        ),
        "effect": "read",
        "parameters": {"type": "object", "properties": {}, "required": [],
                       "additionalProperties": False},
        "returns": {
            "type": "object",
            "properties": {collection: {
                "type": "array", "items": {
                    "type": "object", "properties": {
                        "id": {"type": "string", "minLength": 1}},
                    "required": ["id"], "additionalProperties": False}}},
            "required": [collection], "additionalProperties": False,
        },
        "errors": [
            {"code": "INVALID_ARGUMENTS", "description": "This tool takes no arguments.",
             "commit_state": "not_committed"},
            {"code": "NOT_AUTHENTICATED", "description": "No authenticated account is available.",
             "commit_state": "not_committed"},
        ],
    }]


def metadata(task_id):
    if task_id == "ISL-GI-016-ar":
        return {"version": "appointment-arrival-nullable-v1", "changed_tool_returns": {
            "list_my_appointments": "appointments[].arrival_at accepts string or null",
            "get_appointment_evidence": "appointment.arrival_at accepts string or null"}}
    added = contracts(task_id)
    return {"version": VERSION, "added_tools": added} if added else None


def result(task_id, state, name, arguments):
    """Read only this account's IDs, failing closed when authentication is absent."""
    spec = DISCOVERY.get(task_id)
    if spec is None or name != spec[0]:
        raise DiscoveryRejected("UNKNOWN_TOOL", "Tool not offered.")
    if not isinstance(arguments, dict) or arguments:
        raise DiscoveryRejected("INVALID_ARGUMENTS", "This tool takes no arguments.")
    account = state.get("account_id")
    if not isinstance(account, str) or not account.strip():
        raise DiscoveryRejected("NOT_AUTHENTICATED", "No authenticated account is available.")
    collection = spec[1]
    # Never default a missing row owner to the authenticated account, or expose
    # metadata from another account while listing accessible resources.
    identifiers = [{"id": row["id"]} for row in state[collection]
                   if row.get("owner_id") == account]
    return deepcopy({collection: identifiers})
