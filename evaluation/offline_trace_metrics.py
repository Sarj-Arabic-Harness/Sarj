"""Observed business-tool behavior from Sarj's local and bridged traces.

A normal return describes the delivered tool envelope. It need not contain the
right record, prove a write committed, or establish that the agent made the
right choice. Adjacent means adjacent *business-tool calls*: user dialogue may
intervene. A repeated read may be required verification. This module never
classifies repetition alone as waste or an observed retry as a safe recovery.
"""

import csv
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


@dataclass
class _Call:
    position: int
    signature: tuple | None
    result: str = "unknown"
    result_position: int | None = None


def _signature(payload):
    name, arguments = payload.get("name"), payload.get("arguments")
    if isinstance(name, str) and name and isinstance(arguments, dict):
        # JSON distinguishes booleans, numbers and strings. Ignore object-key order.
        return name, json.dumps(arguments, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return None


def _calls(record):
    # bridge_actions mirrors accepted actions and contains no result envelopes.
    # A bridged record may have an intentionally empty top-level trace.
    for key in ("curation_record", "team_record"):
        if key in record:
            native = record[key]
            if not isinstance(native, dict) or not isinstance(native.get("trace"), list):
                return None
            return _native_calls(native["trace"])
    if not isinstance(record.get("trace"), list):
        return None
    calls = []
    for position, event in enumerate(record["trace"]):
        if event.get("type") != "tool_call":
            continue
        call = _Call(position, _signature(event))
        observation = event.get("observation")
        if isinstance(observation, dict) and type(observation.get("ok")) is bool:
            call.result = "normal" if observation["ok"] else "error"
            call.result_position = position
        calls.append(call)
    return calls


def _native_calls(trace):
    calls, results = defaultdict(list), defaultdict(list)
    ordered = []
    for position, event in enumerate(trace):
        payload = event.get("payload", {})
        if not isinstance(payload, dict):
            continue
        key = (payload.get("call_id"), payload.get("name"))
        if event.get("kind") == "tool_call" and event.get("actor") == "agent":
            call = _Call(position, _signature(payload))
            ordered.append(call)
            if all(isinstance(part, str) and part for part in key):
                calls[key].append(call)
        elif (event.get("kind") == "tool_result" and event.get("actor") == "tool"
              and event.get("visibility") == "agent" and all(isinstance(part, str) and part for part in key)):
            results[key].append((position, payload.get("result")))
    for key, matched in calls.items():
        answers = results[key]
        if len(answers) != 1 or len(matched) != 1:
            continue  # Absent or ambiguous pairing.
        position, result = answers[0]
        call = matched[0]
        if position <= call.position or not isinstance(result, dict):
            continue
        if "error" in result:
            if not result["error"]:
                continue  # Malformed native error envelope.
            call.result = "error"
        else:
            call.result = "normal"
        call.result_position = position
    return ordered


COUNT_FIELDS = (
    "recorded_tool_calls", "normal_returns", "explicit_errors", "unknown_returns",
    "comparable_adjacent_call_pairs", "adjacent_exact_repeats",
    "errors_with_classifiable_next_tool", "immediate_exact_retries_after_error",
    "exact_retries_returning_normally", "exact_retries_returning_error",
)


def measure_trace(record: dict) -> dict:
    """Count trace-observable calls. A missing trace has null counts, not zeros."""
    calls = _calls(record)
    if calls is None:
        return {"trace_available": 0, **dict.fromkeys(COUNT_FIELDS)}
    data = dict.fromkeys(COUNT_FIELDS, 0)
    data["recorded_tool_calls"] = len(calls)
    for i, call in enumerate(calls):
        result_field = {"normal": "normal_returns", "error": "explicit_errors", "unknown": "unknown_returns"}
        data[result_field[call.result]] += 1
        if i + 1 == len(calls):
            if call.result == "error":
                data["errors_with_classifiable_next_tool"] += 1  # No next tool was attempted.
            continue
        following = calls[i + 1]
        if call.signature is None or following.signature is None:
            continue
        data["comparable_adjacent_call_pairs"] += 1
        same_call = call.signature == following.signature
        data["adjacent_exact_repeats"] += int(same_call)
        if call.result != "error" or call.result_position >= following.position:
            continue
        data["errors_with_classifiable_next_tool"] += 1
        if same_call:
            data["immediate_exact_retries_after_error"] += 1
            data["exact_retries_returning_normally"] += int(following.result == "normal")
            data["exact_retries_returning_error"] += int(following.result == "error")
    return {"trace_available": 1, **data}


def _rate(numerator, denominator):
    return round(numerator / denominator, 6) if denominator else None


def write_trace_report(output: Path, rows: list[dict]) -> None:
    """Summarize observed business tool usage with explicit denominator counts."""
    groups = defaultdict(list)
    for row in rows:
        for key in (("all", "", ""), ("model", row["model"], ""),
                    ("model_domain", row["model"], row["domain"])):
            groups[key].append(row.get("trace_metrics", {}))
    summaries = []
    for (scope, model, domain), values in sorted(groups.items()):
        known = [v for v in values if v.get("trace_available")]
        totals = {k: sum(v[k] for v in known) for k in COUNT_FIELDS}
        classified = totals["normal_returns"] + totals["explicit_errors"]
        retries_classified = totals["exact_retries_returning_normally"] + totals["exact_retries_returning_error"]
        summaries.append({
            "scope": scope, "model": model, "domain": domain, "assigned_trials": len(values),
            "trials_with_trace": len(known), "zero_tool_trials_with_trace": sum(v["recorded_tool_calls"] == 0 for v in known),
            **totals, "classified_returns": classified, "classified_exact_retry_returns": retries_classified,
            "normal_return_rate_among_classified": _rate(totals["normal_returns"], classified),
            "exact_repeat_rate_among_comparable_pairs": _rate(totals["adjacent_exact_repeats"], totals["comparable_adjacent_call_pairs"]),
            "immediate_exact_retry_rate_after_classifiable_error": _rate(totals["immediate_exact_retries_after_error"], totals["errors_with_classifiable_next_tool"]),
            "normal_return_rate_among_classified_exact_retries": _rate(totals["exact_retries_returning_normally"], retries_classified),
        })
    if not summaries:
        raise ValueError("Cannot report trace metrics for an empty trial roster")
    with (output / "trace-metrics.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
