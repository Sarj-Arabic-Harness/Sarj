"""Post-response checks for isolated tool-call development probes.

This module never executes tools, repairs model output, or renders a prompt.
Expected calls are private test expectations supplied only after inference.
"""

import json

from jsonschema import Draft202012Validator


# The decoder may constrain syntax only. Tool names and argument values remain
# unrestricted here and are checked independently against the public tool schema.
ACTION_SCHEMA = {
    "type": "object",
    "properties": {
        "type": {"type": "string", "const": "tool_call"},
        "name": {"type": "string", "minLength": 1},
        "arguments": {"type": "object", "additionalProperties": True},
    },
    "required": ["type", "name", "arguments"],
    "additionalProperties": False,
}


def _unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"Duplicate JSON key: {key}")
        value[key] = item
    return value


def _reject_constant(value):
    raise ValueError(f"Non-finite JSON constant: {value}")


def strict_json(raw_text):
    """Parse one JSON value without repair; reject duplicate/non-finite values."""
    if not isinstance(raw_text, str):
        raise TypeError("Model content must be text")
    value = json.loads(
        raw_text,
        object_pairs_hook=_unique_object,
        parse_constant=_reject_constant,
    )
    # Python's JSON decoder otherwise accepts overflow such as 1e999 as inf.
    json.dumps(value, allow_nan=False)
    return value


def _schema_errors(schema, instance):
    # A broken tool schema is a fixture/implementation error, not model failure.
    Draft202012Validator.check_schema(schema)
    errors = sorted(
        Draft202012Validator(schema).iter_errors(instance),
        key=lambda error: (tuple(map(str, error.absolute_path)), error.message),
    )
    return [
        f"{'.'.join(map(str, error.absolute_path)) or '$'}: {error.message}"
        for error in errors
    ]


def assess_action(raw_text, tools, expected_call=None):
    """Assess syntax, offered tool, input schema, and optional private expectation.

    A check is None when an earlier check prevents assessment. Expected-call
    matching is also None when no private expectation is supplied. A valid but
    wrong argument value can pass schema checks while failing expected matching.
    Invalid fixture schemas raise an exception instead of blaming the model.
    """
    result = {
        "format_valid": False,
        "tool_name_valid": None,
        "arguments_valid": None,
        "matches_expected_call": None,
        "parsed_action": None,
        "errors": [],
    }
    try:
        action = strict_json(raw_text)
    except (TypeError, ValueError, RecursionError) as error:
        result["errors"].append(f"Invalid JSON: {error}")
        return result

    result["parsed_action"] = action
    errors = _schema_errors(ACTION_SCHEMA, action)
    if errors:
        result["errors"].extend(f"Action envelope: {error}" for error in errors)
        return result
    result["format_valid"] = True

    offered = {}
    for tool in tools:
        name = tool["name"]
        if name in offered:
            raise ValueError(f"Duplicate tool in fixture: {name}")
        offered[name] = tool

    name = action["name"]
    result["tool_name_valid"] = name in offered
    if not result["tool_name_valid"]:
        result["errors"].append(f"Tool is not offered: {name}")
        return result

    errors = _schema_errors(offered[name]["parameters"], action["arguments"])
    result["arguments_valid"] = not errors
    if errors:
        result["errors"].extend(f"Arguments: {error}" for error in errors)
        return result

    if expected_call is not None:
        result["matches_expected_call"] = action == expected_call
        if not result["matches_expected_call"]:
            result["errors"].append("Call does not match this probe's expected call")
    return result
