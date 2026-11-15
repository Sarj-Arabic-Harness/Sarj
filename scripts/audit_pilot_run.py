#!/usr/bin/env python3
"""Audit saved 100-task reference controls without rerunning tools, models or graders.

Checks internal integrity and completeness, not authenticity against a malicious
rewrite of every file. Review judgments stay pending; software controls are not
model-performance measurements. No dependency on the source-data cache.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from runtime.telemetry import _safe_attributes

DOMAINS = {"education", "healthcare", "islamic", "commercial", "government"}
COUNTERS = {"agent_calls": "sarj.agent.calls", "agent_inference_attempts": "sarj.model.calls",
            "tool_calls": "sarj.tool.calls", "user_turns": "sarj.user.turns",
            "input_tokens": "sarj.tokens.input", "output_tokens": "sarj.tokens.output",
            "total_tokens": "sarj.tokens.total", "cost_usd": "sarj.cost"}


class AuditError(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise AuditError(reason)


def digest(value):
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def decode(text):
    def pairs(items):
        value = {}
        for key, item in items:
            require(key not in value, "Duplicate JSON field: " + key)
            value[key] = item
        return value
    def bad_number(value):
        raise AuditError("Non-finite JSON number: " + value)
    return json.loads(text, object_pairs_hook=pairs, parse_constant=bad_number)


def read(path):
    require(path.is_file() and not path.is_symlink(), "Missing or unsafe file: " + str(path))
    return decode(path.read_text(encoding="utf-8"))


def integer(value):
    return type(value) is int and value >= 0


def known(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def identity(value, width):
    require(isinstance(value, str), "Missing trace/span ID")
    value = value.removeprefix("0x")
    require(bool(re.fullmatch("[0-9a-f]{" + str(width) + "}", value)) and int(value, 16) != 0,
            "Invalid trace/span ID")
    return value


def safe_path(root, relative):
    require(isinstance(relative, str) and relative and not Path(relative).is_absolute(), "Unsafe artifact path")
    path = root / relative
    require(path.resolve().is_relative_to(root.resolve()), "Artifact path escapes its directory")
    require(not any(p.is_symlink() for p in [path, *path.parents] if p != root.parent), "Symlink in artifact path")
    return path


def artifacts(record, folder):
    retained = record.get("portable_artifacts", {})
    if not retained.get("available"):
        return 0
    directory = safe_path(folder, retained["directory"])
    files = retained["files"]
    require(isinstance(files, dict) and directory.is_dir(), "Missing retained artifacts")
    # Government v2 places exported files and native evidence beside record.json.
    # Check those retained trees exactly, excluding separately hashed run records.
    if retained.get("format") == "sarj-retained-native-artifacts-v2":
        require(retained["directory"] == "." and all(Path(name).parts[0] in {"artifacts", "native_evidence"}
                and len(Path(name).parts) > 1 for name in files), "Invalid retained artifact layout")
        trees = [safe_path(directory, name) for name in ("artifacts", "native_evidence")]
    else:
        trees = [directory]
    actual = {p.relative_to(directory).as_posix() for tree in trees for p in tree.rglob("*") if p.is_file()}
    require(actual == set(files), "Retained artifact file set differs")
    for name, expected in files.items():
        path = safe_path(directory, name)
        require(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected,
                "Retained artifact digest differs: " + name)
    return len(files)


def check_evaluation(task, record, evaluation):
    declarations = task["evaluation"]["checks"]
    declared = {c["id"]: c for c in declarations}
    require(len(declared) == len(declarations) and declared, "Missing or duplicate evaluation declarations")
    checks = evaluation["checks"]
    require(set(checks) == set(declared), "Missing or spurious evaluation check")
    automatic = pending = 0
    for key, spec in declared.items():
        result = checks[key]
        status = result["status"]
        require(status in {"pass", "pending_review"}, "Failed or unscored check: " + key)
        if "passed" in result:
            require(result["passed"] is (True if status == "pass" else None), "Check status/value disagree: " + key)
        if spec["method"] == "rubric":
            require(status == "pending_review", "Reference audit must not approve human rubrics: " + key)
            pending += 1
        else:
            require(status == "pass", "Automatic check remains pending: " + key)
            automatic += 1
    require(automatic > 0, "Task has no completed automatic checks")
    required_pending = any(c.get("required", True) and checks[k]["status"] == "pending_review"
                           for k, c in declared.items())
    require(evaluation["status"] in {"scored", "pending_review"}, "Evaluation is not complete or awaiting review")
    if evaluation["status"] == "pending_review":
        require(evaluation["task_success"] is None, "Pending review was counted as task success")
    else:
        require(evaluation["task_success"] is True and not required_pending, "Strict result contradicts required checks")
    require(not evaluation.get("reviewers"), "Reference audit does not ingest human approvals")
    require(evaluation["axes"]["quality"].get("reviewed") is not True, "Quality was marked human-reviewed")
    if "record_sha256" in evaluation:
        require(evaluation["record_sha256"] == digest(record), "Evaluation refers to a different record")
    if "task_sha256" in evaluation:
        require(evaluation["task_sha256"] == digest(task), "Evaluation refers to a different task")
    return automatic, pending


def check_reference_agent(record):
    agent = record["agent"]
    require(not agent.get("inference_calls"), "Reference record contains evaluated model calls")
    if agent["adapter"] == "authored-reference-replay":
        return
    # These forty source-backed references use the repository's private oracle
    # process. Do not generalize this exception to arbitrary command agents.
    command = agent.get("command", [])
    require(agent["adapter"] == "command-jsonl-v1"
            and record["pack_id"] == "sarj-pilot-agent40-ar"
            and record["task_snapshot"]["domain"] in {"education", "healthcare"}
            and isinstance(command, list) and len(command) == 6
            and isinstance(command[0], str)
            and re.fullmatch(r"python(?:\d+(?:\.\d+)?)?", Path(command[0]).name)
            and command[1:] == ["-u", "-m", "examples.agent_control", "positive", "runs/pilot100-data/tasks.ar.json"]
            and agent.get("adapter_calls") == record["metrics"]["agent_calls"]
            and agent.get("usage") == "not_reported",
            "Reference adapter is not the exact authored positive pilot control")


def telemetry_audit(root, experiment, records, summary):
    spans, invocations, actual_counters, actual_coverage = [], [], Counter(), Counter()
    by_trace = defaultdict(list)
    for folder in sorted((root / "telemetry").iterdir()):
        require(folder.is_dir() and not folder.is_symlink(), "Spurious telemetry entry")
        status = read(folder / "status.json")
        require(status.get("enabled") is True and status.get("status") == "ok"
                and status.get("closed") is True and status.get("local_export") is True
                and status.get("content_capture") is False and status.get("errors") == [],
                "Telemetry incomplete or exporter error")
        require(Path(status["directory"]).name == folder.name, "Telemetry directory metadata differs")
        if status.get("remote_export"):
            remote = status["remote"]
            require(all(remote.get(k) == 0 for k in ("failed_spans", "dropped_spans", "pending_batches")), "OTLP export failed or incomplete")
            require(remote.get("delivered_spans") == status["span_count"], "OTLP delivered count differs")
        path = folder / "spans.jsonl"
        rows = []
        if path.exists():
            require(not path.is_symlink(), "Unsafe trace file")
            text = path.read_text(encoding="utf-8")
            require(not text or text.endswith("\n"), "Truncated trace stream")
            rows = [decode(line) for line in text.splitlines()]
        require(integer(status.get("span_count")) and status["span_count"] == len(rows), "Telemetry span count differs")
        require(integer(status.get("trial_count")), "Invalid telemetry trial count")
        require(sum(s["name"] == "sarj.task" for s in rows) == status["trial_count"], "Telemetry trial/root count differs")
        invocations.append(status)
        spans.extend(rows)
        data = read(folder / "metrics.json")
        for resource in data["resource_metrics"]:
            require(resource["resource"]["attributes"].get("sarj.experiment_id") == experiment["experiment_id"], "Metrics belong to another experiment")
            for scope in resource["scope_metrics"]:
                require(scope["scope"]["name"] == "sarj.runtime", "Unexpected metrics scope")
                for metric in scope["metrics"]:
                    name = metric["name"]
                    require(name in {*COUNTERS.values(), "sarj.task.attempts", "sarj.measurements", "sarj.task.duration"}, "Unexpected metric")
                    if name == "sarj.task.duration":
                        continue
                    for point in metric["data"]["data_points"]:
                        attrs, value = point["attributes"], point["value"]
                        require(known(value), "Invalid telemetry counter")
                        require(attrs.get("sarj.execution_kind") == "engineering_control" and attrs.get("sarj.termination") == "final", "Metric execution attribution differs")
                        group = (attrs["sarj.domain"], attrs["sarj.evaluation_status"])
                        if name == "sarj.measurements":
                            require(type(attrs.get("sarj.known")) is bool and attrs.get("sarj.measurement") in COUNTERS, "Invalid measurement coverage")
                            actual_coverage[(group, attrs["sarj.measurement"], attrs["sarj.known"])] += value
                        else:
                            actual_counters[(group, name)] += value
    require(invocations and summary.get("telemetry") in invocations, "Summary telemetry status is missing or altered")
    require(sum(s["trial_count"] for s in invocations) == 100, "Telemetry must cover exactly 100 attempts")
    index = {}
    for item in spans:
        trace = identity(item["context"]["trace_id"], 32)
        sid = identity(item["context"]["span_id"], 16)
        require((trace, sid) not in index, "Duplicate span")
        index[(trace, sid)] = item
        by_trace[trace].append(item)
        require(item["status"]["status_code"] in {"UNSET", "OK"}, "Error span in successful reference run")
        require(set(item["status"]) == {"status_code"}, "Unexpected trace status content")
        require(item.get("events", []) == [] and item.get("links", []) == [], "Unexpected trace content")
        require(_safe_attributes(item["attributes"]) == item["attributes"], "Telemetry contains non-allowlisted content")
        require(item["resource"]["attributes"] == {
            "service.name": experiment["config"]["telemetry"].get("service_name", "sarj-runner"),
            "service.version": "sarj-telemetry-v1", "sarj.experiment_id": experiment["experiment_id"]},
            "Unexpected trace resource content or experiment")
        start, end = [datetime.fromisoformat(item[k].replace("Z", "+00:00")) for k in ("start_time", "end_time")]
        require(start <= end, "Invalid span timing")
        item_times = (start, end)
        item["_audit_times"] = item_times
    require(len(by_trace) == 100, "Expected exactly 100 distinct task traces")
    expected_counters, expected_coverage = Counter(), Counter()
    counts = Counter(s["name"] for s in spans)
    require(counts["sarj.model"] == 0, "Reference controls must not contain model spans")
    used_roots = set()
    for record, evaluation in records:
        correlation = record["telemetry"]
        trace, sid = identity(correlation["trace_id"], 32), identity(correlation["span_id"], 16)
        require((trace, sid) in index and trace not in used_roots, "Missing, duplicate or wrong record trace correlation")
        used_roots.add(trace)
        task_span = index[(trace, sid)]
        require(task_span["name"] == "sarj.task" and task_span["parent_id"] is None, "Record does not reference its task root")
        attrs = task_span["attributes"]
        expected = {"sarj.task.id": record["task_id"], "sarj.pack.id": record["pack_id"],
                    "sarj.domain": record["task_snapshot"]["domain"], "sarj.trial.index": 1, "sarj.attempt.index": 1,
                    "sarj.agent.type": "reference", "sarj.termination": "final",
                    "sarj.execution.kind": "engineering_control", "sarj.evaluation.status": evaluation["status"]}
        require(all(attrs.get(k) == v for k, v in expected.items()), "Task trace metadata differs from its record")
        children = [s for s in by_trace[trace] if s is not task_span]
        for child in children:
            require(identity(child["parent_id"], 16) == sid, "Child span is not attached to its task root")
            require(task_span["_audit_times"][0] <= child["_audit_times"][0] <= child["_audit_times"][1] <= task_span["_audit_times"][1], "Child span falls outside its task")
            require(child["name"] in {"sarj.agent", "sarj.tool", "sarj.user", "sarj.action", "sarj.evaluation", "sarj.session_reset"}, "Unexpected reference span")
        metrics = record["metrics"]
        agents = [s for s in children if s["name"] == "sarj.agent"]
        require(sorted(s["attributes"]["sarj.agent.call"] for s in agents) == list(range(1, metrics["agent_calls"] + 1)), "Agent span count/index differs")
        require(all(s["attributes"].get("sarj.status") == "returned" for s in agents), "Unsuccessful agent span")
        evaluations = [s for s in children if s["name"] == "sarj.evaluation"]
        require(len(evaluations) == 1 and evaluations[0]["attributes"].get("sarj.evaluation.status") == evaluation["status"], "Evaluation span differs")
        require(sum(s["name"] == "sarj.tool" for s in children) == metrics["tool_calls"], "Tool span count differs")
        group = (record["task_snapshot"]["domain"], evaluation["status"])
        expected_counters[(group, "sarj.task.attempts")] += 1
        for field, counter in COUNTERS.items():
            value = metrics.get(field)
            expected_coverage[(group, field, known(value))] += 1
            if known(value):
                expected_counters[(group, counter)] += value
    require(dict(actual_counters) == dict(expected_counters), "OTel counters differ from authoritative records")
    require(dict(actual_coverage) == dict(expected_coverage), "OTel measurement coverage differs")
    return {"status": "ok", "invocations": len(invocations), "task_traces": len(by_trace),
            "span_counts": dict(sorted(counts.items())), "exporter_errors": 0,
            "counter_integrity": "verified", "private_content_exported": False}


def audit_run(directory, selection):
    root = Path(directory).resolve(strict=True)
    selection = read(Path(selection)) if not isinstance(selection, dict) else selection
    chosen = selection["tasks"]
    selected = {r["task_id"]: r["domain"] for r in chosen}
    require(len(chosen) == len(selected) == 100, "Selection must have exactly 100 unique task IDs")
    require(Counter(selected.values()) == Counter({d: 20 for d in DOMAINS}), "Selection must have 20 tasks per domain")
    experiment, summary, progress = [read(root / name) for name in ("experiment.json", "summary.json", "progress.json")]
    config = experiment["config"]
    require(config["agent"] == {"type": "reference"} and config.get("execution_purpose") == "engineering_control", "Only authored reference engineering controls are audited")
    require(config.get("trials_per_task") == 1 and config.get("infrastructure_retries") == 0, "Pilot audit requires one unretried attempt per task")
    require(config.get("user_simulator", {"mode": "scripted"}) == {"mode": "scripted"}, "Reference audit requires scripted users")
    require(config.get("telemetry", {}).get("enabled") is True, "Pilot telemetry was not enabled")
    require(len(config["task_ids"]) == 100 and set(config["task_ids"]) == set(selected), "Run and selected task IDs differ")
    require(experiment["config_sha256"] == digest(config), "Run configuration digest differs")
    require(experiment["preflight"]["selected_tasks"] == 100 and experiment["preflight"]["model_requests_made"] == 0, "Preflight evidence differs")
    attempts = summary["attempts"]
    require(len(attempts) == 100 and progress["attempts"] == attempts, "Progress/summary attempts differ")
    require(progress["completed_trials"] == progress["planned_trials"] == 100, "Pilot incomplete")
    actual = {p.relative_to(root).as_posix() for p in root.glob("*/*/trial-*/attempt-*")}
    require(actual == {a["path"] for a in attempts} and len(actual) == 100, "Missing or spurious attempt directory")
    records, seen, run_ids, automatic, pending, retained = [], set(), set(), 0, 0, 0
    for attempt in attempts:
        task_id = attempt["task_id"]
        require(task_id in selected and task_id not in seen, "Duplicate or unselected task attempt")
        seen.add(task_id)
        require(attempt["trial"] == attempt["attempt"] == 1 and attempt["termination"] == "final", "Nonfinal or retried task")
        require(attempt["path"] == f'{attempt["pack_id"]}/{task_id}/trial-001/attempt-001', "Attempt path/identity differs")
        folder = safe_path(root, attempt["path"])
        marker, record, evaluation = [read(folder / n) for n in ("complete.json", "record.json", "evaluation.json")]
        read(folder / "review_template.json")
        require(not (folder / "interruption.json").exists(), "Interrupted attempt cannot be counted as complete")
        require(marker == {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)}, "Completed record/evaluation digest differs")
        require(record["task_id"] == evaluation["task_id"] == task_id, "Task identity differs")
        require(record["run_id"] == evaluation["run_id"] == attempt["run_id"] and record["run_id"] not in run_ids, "Duplicate or incorrect run ID")
        run_ids.add(record["run_id"])
        require(record["pack_id"] == evaluation["pack_id"] == attempt["pack_id"], "Pack identity differs")
        require(record["termination"] == evaluation["termination"] == "final", "Unfinished task")
        require(record["execution_kind"] == evaluation["execution_kind"] == "engineering_control", "Task was not an engineering control")
        require(record["experiment_id"] == experiment["experiment_id"] and record["config_sha256"] == experiment["config_sha256"]
                and record["provenance_sha256"] == digest(experiment["provenance"]), "Record provenance differs")
        require(record["trial_index"] == record["attempt_index"] == evaluation["trial_index"] == evaluation["attempt_index"] == 1, "Trial identity differs")
        task = record["task_snapshot"]
        require(task["task_id"] == task_id and task["domain"] == evaluation["domain"] == selected[task_id], "Task snapshot differs from selection")
        check_reference_agent(record)
        metrics = record["metrics"]
        require(metrics["agent_inference_attempts"] == 0 and integer(metrics["agent_calls"]) and metrics["agent_calls"] > 0, "Invalid reference call accounting")
        require(all(metrics.get(k) is None for k in ("input_tokens", "output_tokens", "total_tokens", "cost_usd")), "Reference run claims model usage/cost")
        require(not record.get("user_simulator", {}).get("inference_calls"), "Reference user simulation made model calls")
        a, p = check_evaluation(task, record, evaluation)
        automatic += a; pending += p
        retained += artifacts(record, folder)
        records.append((record, evaluation))
    evaluations = [e for _, e in records]
    scored = sum(type(e["task_success"]) is bool for e in evaluations)
    strict_passed = sum(e["task_success"] is True for e in evaluations)
    statuses = Counter(e["status"] for e in evaluations)
    expected_summary = {"trials": 100, "total_attempts": 100, "planned_trials": 100,
        "infrastructure_attempts": 0, "stop_reason": None, "strict_scored": scored,
        "strict_passed": strict_passed, "pending_review": statuses["pending_review"], "unscored": 0,
        "by_domain": dict(Counter(selected.values())), "execution_kinds": {"engineering_control": 100},
        "experiment_id": experiment["experiment_id"], "human_validation": "pending"}
    require(all(summary.get(k) == v for k, v in expected_summary.items()), "Summary counts/attribution do not match saved evaluations")
    expected_rate = strict_passed / scored if scored else None
    if config.get("assessment_mode") == "agent_workflow" and scored < 100:
        expected_rate = None
    require(summary["strict_pass_rate"] == expected_rate, "Summary miscounts pending evaluations as passes")
    if config.get("assessment_mode") == "agent_workflow":
        assessment = summary["agent_assessment"]
        require(assessment.get("model_performance") is False
                and assessment.get("overall_domain_macro_success_rate") is None
                and assessment.get("score_status") == "engineering_only",
                "Reference controls were reported as model performance")
    with (root / "results.csv").open(encoding="utf-8", newline="") as stream:
        csv_rows = list(csv.DictReader(stream))
    fields = ["pack_id", "task_id", "evaluation_mode", "trial_index", "attempt_index", "execution_kind", "status", "task_success", "termination"]
    require(csv_rows == [{k: "" if e.get(k) is None else str(e[k]) for k in fields} for e in evaluations], "CSV differs from saved evaluations")
    telemetry = telemetry_audit(root, experiment, records, summary)
    return {"schema_version": "sarj-pilot-run-audit-v1", "status": "passed", "run_directory": str(root),
        "experiment_id": experiment["experiment_id"], "task_count": 100, "domain_counts": dict(sorted(Counter(selected.values()).items())),
        "finalized_reference_attempts": 100, "automatic_checks_passed": automatic, "automatic_checks_failed": 0,
        "pending_human_checks": pending, "evaluation_status_counts": dict(statuses),
        "fully_scored_reference_controls": scored, "retained_artifacts_verified": retained, "telemetry": telemetry,
        "reference_adapter_counts": dict(Counter(r["agent"]["adapter"] for r, _ in records)),
        "human_review_completed": False, "model_performance_measured": False,
        "interpretation": "Software reference controls and saved evidence passed the audit; pending human judgments remain pending. This is not a model score or human approval.",
        "integrity_scope": "Internal digest and cross-file consistency; not a signed attestation against coordinated rewriting."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("--selection", type=Path, default=ROOT / "configs/pilot100/selection.json")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = audit_run(args.run_directory, args.selection)
        code = 0
    except (AuditError, KeyError, TypeError, ValueError, OSError) as exc:
        report = {"schema_version": "sarj-pilot-run-audit-v1", "status": "failed",
                  "error": str(exc), "human_review_completed": False, "model_performance_measured": False}
        code = 1
    text = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        # Never overwrite saved benchmark evidence with an audit report.
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(text)
    print(text, end="")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
