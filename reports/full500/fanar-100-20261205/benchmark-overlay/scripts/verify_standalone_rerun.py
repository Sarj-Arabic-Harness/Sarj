"""Verify the Fanar rerun against archived model requests, frozen tasks, state and external grades."""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def digest(value):
    return hashlib.sha256(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    ).hexdigest()


def events(attempt):
    return [
        json.loads(line)
        for file in sorted(attempt.glob("harness-epoch-*.jsonl"))
        for line in file.read_text().splitlines()
    ]


def historical_scope(runs):
    with (runs / "paired-matched-trace-audit-20261204/matched-trials.csv").open() as handle:
        assigned = list(csv.DictReader(handle))
    if len({(r["model"], r["task_id"]) for r in assigned}) != 500 or len(assigned) != 500:
        raise ValueError("Expected the two frozen 250-case populations")
    reason = "Tool inputs violate the public parameter schema"
    affected = []
    for row in assigned:
        path = runs / row["dec_attempt_path"]
        rec = read(path / "record.json")
        if rec.get("error") != reason:
            continue
        wire = events(path)
        first = next(e["payload"] for e in wire if e["event"] == "model_request")
        reply = next(e["payload"] for e in reversed(wire) if e["event"] == "model_response")
        (call,) = [x for x in reply["output"] if x["type"] == "function_call"]
        affected.append(
            {
                "model": row["model"],
                "id": row["task_id"],
                "domain": row["domain"],
                "old_rejected_tool": call["name"],
                "first_request_sha256": digest(first),
                "task_sha256": digest(rec["task_snapshot"]),
                "state_sha256": digest(rec["initial_state"]),
                "archive_path": row["dec_attempt_path"],
            }
        )
    return {
        "assignments_screened": len(assigned),
        "selection": "record.error equals " + reason,
        "affected": affected,
    }


def government_audit(live, scope):
    rows = []
    for case in scope["affected"]:
        if case["domain"] != "government":
            continue
        trial = live / (case["model"] + "-government") / "government-100-tools-ar" / case["id"] / "trial-001"
        (marker,) = trial.glob("attempt-*/complete.json")
        rec, grade = read(marker.parent / "record.json"), read(marker.parent / "evaluation.json")
        stamp = read(marker)
        if digest(rec) != stamp["record_sha256"] or digest(grade) != stamp["evaluation_sha256"]:
            raise ValueError("Government trial or grade changed")
        wire = events(marker.parent)
        requests = [e["payload"] for e in wire if e["event"] == "model_request"]
        if (
            digest(requests[0]) != case["first_request_sha256"]
            or digest(rec["task_snapshot"]) != case["task_sha256"]
            or digest(rec["initial_state"]) != case["state_sha256"]
        ):
            raise ValueError("Unmatched government trial")
        rejections = [
            e["packet"]
            for e in wire
            if e["event"] == "wire_received"
            and e["packet"]["kind"] == "tool_error"
            and e["packet"]["disposition"] == "correctable"
        ]
        fed_back = 0
        for packet in rejections:
            if packet["error"].get("commit_state") != "not_committed":
                raise ValueError("Government rejection lacked evidence of zero effects")
            if any(
                item.get("type") == "function_call_output"
                and item.get("call_id") == packet["call_id"]
                and json.loads(item["output"]).get("status") == "rejected_no_effect"
                for req in requests
                for item in req["input"]
            ):
                fed_back += 1
        native = rec["team_record"]["trace"]
        tools = [e for e in native if e["kind"] == "tool_result"]
        arg_errors = [
            e for e in tools if e["payload"]["result"].get("error", {}).get("code") == "INVALID_ARGUMENTS"
        ]
        rows.append(
            {
                "model": case["model"],
                "task": case["id"],
                "matched_initial_request_task_and_state": True,
                "model_requests": len(requests),
                "native_arguments_errors": len(arg_errors),
                "delivered_rejections": len(rejections),
                "errors_seen_on_a_later_model_request": fed_back,
                "termination": rec["termination"],
                "recorded_error": rec.get("error"),
                "external_status": grade.get("status"),
                "external_task_success": grade.get("task_success"),
            }
        )
    return {"unique_assignments": len(rows), "cases": rows}


