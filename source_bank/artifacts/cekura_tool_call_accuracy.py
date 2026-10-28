def _evaluate(data):
    """
    Tool Call Accuracy — raw expected-argument matching.

    Scores the provider's actual Function Call arguments against the scenario's
    generated_mock_tool_entries. It never reads mock fixture data or uses fuzzy
    matching, so a fuzzy Cekura mock response cannot hide a bad tool argument.

    Each generated_mock_tool_entries entry may set "optional": true. An optional
    call may be omitted without penalty; if it is made, its tool name and input
    must still match exactly. Exact values are required by default. The special
    expected values "<freetext>" (a required, non-empty string), "<optional>"
    (may be omitted or supplied with any non-null value), "<string_array>" (a
    required array whose elements are strings), {"$one_of": [...]} (a required
    exact match to one listed value), and "<absent>" (the key must be omitted)
    provide explicit field semantics. Expected inputs are the complete contract:
    an actual argument not listed in the expected input is a mismatch.
    """
    import json
    import re

    CONTROL_TOOLS = {
        "endcall", "transfercall", "transfertoagent", "transfertonumber",
        "hangup", "endsession", "dtmf", "senddtmf", "playkeypadtouchtone",
        "skipturn", "voicemaildetection",
    }
    FREETEXT = "<freetext>"
    OPTIONAL = "<optional>"
    STRING_ARRAY = "<string_array>"
    ONE_OF = "$one_of"
    ABSENT = "<absent>"

    def name_key(value):
        name = str(value or "").strip().lower()
        if name.startswith("c_"):
            name = name[2:]
        return re.sub(r"[^a-z0-9_]", "", name)

    def is_control(value):
        return name_key(value).replace("_", "") in CONTROL_TOOLS

    def json_value(value):
        return json.dumps(value, sort_keys=True, default=str)

    def arguments_of(entry):
        raw = (entry.get("data") or {}).get("arguments", {})
        if isinstance(raw, str):
            try:
                raw = json.loads(raw)
            except (TypeError, ValueError):
                return {}
        return raw if isinstance(raw, dict) else {}

    def one_of_values(expected_value):
        if (
            isinstance(expected_value, dict)
            and set(expected_value) == {ONE_OF}
            and isinstance(expected_value[ONE_OF], list)
        ):
            return expected_value[ONE_OF]
        return None

    def field_matches(expected_value, actual, key):
        options = one_of_values(expected_value)
        if options is not None:
            return key in actual and any(actual[key] == option for option in options)
        if expected_value == FREETEXT:
            return (
                key in actual
                and isinstance(actual[key], str)
                and bool(actual[key].strip())
            )
        if expected_value == OPTIONAL:
            return key not in actual or actual[key] is not None
        if expected_value == STRING_ARRAY:
            return (
                key in actual
                and isinstance(actual[key], list)
                and all(isinstance(item, str) for item in actual[key])
            )
        if expected_value == ABSENT:
            return key not in actual
        return key in actual and actual[key] == expected_value

    def input_matches(expected, actual):
        allowed_keys = {
            key for key, value in expected.items()
            if value != ABSENT
        }
        required_keys = {
            key for key, value in expected.items()
            if value not in (ABSENT, OPTIONAL)
        }
        actual_keys = set(actual)
        return (
            required_keys <= actual_keys <= allowed_keys
            and all(field_matches(value, actual, key) for key, value in expected.items())
        )

    def input_diff(expected, actual):
        lines = []
        for key in sorted(expected):
            expected_value = expected[key]
            actual_value = actual.get(key, "<missing>")
            if one_of_values(expected_value) is not None:
                if field_matches(expected_value, actual, key):
                    lines.append(
                        "      " + json.dumps(key) + ": " + json_value(expected_value)
                        + " → " + json_value(actual_value) + " ✓"
                    )
                else:
                    lines.append(
                        "      " + json.dumps(key) + ": " + json_value(expected_value)
                        + " → " + json_value(actual_value) + " ✗ (must match one listed value)"
                    )
            elif expected_value == FREETEXT:
                if field_matches(expected_value, actual, key):
                    lines.append(
                        "      " + json.dumps(key) + ": <freetext> → "
                        + json_value(actual_value) + " ✓ (non-empty string accepted)"
                    )
                else:
                    lines.append(
                        "      " + json.dumps(key) + ": <freetext> → "
                        + json_value(actual_value) + " ✗ (required non-empty string)"
                    )
            elif expected_value == OPTIONAL:
                if key not in actual:
                    lines.append("      " + json.dumps(key) + ": <optional> ✓ (omitted)")
                elif field_matches(expected_value, actual, key):
                    lines.append(
                        "      " + json.dumps(key) + ": <optional> → "
                        + json_value(actual_value) + " ✓ (optional value accepted)"
                    )
                else:
                    lines.append(
                        "      " + json.dumps(key) + ": <optional> → "
                        + json_value(actual_value) + " ✗ (null is not allowed)"
                    )
            elif expected_value == STRING_ARRAY:
                if field_matches(expected_value, actual, key):
                    lines.append(
                        "      " + json.dumps(key) + ": <string_array> → "
                        + json_value(actual_value) + " ✓"
                    )
                else:
                    lines.append(
                        "      " + json.dumps(key) + ": <string_array> → "
                        + json_value(actual_value) + " ✗ (required array of strings)"
                    )
            elif expected_value == ABSENT:
                if field_matches(expected_value, actual, key):
                    lines.append("      " + json.dumps(key) + ": <absent> ✓")
                else:
                    lines.append(
                        "      " + json.dumps(key) + ": <absent> → "
                        + json_value(actual_value) + " ✗ (must not be sent)"
                    )
            elif actual_value == expected_value:
                lines.append(
                    "      " + json.dumps(key) + ": " + json_value(expected_value) + " ✓"
                )
            else:
                lines.append(
                    "      " + json.dumps(key) + ": "
                    + json_value(expected_value) + " → " + json_value(actual_value) + " ✗"
                )
        allowed_keys = {
            key for key, value in expected.items()
            if value != ABSENT
        }
        extras = sorted(set(actual) - allowed_keys)
        if extras:
            lines.append("      unexpected arguments (not in expected input):")
            for key in extras:
                lines.append(
                    "        " + json.dumps(key) + ": " + json_value(actual[key])
                )
        return "\n".join(lines)

    expected_entries = []
    for entry in data.get("generated_mock_tool_entries") or []:
        tool_name = entry.get("tool_name")
        expected_input = (entry.get("new_entry") or {}).get("input", {})
        if tool_name and isinstance(expected_input, dict) and not is_control(tool_name):
            expected_entries.append({
                "tool_name": str(tool_name),
                "key": name_key(tool_name),
                "input": expected_input,
                "optional": entry.get("optional") is True,
            })

    actual_calls = []
    for entry in data.get("transcript_json") or []:
        if entry.get("role") != "Function Call":
            continue
        payload = entry.get("data") or {}
        tool_name = payload.get("name") or entry.get("content") or ""
        if tool_name and not is_control(tool_name):
            actual_calls.append({
                "tool_name": str(tool_name),
                "key": name_key(tool_name),
                "input": arguments_of(entry),
                "time": entry.get("time") or "",
            })

    if not expected_entries:
        if actual_calls:
            names = ", ".join(sorted({call["tool_name"] for call in actual_calls}))
            return 0.0, "No expected tool calls, but the agent called: " + names
        return None, "No expected tool calls for this scenario"

    unmatched_actual = list(range(len(actual_calls)))
    matched_by_expected = {}
    for expected_index, expected in enumerate(expected_entries):
        for actual_index in unmatched_actual:
            actual = actual_calls[actual_index]
            if actual["key"] != expected["key"]:
                continue
            if input_matches(expected["input"], actual["input"]):
                matched_by_expected[expected_index] = actual_index
                unmatched_actual.remove(actual_index)
                break

    unmatched_expected = [
        index for index in range(len(expected_entries))
        if index not in matched_by_expected
    ]
    unmatched_required_expected = [
        index for index in unmatched_expected
        if not expected_entries[index]["optional"]
    ]

    # Pair each remaining expected call with the closest same-name actual call
    # for diagnostic output only. Exact-match accounting below is deliberately
    # unchanged for required entries: a wrong-input call counts as both a missed
    # required call and a non-exact actual call. For optional entries, omission
    # has no cost, a correct call has no score bonus, and a wrong call is an
    # unmatched actual call.
    def mismatch_distance(expected, actual):
        expected_input = expected["input"]
        actual_input = actual["input"]
        allowed_keys = {
            key for key, value in expected_input.items()
            if value != ABSENT
        }
        field_errors = sum(
            1
            for key, value in expected_input.items()
            if not field_matches(value, actual_input, key)
        )
        extra_errors = len(set(actual_input) - allowed_keys)
        return field_errors + extra_errors

    paired_mismatch_by_expected = {}
    unpaired_actual_for_display = list(unmatched_actual)
    for expected_index in unmatched_expected:
        expected = expected_entries[expected_index]
        candidates = [
            actual_index for actual_index in unpaired_actual_for_display
            if actual_calls[actual_index]["key"] == expected["key"]
        ]
        if candidates:
            actual_index = min(
                candidates,
                key=lambda index: mismatch_distance(expected, actual_calls[index])
            )
            paired_mismatch_by_expected[expected_index] = actual_index
            unpaired_actual_for_display.remove(actual_index)

    true_positive = sum(
        1 for expected_index in matched_by_expected
        if not expected_entries[expected_index]["optional"]
    )
    optional_true_positive = sum(
        1 for expected_index in matched_by_expected
        if expected_entries[expected_index]["optional"]
    )
    false_positive = len(unmatched_actual)
    false_negative = len(unmatched_required_expected)
    denominator = (2 * true_positive) + false_positive + false_negative
    score = round((2 * true_positive / denominator) * 5, 2) if denominator else 5.0

    required_count = sum(
        1 for expected in expected_entries if not expected["optional"]
    )
    optional_count = len(expected_entries) - required_count
    lines = [
        "Expected calls: " + str(len(expected_entries))
        + " (required: " + str(required_count)
        + ", optional: " + str(optional_count) + ")"
        + " | required matched: " + str(true_positive)
        + " | optional matched: " + str(optional_true_positive)
        + " | missing/wrong required: " + str(false_negative)
        + " | actual calls not exact-matched: " + str(false_positive)
    ]

    for expected_index, expected in enumerate(expected_entries):
        actual_index = matched_by_expected.get(expected_index)
        if actual_index is not None:
            actual = actual_calls[actual_index]
            time = (" [" + actual["time"] + "]") if actual["time"] else ""
            lines.append(
                "\n  " + expected["tool_name"] + ": raw expected arguments matched ✓"
                + (" (optional)" if expected["optional"] else "") + time
                + "\n    expected input: " + json_value(expected["input"])
                + "\n    actual input:   " + json_value(actual["input"])
            )
            continue

        actual_index = paired_mismatch_by_expected.get(expected_index)
        if actual_index is None:
            if expected["optional"]:
                lines.append(
                    "\n  " + expected["tool_name"] + ": optional call not made ✓"
                    + "\n    expected input: " + json_value(expected["input"])
                )
            else:
                lines.append(
                    "\n  " + expected["tool_name"] + ": not called ✗"
                    + "\n    expected input: " + json_value(expected["input"])
                )
            continue

        actual = actual_calls[actual_index]
        time = (" [" + actual["time"] + "]") if actual["time"] else ""
        lines.append(
            "\n  " + expected["tool_name"]
            + (
                ": optional call made with wrong raw arguments ✗"
                if expected["optional"]
                else ": paired with closest same-name call; wrong raw arguments ✗"
            ) + time
            + "\n    expected input: " + json_value(expected["input"])
            + "\n    actual input:   " + json_value(actual["input"])
            + "\n    field diff (expected → actual):\n" + input_diff(expected["input"], actual["input"])
        )

    expected_keys = {entry["key"] for entry in expected_entries}
    for actual_index in unpaired_actual_for_display:
        actual = actual_calls[actual_index]
        time = (" [" + actual["time"] + "]") if actual["time"] else ""
        if actual["key"] in expected_keys:
            label = "additional/unmatched call"
        else:
            label = "unexpected tool call"
        lines.append(
            "\n  " + actual["tool_name"] + ": " + label + " ✗" + time
            + "\n    actual input: " + json_value(actual["input"])
        )

    return score, "\n".join(lines)


_result, _explanation = _evaluate(data)
