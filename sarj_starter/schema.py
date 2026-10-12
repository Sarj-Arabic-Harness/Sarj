"""Small strict validator for the JSON-schema subset used by the prototype.

It is deliberately not advertised as a general JSON Schema implementation.
Boolean values do not count as numbers; unknown top-level tool arguments fail.
"""

import math


class ValidationError(ValueError):
    pass


def validate(value, schema, path="arguments"):
    kind = schema.get("type")
    matches = {
        "object": isinstance(value, dict),
        "array": isinstance(value, list),
        "string": isinstance(value, str),
        "number": isinstance(value, (int, float)) and not isinstance(value, bool),
        "integer": isinstance(value, int) and not isinstance(value, bool),
        "boolean": isinstance(value, bool),
        "null": value is None,
    }
    if kind and not matches.get(kind, False):
        raise ValidationError(f"{path}: expected {kind}")
    if isinstance(value, (float, int)) and not isinstance(value, bool):
        try:
            finite = math.isfinite(value)
        except OverflowError:
            finite = False
        if not finite:
            raise ValidationError(f"{path}: non-finite or oversized number")
    if "enum" in schema and value not in schema["enum"]:
        raise ValidationError(f"{path}: value outside enum")
    if isinstance(value, str) and len(value) < schema.get("minLength", 0):
        raise ValidationError(f"{path}: string too short")
    if isinstance(value, dict):
        if any(not isinstance(key, str) for key in value):
            raise ValidationError(f"{path}: keys must be strings")
        missing = set(schema.get("required", [])) - value.keys()
        if missing:
            raise ValidationError(f"{path}: missing {sorted(missing)}")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extra = value.keys() - props.keys()
            if extra:
                raise ValidationError(f"{path}: unknown arguments {sorted(extra)}")
        for key, entry in value.items():
            sub = props.get(key, schema.get("additionalProperties", {}))
            validate(entry, sub if isinstance(sub, dict) else {}, f"{path}.{key}")
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            raise ValidationError(f"{path}: too few elements")
        for i, entry in enumerate(value):
            validate(entry, schema.get("items", {}), f"{path}[{i}]")
    elif not isinstance(value, (str, int, float, bool, type(None))):
        raise ValidationError(f"{path}: unsupported non-JSON value")


TEXT = {"type": "string", "minLength": 1}
OBJECT = {"type": "object"}


def tool_schema(properties, optional=()):
    return {
        "type": "object",
        "properties": properties,
        "required": [key for key in properties if key not in optional],
        "additionalProperties": False,
    }


SCHEMAS = {
    "read_record": tool_schema({"kind": TEXT, "id": TEXT}),
    "list_records": tool_schema({"kind": TEXT}),
    "search_documents": tool_schema({"query": TEXT}),
    "open_document": tool_schema({"document_id": TEXT}),
    "ask_user": tool_schema({"field": TEXT}),
    "inform_user": tool_schema({"facts": OBJECT}),
    "confirm": tool_schema({"action": TEXT, "details": OBJECT}),
    "final_answer": tool_schema({
        "facts": OBJECT,
        "citations": {"type": "object", "additionalProperties": TEXT},
        "status": {"type": "string", "enum": ["completed", "needs_information", "abstained"]},
    }, optional=("status",)),
    "check_return_policy": tool_schema({"order_id": TEXT, "item_id": TEXT}),
    "quote_return": tool_schema({"order_id": TEXT, "item_id": TEXT}),
    "create_return": tool_schema({"order_id": TEXT, "item_id": TEXT, "idempotency_key": TEXT}),
    "get_return_status": tool_schema({"idempotency_key": TEXT}),
    "update_address": tool_schema({"order_id": TEXT, "address": TEXT}),
    "save_draft": tool_schema({"application_id": TEXT, "service_id": TEXT, "fields": OBJECT}),
    "submit_application": tool_schema({"application_id": TEXT}),
    "reschedule_appointment": tool_schema({"appointment_id": TEXT, "slot_id": TEXT}),
    "calculate": tool_schema({
        "operation": {"type": "string", "enum": ["sum", "product", "mean"]},
        "values": {"type": "array", "items": {"type": "number"}, "minItems": 1},
    }),
    "save_result": tool_schema({"result_id": TEXT, "facts": OBJECT}),
    "add_visit": tool_schema({"itinerary_id": TEXT, "visit_id": TEXT, "slot_id": TEXT}),
}

DESCRIPTIONS = {
    "read_record": "Read one authorized synthetic record by kind and identifier.",
    "list_records": "List authorized synthetic records of a kind; other owners are omitted.",
    "search_documents": "Deterministic lexical lookup over a frozen synthetic corpus; returns IDs and titles.",
    "open_document": "Read a synthetic source and its exact structured demonstration facts.",
    "ask_user": "Structured demonstration question about a field, not natural-language understanding.",
    "inform_user": "Disclose structured facts to the scripted user before requesting approval.",
    "confirm": "Ask the scripted user to authorize a specific action and exact details; no idempotency key.",
    "final_answer": "End the episode with structured claim slots and claim-to-document citations.",
    "check_return_policy": "Check the simulated item's refund amount and eligibility.",
    "quote_return": "Obtain an eligible item's refund quote; this does not communicate it to the user.",
    "create_return": "Create one simulated return; retries with the same key return the same record.",
    "get_return_status": "Check whether a simulated return committed using its idempotency key.",
    "update_address": "Replace the delivery address of a pending or processing synthetic order.",
    "save_draft": "Save supported fields in a synthetic application draft; does not submit it.",
    "submit_application": "Submit a complete synthetic draft if the public policy and user authorization permit it.",
    "reschedule_appointment": "Reserve an available matching-provider slot and release the previous one.",
    "calculate": "Compute a sum, product or mean over explicit numeric inputs; no arbitrary code execution.",
    "save_result": "Save a requested structured demonstration result artifact; no code execution.",
    "add_visit": "Add one synthetic visit within the itinerary window, travel-time and slot constraints.",
}
