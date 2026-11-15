#!/usr/bin/env python3
"""Versioned 52-task conversational follow-up, using the shared Sarj lifecycle."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.pilot import PILOT_PLUGINS, load_json, pilot_catalog, pilot_doctor, pilot_pack_id

COUNTS = {"education": 10, "healthcare": 10, "islamic": 12, "commercial": 10, "government": 10}
INTERRUPTED = {
    "ISL-GI-004-ar", "ISL-GI-012-ar", "ISL-GI-026-ar", "ISL-TA-004-ar", "ISL-TA-005-ar",
    "ISL-TA-006-ar", "ISL-TA-017-ar", "ISL-TA-020-ar", "ISL-TA-022-ar", "ISL-TA-026-ar",
    "ISL-TA-027-ar", "ISL-TA-040-ar", "COM-GI-003-ar", "COM-GI-010-ar", "COM-TA-004-ar",
    "COM-TA-006-ar", "COM-TA-007-ar", "COM-TA-008-ar", "COM-TA-015-ar", "COM-TA-018-ar",
    "COM-TA-026-ar", "COM-TA-042-ar",
}
GOVERNMENT_FAILURES = {"GOV-TA-AE-014-ar", "GOV-TA-EG-003-ar", "GOV-TA-EG-009-ar",
                       "GOV-TA-KW-001-ar", "GOV-TA-LB-011-ar", "GOV-TA-QA-002-ar", "GOV-TA-SA-009-ar"}
SMOKE_IDS = {"ISL-GI-004-ar", "COM-GI-003-ar", "GOV-TA-QA-002-ar",
             "SARJ-ES2-MD-5000012-ar", "SARJ-HC1-MAB-task7_1-ar"}
NEW_TEST_MODULES = ["test_conversational_user", "test_curation_conversational", "test_core_conversational",
                    "test_conversational_wire", "test_pilot52"]


def cohort(root=ROOT):
    root = Path(root)
    selection = load_json(root / "configs/pilot52/selection.json")
    rows = selection["tasks"]
    ids = {r["task_id"] for r in rows}
    if len(rows) != 52 or len(ids) != 52 or Counter(r["domain"] for r in rows) != Counter(COUNTS):
        raise ValueError("Follow-up selection must contain 52 unique tasks: 12 Islamic and 10 per other domain")
    if not INTERRUPTED | GOVERNMENT_FAILURES | SMOKE_IDS <= ids:
        raise ValueError("Follow-up selection omitted a required failure or smoke task")
    original = {r["task_id"]: r for r in pilot_catalog(root)}
    for row in rows:
        if row["task_id"] not in original or any(row.get(k) != v for k, v in original[row["task_id"]].items()):
            raise ValueError("Follow-up selection changed original source metadata: " + row["task_id"])
    return rows


def configuration(path=None, *, root=ROOT, engineering=False, smoke=False, task_ids=None, domains=None):
    root = Path(root)
    path = Path(path) if path else root / "configs/pilot52" / ("reference.json" if engineering else "openai.json")
    config = load_json(path)
    rows = cohort(root)
    known = {r["task_id"] for r in rows}
    if set(config.get("task_ids", [])) != known or len(config.get("task_ids", [])) != 52:
        raise ValueError("Follow-up config must declare the complete 52-task cohort before explicit filtering")
    if set(config.get("packs", [])) != set(PILOT_PLUGINS) or set(config.get("plugins", [])) != set(PILOT_PLUGINS.values()):
        raise ValueError("Follow-up config must declare the original four trusted adapters before filtering")
    if config.get("infrastructure_retries") != 0 or config.get("trials_per_task") != 1:
        raise ValueError("Follow-up uses one trial and zero infrastructure retries; retained failures are never replayed")
    if engineering:
        if config.get("execution_purpose") != "engineering_control" or config.get("agent") != {"type": "reference"} or config.get("user_simulator") != {"mode": "scripted"}:
            raise ValueError("Controls require the authored reference agent and scripted users")
    else:
        agent, user = config.get("agent", {}), config.get("user_simulator", {})
        if config.get("execution_purpose") != "model_evaluation" or agent.get("type") != "inspect":
            raise ValueError("Model runs require an explicit evaluated model")
        if user.get("mode") != "conversational" or not user.get("model"):
            raise ValueError("Follow-up model runs require a conversational user model")
        if agent.get("action_interface") != "native" or agent.get("user_reply_delivery") != "user_message":
            raise ValueError("Follow-up requires native calls and top-level user-message delivery")
        if agent.get("generation", {}).get("max_tokens") != 16000:
            raise ValueError("This version uses a uniform 16000-token agent output policy")
        for target, variable in ((agent, "SARJ_MODEL"), (user, "SARJ_USER_MODEL")):
            if os.environ.get(variable, "").strip():
                target["model"] = os.environ[variable].strip()
    if smoke and (engineering or task_ids or domains):
        raise ValueError("Smoke is the fixed five-task model check; do not combine it with other filters")
    if task_ids and set(task_ids) - known:
        raise ValueError("Requested task is outside the approved 52-task cohort")
    if domains and set(domains) - set(COUNTS):
        raise ValueError("Unknown domain filter")
    if smoke:
        rows = [r for r in rows if r["task_id"] in SMOKE_IDS]
    if domains:
        rows = [r for r in rows if r["domain"] in domains]
    if task_ids:
        rows = [r for r in rows if r["task_id"] in task_ids]
    if not rows or (task_ids and set(task_ids) != {r["task_id"] for r in rows}):
        raise ValueError("Requested filters conflict or select no tasks")
    packs = [p for p in PILOT_PLUGINS if p in {pilot_pack_id(r) for r in rows}]
    config.update(packs=packs, plugins=[PILOT_PLUGINS[p] for p in packs], task_ids=[r["task_id"] for r in rows])
    return config, rows


def doctor(root=ROOT):
    """Reuse full source-data checks; no model calls or credentials required."""
    from runtime.experiments import resolve_config
    rows = cohort(root)
    report = pilot_doctor(root)
    report["source_tasks_checked"] = report["selected_tasks"]
    report.update(selected_tasks=len(rows), domain_counts=COUNTS, cohort="pilot52-conversational-v1")
    try:
        config, _ = configuration(root=root)
        resolve_config(config, root)
    except (ValueError, OSError, KeyError) as exc:
        report["issues"].append(str(exc))
        report["status"] = "blocked"
    return report


def delivered_user_reply(record, user, turn, natural):
    """Resolve exactly what the adapter delivered, including verified fact attachments."""
    from evaluation.check_functions import digest
    from scripts.audit_pilot_run import require
    number = turn.get("turn")
    require(type(number) is int and number >= 1, "User turn has no valid index")
    if record["task_snapshot"]["domain"] not in {"education", "healthcare"}:
        trace = record.get("curation_record", {}).get("trace", [])
        replies = [e for e in trace if e.get("actor") == "user" and e.get("kind") == "user_message"
                   and e.get("visibility") == "agent" and e.get("payload", {}).get("source") == "conversational"]
        require(len(replies) >= number, "Curation user reply has no delivered trace event")
        event = replies[number - 1]
        questions = [e for e in trace if e.get("seq") == event["payload"].get("in_reply_to")
                     and e.get("actor") == "agent" and e.get("kind") == "ask_user"]
        require(len(questions) == 1 and digest(questions[0]["payload"]["question"]) == turn.get("question_sha256")
                and event["payload"].get("content") == natural, "Curation generated reply differs from delivered trace")
        return natural
    from integrations.pilot_data.conversational import RECEIPT_VERSION, fact_attachment
    saved = [e for e in user.get("events", []) if e.get("user_turn") == number]
    require(len(saved) == 1, "Core user turn lacks its unique delivery event")
    saved = saved[0]
    require(saved.get("receipt_version") == RECEIPT_VERSION and saved.get("natural_reply") == natural,
            "Core user event differs from generated reply or receipt version")
    matches = [e for e in record.get("trace", []) if e.get("seq") == saved.get("seq") and e.get("type") == "ask_user"]
    require(len(matches) == 1 and matches[0].get("delivered") is True
            and all(matches[0].get(k) == saved.get(k) for k in ("question", "proposal", "reply")),
            "Core user reply differs from delivered ask_user trace")
    action = {"type": "ask_user", "question": saved["question"]}
    if saved.get("proposal") is not None:
        action["proposal"] = saved["proposal"]
    facts = dict(record["task_snapshot"].get("user_simulator", {}).get("facts", {}))
    for event in record.get("trace", []):
        if event.get("seq", -1) >= saved["seq"]:
            break
        if event.get("scenario_event") == "request_correction" and event.get("delivered") is True:
            correction = record["task_snapshot"]["benchmark_metadata"]["capability_profile"]
            require(event.get("content") == correction["correction_reply"], "Source fact correction differs")
            facts["bp_measurement"] = correction["final_fact"]
    tools, shared, indexes = user.get("user_tool_events", []), {}, []
    for receipt in saved.get("receipts", []):
        index = receipt.get("tool_event_index")
        require(type(index) is int and 0 <= index < len(tools) and index not in indexes, "Invalid user tool receipt index")
        indexes.append(index)
        tool = tools[index]
        require(tool.get("status") == "executed" and tool.get("turn") == number
                and receipt.get("version") == RECEIPT_VERSION and receipt.get("trace_seq") == saved["seq"]
                and receipt.get("action_sha256") == digest(action)
                and all(tool.get(k) == receipt.get(k) for k in ("name", "arguments"))
                and digest(tool.get("result")) == receipt.get("result_sha256")
                and tool.get("result", {}).get("ok") is receipt.get("ok"), "User attachment receipt differs from executed tool")
        if receipt.get("name") == "share_fact" and receipt.get("ok"):
            topic = receipt.get("arguments", {}).get("topic")
            require(receipt["arguments"] == {"topic": topic} and topic in facts
                    and receipt.get("topic") == tool["result"].get("topic") == topic
                    and receipt.get("fact") == tool["result"].get("fact") == facts[topic],
                    "User attachment is not the selected source fact")
            shared[topic] = facts[topic]
    start, end = saved.get("user_tool_event_start"), saved.get("user_tool_event_end")
    require(type(start) is int and type(end) is int and 0 <= start <= end <= len(tools), "Invalid user tool event range")
    require(indexes == [i for i in range(start, end) if tools[i].get("status") == "executed"], "Missing executed user tool receipt")
    attachment = fact_attachment(shared)
    reply = natural + ("\n\n" + attachment if attachment else "")
    require(saved.get("shared_facts") == shared and saved.get("facts") == list(shared) and saved.get("reply") == reply,
            "Delivered user attachment differs from source receipts")
    return reply


def audit_run(directory, *, kind="control", root=ROOT, config_path=None):
    """Check retained evidence; smoke passing is connectivity/protocol validation only."""
    from evaluation.check_functions import digest
    from scripts.audit_pilot_run import artifacts, check_evaluation, check_reference_agent, identity, read, require, safe_path
    from runtime.experiments import provenance, resolve_config
    directory = Path(directory).resolve()
    expected_config, selected = configuration(config_path, root=root, engineering=kind == "control", smoke=kind == "smoke")
    expected_config = resolve_config(expected_config, root)
    ids = {r["task_id"] for r in selected}
    experiment, summary, progress = [read(directory / n) for n in ("experiment.json", "summary.json", "progress.json")]
    require(experiment["config"] == expected_config, "Retained run used different tasks, model, simulator, or settings")
    require(experiment["config_sha256"] == digest(expected_config), "Run configuration hash differs")
    if kind == "smoke":
        require(not any(expected_config[section]["model"].startswith("mockllm/") for section in ("agent", "user_simulator")),
                "A mocked model cannot satisfy the live smoke gate")
        current = provenance(root)
        require(all(experiment["provenance"].get(k) == current.get(k) for k in ("working_files_sha256", "inspect_ai_version")),
                "Smoke was produced by different code or dependencies; use a new smoke run")
    attempts = summary["attempts"]
    require(progress["attempts"] == attempts, "Progress and summary attempts differ")
    require(len(attempts) == len(ids) and {a["task_id"] for a in attempts} == ids, "Missing, duplicate, or extra task attempts")
    require(summary["trials"] == summary["planned_trials"] == progress["completed_trials"] == progress["planned_trials"] == len(ids), "Run incomplete")
    require(summary["infrastructure_attempts"] == 0 and summary["unscored"] == 0, "Infrastructure or unscored attempts remain; review retained errors")
    require({p.relative_to(directory).as_posix() for p in directory.glob("*/*/trial-*/attempt-*")} == {a["path"] for a in attempts}, "Unexpected attempt directories")
    records, failed, automatic, pending, artifact_count, request_count = [], [], 0, 0, 0, 0
    exercised = []
    for attempt in attempts:
        require(attempt["trial"] == attempt["attempt"] == 1, "Unexpected repeated attempt")
        folder = safe_path(directory, attempt["path"])
        record, evaluation, marker = [read(folder / n) for n in ("record.json", "evaluation.json", "complete.json")]
        require(marker == {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)}, "Retained record/evaluation hash differs")
        require(record["task_id"] == evaluation["task_id"] == attempt["task_id"], "Task identity differs")
        require(record["config_sha256"] == experiment["config_sha256"] and record["experiment_id"] == experiment["experiment_id"], "Record belongs to a different run")
        require(not (folder / "interruption.json").exists(), "Interrupted attempt remains")
        artifact_count += artifacts(record, folder)
        if kind == "control":
            require(record["termination"] == "final" and record["execution_kind"] == "engineering_control", "Reference control did not finish")
            check_reference_agent(record)
            a, p = check_evaluation(record["task_snapshot"], record, evaluation)
            automatic += a; pending += p
        else:
            require(record["termination"] != "infrastructure_error", "Model or simulator infrastructure failure")
            requests = sorted((folder / "inference").glob("call-*/request.json"))
            require(requests, "Model run lacks retained inference requests")
            agent_calls = record.get("agent", {}).get("inference_calls", [])
            require(len(agent_calls) == len(requests), "Agent request/record counts differ")
            for request, captured in zip(requests, agent_calls):
                payload = read(request)
                result, delivery = read(request.parent / "result.json"), read(request.parent / "delivery.json")
                require(result == captured and payload["messages"] == result["request_messages"], "Agent request/result differs from retained record")
                require(delivery.get("inference") == result and delivery.get("synthetic") is False,
                        "Agent delivery is missing or differs from retained result")
                if kind == "smoke":
                    receipt = result.get("provider_receipt") or {}
                    require(receipt.get("capture_level") == "inspect_provider_call" and receipt.get("provider_error") is False
                            and isinstance(receipt.get("response"), dict), "Live smoke lacks a completed provider receipt")
            request_count += len(requests)
            if kind == "smoke" and record["task_snapshot"]["domain"] != "government":
                user = record.get("user_simulator", {})
                calls = user.get("inference_calls", user.get("call_log", []))
                require(user.get("mode") == "conversational" and calls, "Smoke did not exercise the conversational user: " + record["task_id"])
                turns = user.get("turns", [])
                require(turns and all(t.get("status") == "returned" for t in turns), "Conversational user has an incomplete or failed turn")
                messages = [m for p in requests for m in read(p)["messages"] if m.get("role") == "user"]
                for turn in turns:
                    completed = [c for c in calls if c.get("call") == turn.get("last_call") and c.get("status") == "returned"]
                    require(len(completed) == 1, "User turn lacks its completed generation")
                    call = completed[0]
                    reply, receipt = call.get("raw_response"), call.get("provider_receipt") or {}
                    require(isinstance(reply, str) and reply.strip() and turn.get("reply_sha256") == digest(reply), "User reply hash differs from completed turn")
                    require(receipt.get("capture_level") == "inspect_provider_call" and receipt.get("provider_error") is False
                            and isinstance(receipt.get("response"), dict), "Live smoke lacks a completed user provider receipt")
                    delivered = delivered_user_reply(record, user, turn, reply)
                    require(any(m.get("content") == delivered for m in messages),
                            "Smoke did not deliver the generated conversational top-level user message: " + record["task_id"])
                exercised.append(record["task_id"])
        if evaluation.get("task_success") is False or record["termination"] != "final":
            failed.append({"task_id": record["task_id"], "termination": record["termination"], "status": evaluation["status"]})
        records.append(record)
    span_index = {}
    for path in sorted((directory / "telemetry").glob("*/status.json")):
        status = read(path)
        require(status.get("closed") is True and status.get("status") == "ok" and not status.get("errors"), "Telemetry export incomplete or failed")
        spans = [json.loads(line) for line in (path.parent / "spans.jsonl").read_text().splitlines()]
        require(len(spans) == status["span_count"], "Telemetry span count differs")
        for item in spans:
            key = (identity(item["context"]["trace_id"], 32), identity(item["context"]["span_id"], 16))
            require(key not in span_index, "Duplicate telemetry span")
            span_index[key] = item
    require(len([s for s in span_index.values() if s["name"] == "sarj.task"]) == len(ids), "Wrong number of task traces")
    for record in records:
        trace = record["telemetry"]
        task_span = span_index.get((identity(trace["trace_id"], 32), identity(trace["span_id"], 16)))
        require(task_span and task_span["name"] == "sarj.task" and task_span["attributes"].get("sarj.task.id") == record["task_id"], "Record/trace join differs")
    evidence = {str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (directory / "experiment.json", directory / "summary.json", directory / "progress.json")}
    return {"schema_version": "sarj-pilot52-audit-v1", "status": "passed", "kind": kind, "task_count": len(ids),
            "experiment_id": experiment["experiment_id"], "config_sha256": experiment["config_sha256"],
            "domain_counts": dict(Counter(r["domain"] for r in selected)), "evidence_sha256": evidence,
            "automatic_checks_passed": automatic if kind == "control" else None,
            "pending_human_checks": pending if kind == "control" else None,
            "retained_artifacts_verified": artifact_count, "agent_requests_retained": request_count,
            "conversational_paths_exercised": exercised, "recorded_task_failures": failed,
            "model_performance_measured": kind != "control", "human_review_completed": False,
            "notice": "A smoke pass verifies retained execution and conversational delivery, not semantic task success. Recorded task failures remain failures."}


def main(argv=None):
    from runtime.experiments import resolve_config, registry_for, run_experiment
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list"); listing.add_argument("--json", action="store_true")
    sub.add_parser("doctor")
    audit = sub.add_parser("audit")
    audit.add_argument("directory", type=Path); audit.add_argument("--kind", choices=("control", "smoke", "run"), default="control")
    audit.add_argument("--config", type=Path); audit.add_argument("--output", type=Path)
    for name in ("control", "run", "smoke"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--config", type=Path)
        cmd.add_argument("--output", type=Path, required=True)
        cmd.add_argument("--resume", action="store_true")
        if name != "smoke":
            cmd.add_argument("--task", action="append")
            cmd.add_argument("--domain", action="append", choices=sorted(COUNTS))
        if name == "run":
            cmd.add_argument("--smoke-run", type=Path, required=True, help="Matching retained five-task live smoke required before any evaluated run")
    args = parser.parse_args(argv)
    if args.command == "list":
        rows = cohort()
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        else:
            for r in rows:
                print(r["task_id"], "|", r["domain"], "|", r.get("display_type", ""))
            print("52 tasks: 12 Islamic; 10 commercial, government, education and healthcare. Includes all 22 prior simulator interruptions.")
            print("Optional legacy diagnostics outside this cohort: COM-GI-028-ar and COM-TA-002-ar.")
        return 0
    if args.command == "doctor":
        report = doctor(); print(json.dumps(report, ensure_ascii=False, indent=2)); return 0 if report["status"] == "ready" else 2
    if args.command == "audit":
        report = audit_run(args.directory, kind=args.kind, config_path=args.config)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("x", encoding="utf-8") as stream:
                json.dump(report, stream, ensure_ascii=False, indent=2); stream.write("\n")
        print(json.dumps(report, ensure_ascii=False, indent=2)); return 0
    from scripts.prepare_offline_deps import prepare_offline_deps
    prepare_offline_deps(ROOT)
    config, rows = configuration(args.config, engineering=args.command == "control", smoke=args.command == "smoke",
                                 task_ids=getattr(args, "task", None), domains=getattr(args, "domain", None))
    if getattr(args, "smoke_run", None):
        audit_run(args.smoke_run, kind="smoke", config_path=args.config)
    config = resolve_config(config)
    if config["agent"].get("base_url") and not config["agent"].get("model", "").startswith("vllm/"):
        raise ValueError("External-server runs require vllm/<served-name> and VLLM_API_KEY separately")
    print(json.dumps({"scope": args.command, "selected_tasks": len(rows), "task_ids": config["task_ids"],
                      "output": str(args.output.resolve()), "resume": args.resume}, ensure_ascii=False, indent=2), flush=True)
    registry = registry_for(config)
    summary = run_experiment(config, args.output, registry=registry, resume=args.resume)
    print(json.dumps({k: summary[k] for k in ("trials", "planned_trials", "pending_review", "infrastructure_attempts", "unscored")}, indent=2))
    return 1 if summary["infrastructure_attempts"] or summary["unscored"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit("Pilot52 error: " + str(exc)) from exc
