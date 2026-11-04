"""Aggregate actual receipts without inventing semantic scores or rerunning tasks."""

from collections import Counter, defaultdict
import json
from pathlib import Path


def failure_kind(record, evaluation):
    if record["termination"] == "infrastructure_error":
        if "simulator" in str(record.get("error", "")).lower():
            return "simulator_protocol_or_runtime"
        return "runtime_or_provider"
    if evaluation.get("termination") == "evaluator_error":
        return "grader_error"
    if record["termination"] == "agent_error":
        return "model_protocol"
    if record["termination"] == "budget_exhausted":
        return "model_budget"
    if evaluation.get("task_success") is False:
        failed = {
            key
            for key, value in evaluation.get("checks", {}).items()
            if value.get("status") == "fail"
        }
        if "LEARNER.transitions" in failed:
            return "learner_path_mismatch_review_required"
        return "deterministic_check_failure"
    if evaluation.get("task_success") is True:
        return "deterministic_pass"
    return "semantic_review_pending"


def collect(output):
    output = Path(output)
    plan = json.loads((output / "plan.json").read_text())
    rows, errors = [], []
    for group in plan["groups"]:
        directory = output / "trials" / group["id"]
        for path in sorted(directory.glob("*/*/trial-*/attempt-*/evaluation.json")):
            try:
                evaluation = json.loads(path.read_text())
                record = json.loads(path.with_name("record.json").read_text())
            except (OSError, ValueError) as exc:
                errors.append({"path": str(path), "error_type": type(exc).__name__})
                continue
            task = record["task_snapshot"]
            rows.append(
                {
                    "group": group["id"],
                    "phase": group["phase"],
                    "population": group["population"],
                    "pack": record["pack_id"],
                    "task_id": record["task_id"],
                    "trial": record["trial_index"],
                    "family": task.get(
                        "pilot_family",
                        task.get("domain_context", {}).get("pilot_family", "TEAM"),
                    ),
                    "language": task.get("language", {}).get("output", "unknown"),
                    "underlying_case_id": task.get("benchmark_metadata", {}).get(
                        "underlying_case_id", task.get("scenario_id")
                    ),
                    "termination": record["termination"],
                    "status": evaluation["status"],
                    "task_success": evaluation.get("task_success"),
                    "classification": failure_kind(record, evaluation),
                    "failed_checks": [
                        key
                        for key, value in evaluation.get("checks", {}).items()
                        if value.get("status") == "fail"
                    ],
                    "agent_calls": record["metrics"].get("agent_calls"),
                    "tool_calls": record["metrics"].get("tool_calls"),
                    "wall_seconds": record["metrics"].get("wall_seconds"),
                    "error": record.get("error"),
                    "record": str(path.with_name("record.json").relative_to(output)),
                    "evaluation": str(path.relative_to(output)),
                }
            )
    by_group = {}
    for group in plan["groups"]:
        actual = [row for row in rows if row["group"] == group["id"]]
        by_group[group["id"]] = {
            "expected": group["expected_trials"],
            "completed": len(actual),
            "population": group["population"],
            "phase": group["phase"],
            "classifications": dict(Counter(row["classification"] for row in actual)),
        }
    active = [row for row in rows if row["population"] == "active_benchmark"]
    by_family = {}
    for family, language in sorted(
        {(row["family"], row["language"]) for row in active}
    ):
        cases = [
            row
            for row in active
            if row["family"] == family and row["language"] == language
        ]
        by_family[family + "/" + language] = {
            "completed": len(cases),
            "classifications": dict(Counter(row["classification"] for row in cases)),
        }
    return {
        "schema_version": "sarj-system-verification-report-v1",
        "complete": all(g["expected"] == g["completed"] for g in by_group.values())
        and not errors,
        "planned_trials": sum(g["expected_trials"] for g in plan["groups"]),
        "completed_trials": len(rows),
        "groups": by_group,
        "active_benchmark": {
            "versions_completed": len(active),
            "underlying_cases_observed": len(
                {row["underlying_case_id"] for row in active}
            ),
            "by_family_language": by_family,
        },
        "receipt_errors": errors,
        "human_validation": "pending",
        "trials": rows,
    }


def write_report(output, report_path=None):
    output = Path(output)
    result = collect(output)
    (output / "results.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    )
    lines = [
        "# Full system verification before human review",
        "",
        f"Completed {result['completed_trials']} / {result['planned_trials']} planned trials. Complete: {result['complete']}.",
        "",
        "Engineering controls, active benchmark runs, legacy diagnostics and simulator calibration are separate populations. Pending semantic checks are not passes.",
        "",
        "| Group | Population | Completed / planned | Actual classifications |",
        "| --- | --- | ---: | --- |",
    ]
    for group_id, group in result["groups"].items():
        values = (
            "; ".join(
                f"{key}: {value}" for key, value in group["classifications"].items()
            )
            or "Not executed yet"
        )
        lines.append(
            f"| {group_id} | {group['population']} | {group['completed']}/{group['expected']} | {values} |"
        )
    lines += [
        "",
        "## Active benchmark by task and language",
        "",
        "| Family / language | Completed | Actual classifications |",
        "| --- | ---: | --- |",
    ]
    for key, row in result["active_benchmark"]["by_family_language"].items():
        values = "; ".join(
            f"{name}: {count}" for name, count in row["classifications"].items()
        )
        lines.append(f"| {key} | {row['completed']} | {values} |")
    lines += [
        "",
        "## Interpretation",
        "",
        "- A deterministic pass establishes the declared verifiable checks; it does not approve translation or clinical/pedagogical validity.",
        "- Education responses with no known deterministic failure remain pending semantic review.",
        "- Simulator/protocol/provider/grader problems are reported separately from evaluated-model failures.",
        "- A learner-path mismatch needs inspection of the tutor and interpreter traces before attributing blame.",
        "- Legacy team model runs use scripted users; their language-matching limitations can confound outcomes. They are regression diagnostics, not the active benchmark.",
        "",
        "Exact model/configuration/code/data hashes: each group's experiment.json. Every trial has record.json, evaluation.json and a review template.",
        "",
        f"Private raw receipts and results: `{output}`. Never send full records to the evaluated model.",
    ]
    text = "\n".join(lines) + "\n"
    (output / "REPORT.md").write_text(text)
    if report_path:
        report_path = Path(report_path)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(text)
    return result