def audit(runs, live):
    with (runs / "fanar-matched-trace-audit-20261204/paired-traces.csv").open() as f:
        old = {
            r["task_id"]: runs / r["standalone_attempt"]
            for r in csv.DictReader(f)
            if r["domain"] == "education" and r["rejected_output"] == "native call with invalid arguments"
        }
    paths = sorted((live / "fanar-domain").glob("*/*/trial-*/attempt-*/complete.json"))
    output = []
    totals = Counter()
    for marker in paths:
        root = marker.parent
        record = read(root / "record.json")
        grade = read(root / "evaluation.json")
        complete = read(marker)
        if digest(record) != complete["record_sha256"] or digest(grade) != complete["evaluation_sha256"]:
            raise ValueError("Trial or grader evidence changed")
        tid = record["task_id"]
        previous = read(old[tid] / "record.json")
        wire = events(root)
        requests = [e["payload"] for e in wire if e["event"] == "model_request"]
        first = next(e["payload"] for e in events(old[tid]) if e["event"] == "model_request")
        if first != requests[0] or any(previous[k] != record[k] for k in ("initial_state", "task_snapshot")):
            raise ValueError("Initial model request, case or state differed in " + tid)
        received = [
            e["packet"] for e in wire if e["event"] == "wire_received" and e["packet"]["kind"] == "tool_error"
        ]
        errors = [
            e
            for e in record["trace"]
            if e["type"] == "tool_call"
            and e["observation"].get("error", {}).get("code") == "INVALID_ARGUMENTS"
        ]
        if len(received) != len(errors):
            raise ValueError("Public delivery count differs in " + tid)
        for packet, event in zip(received, errors, strict=True):
            if event["committed"] or event["state_before"] != event["state_after"]:
                raise ValueError("Invalid arguments changed state")
            field_error = dict(packet["error"])
            public = field_error.pop("public_context")
            if (
                field_error != event["observation"]["error"]
                or packet["disposition"] != "correctable"
                or public["messages"][-1]["call_id"] != event["call_id"]
            ):
                raise ValueError("Public delivery differs from the benchmark error")
            fed_back = [
                item
                for req in requests
                for item in req["input"]
                if item.get("type") == "function_call_output"
                and item.get("call_id") == packet["call_id"]
                and json.loads(item["output"]).get("status") == "rejected_no_effect"
            ]
            if not fed_back:
                raise ValueError("Error did not reach the next model request")
        calls = [e for e in record["trace"] if e["type"] == "tool_call"]
        drafts = [
            e
            for e in calls
            if e["name"].startswith("draft_") and e["observation"].get("ok") and e["committed"]
        ]
        published = [e for e in calls if "publish" in e["name"] and e["committed"]]
        final = next((e["result"]["answer"] for e in reversed(wire) if e["event"] == "finished"), "")
        printed_consent = final.lstrip().startswith("<tool_call>") and "sarj_ask_user" in final
        malformed = False
        if printed_consent:
            body = final.lstrip().removeprefix("<tool_call>").lstrip()
            try:
                json.JSONDecoder().raw_decode(body)
            except json.JSONDecodeError:
                malformed = True
        row = {
            "task": tid,
            "family": tid.split("-")[1],
            "matched_first_request": True,
            "matched_task_and_state": True,
            "invalid_drafts": len(errors),
            "public_errors_received": len(received),
            "drafts_saved": len(drafts),
            "saved_after_rejection": bool(
                errors and drafts and calls.index(drafts[-1]) > calls.index(errors[-1])
            ),
            "native_user_turns": record["metrics"]["user_turns"],
            "simulator_model_calls": len(record["user_simulator"]["inference_calls"]),
            "published": len(published),
            "model_requests": len(requests),
            "consent_call_in_final_text": printed_consent,
            "invalid_printed_consent_json": malformed,
            "termination": record["termination"],
            "failure": record["error"],
            "external_grade": grade["task_success"],
        }
        output.append(row)
        for k in (
            "matched_first_request",
            "invalid_drafts",
            "public_errors_received",
            "drafts_saved",
            "saved_after_rejection",
            "native_user_turns",
            "simulator_model_calls",
            "published",
            "model_requests",
            "consent_call_in_final_text",
            "invalid_printed_consent_json",
        ):
            totals[k] += row[k]
    if len(output) != 13 or {r["task"] for r in output} != set(old):
        raise ValueError("Live assignments differ from the historical selection")
    return {"unique_cases": len(output), "totals": dict(totals), "cases": output}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("live", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--check-scope", type=Path, help="Verify all archived assignments against the veto roster"
    )
    parser.add_argument(
        "--government", action="store_true", help="Audit the five Fanar and two Qwen government reruns"
    )
    args = parser.parse_args()
    if args.check_scope and historical_scope(args.runs) != read(args.check_scope):
        raise ValueError("Frozen cross-domain executor veto roster differs")
    result = (
        government_audit(args.live, historical_scope(args.runs))
        if args.government
        else audit(args.runs, args.live)
    )
    if args.output:
        if args.output.exists():
            if read(args.output) != result:
                raise ValueError("Saved report differs")
        else:
            args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(
        json.dumps(
            result.get("totals", {"government_assignments": result.get("unique_assignments")}),
            ensure_ascii=False,
        )
    )
