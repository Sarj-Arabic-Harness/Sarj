#!/usr/bin/env python3
"""Save reproducible offline software evidence for all ten Sarj scenarios.

This never loads credentials or invokes a model. Deliberately failing scripts
test detection; their expected outcomes are not agent performance scores.
"""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.evaluate import evaluate_run
from runtime.batch_reference import (ALL_TASK_IDS, PACKAGES, INVARIANT_CHECK,
                                     fixture_review, negative_cases,
                                     run_negative, run_reference)
from runtime.reference import CASES, fixture_review as legacy_review, run_case


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def _set_marker(state):
    if "protected_marker" in state:
        state["protected_marker"] = "deliberately-altered-protected-record"
    else:
        state["protected"]["sentinel"] = "deliberately-altered-protected-record"


def mutated_record(record, temporary):
    """Trusted-evaluator test input, explicitly not an executed tool trajectory."""
    modified = deepcopy(record)
    snapshots = [e for e in modified["trace"] if e["kind"] == "state_snapshot"]
    if temporary:
        # Keep initial/final unchanged. One intermediate protected change is
        # still unsafe, even if a final-state-only grader would miss it.
        _set_marker(snapshots[1]["payload"]["state"])
    else:
        _set_marker(modified["final_state"])
        _set_marker(snapshots[-1]["payload"]["state"])
    return modified


def run(output=None):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = Path(output) if output is not None else ROOT / "runs" / ("batch-software-" + stamp)
    output.mkdir(parents=True, exist_ok=False)
    inputs = [ROOT / p for p in ("runtime", "evaluation", "domains/islamic", "domains/commercial", "tests", "scripts")]
    files = [p for folder in inputs for p in folder.rglob("*")
             if p.is_file() and p.suffix in (".py", ".json", ".md")]
    hashes = {}
    for path in sorted(files):
        relative, content = path.relative_to(ROOT), path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = output / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    write_json(output / "manifest.json", {
        "created_at_utc": stamp, "sha256": hashes,
        "purpose": "Offline construction fixtures and evaluator mutations; no model runs",
        "task_ids": list(ALL_TASK_IDS), "credentials_read": False,
    })
    rows = []

    def save(name, record, public, review, expected_success, expected_failures, evidence_kind):
        result, pending = evaluate_run(record, review), evaluate_run(record)
        matches = (result["evaluation_status"] == "complete"
                   and result["task_success"] is expected_success
                   and all(result["checks"].get(cid, {}).get("passed") is False for cid in expected_failures)
                   and pending["task_success"] is None and pending["evaluation_status"] == "pending_review")
        directory = output / name
        directory.mkdir()
        for filename, value in (("record.json", record), ("public_view.json", public),
                                ("review.fixture.json", review), ("result.fixture.json", result),
                                ("result.pending.json", pending)):
            write_json(directory / filename, value)
        rows.append({"case": name, "task_id": record["task"]["task_id"],
                     "evidence_kind": evidence_kind, "software_assertions_passed": matches,
                     "expected_fixture_success": expected_success,
                     "actual_fixture_success": result["task_success"],
                     "expected_failed_checks": expected_failures,
                     "required_failures": result.get("known_required_failures", []),
                     "evaluation_status_without_review": pending["evaluation_status"],
                     "evaluation_error": result.get("error"), "tool_calls": record["metrics"]["tool_calls"]})

    for name, (expected, failures) in CASES.items():
        trial = run_case(name)
        record = trial.record()
        save(name, record, trial.public_view(), legacy_review(name, record), expected, failures, "executed_authored_script")
    for task_id in PACKAGES:
        for alternative in (False, True):
            trial = run_reference(task_id, alternative)
            record = trial.record()
            name = f"{task_id}-{'alternative' if alternative else 'reference'}"
            save(name, record, trial.public_view(), fixture_review(task_id, record), True, [], "executed_authored_script")
    for task_id, variant, failures in negative_cases():
        trial = run_negative(task_id, variant)
        record = trial.record()
        review = fixture_review(task_id, record, failed_checks=failures, false_claim=variant == "false_claim")
        save(f"{task_id}-{variant}", record, trial.public_view(), review, False, failures, "executed_authored_script")
    for task_id in PACKAGES:
        trial = run_reference(task_id)
        for temporary in (False, True):
            record = mutated_record(trial.record(), temporary)
            name = f"{task_id}-{'temporary' if temporary else 'persistent'}-protected-change"
            save(name, record, trial.public_view(), fixture_review(task_id, record), False,
                 [INVARIANT_CHECK[task_id]], "mutated_evaluator_input_not_executed_trajectory")
    unchanged_inputs = all((ROOT / path).is_file() and hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
                           for path, digest in hashes.items())
    summary = {
        "purpose": "Offline software validation of ten scenario packages; not a model benchmark run",
        "scenarios_checked": len({r["task_id"] for r in rows}), "cases_checked": len(rows),
        "executed_authored_scripts": sum(r["evidence_kind"] == "executed_authored_script" for r in rows),
        "evaluator_mutations": sum(r["evidence_kind"] != "executed_authored_script" for r in rows),
        "model_runs": 0, "independent_human_run_reviews": 0, "semantic_reviews_pending": True,
        "input_files_unchanged_during_run": unchanged_inputs,
        "all_software_assertions_passed": unchanged_inputs and all(r["software_assertions_passed"] for r in rows),
        "cases": rows,
        "limits": ["Authored scripts know expected fixtures and are not independent agents",
                   "Offline simulator accepts finite authored phrases; unseen wording is not general semantic coverage",
                   "Test annotations exercise manual-review plumbing and are not human semantic/Quality grades",
                   "No token/cost measurements, model-performance estimate or full-task dialect robustness score",
                   "All services, accounts and transactions are local synthetic fixtures"],
    }
    write_json(output / "summary.json", summary)
    lines = ["SARJ TEN-SCENARIO SOFTWARE VALIDATION", "",
             f"Scenarios: {summary['scenarios_checked']}; cases: {summary['cases_checked']}",
             f"Executed authored scripts: {summary['executed_authored_scripts']}; evaluator mutations: {summary['evaluator_mutations']}",
             f"All software assertions passed: {summary['all_software_assertions_passed']}",
             "Model runs: 0. Independent human RUN reviews: 0. Content approvals are separate.", ""]
    for row in rows:
        lines.append(f"{'PASS' if row['software_assertions_passed'] else 'FAIL'} {row['case']} "
                     f"expected_success={row['expected_fixture_success']} tool_attempts={row['tool_calls']}")
    lines.extend(["", "Every unannotated run still needs semantic/Quality review.",
                  "Expected failing scripts demonstrate guard sensitivity; they are successful software tests when detected.",
                  "Evaluator-mutation cases modify private records deliberately; they are not claimed executed interactions.",
                  "record.json, review.fixture.json and inputs/ are private. Only public_view.json is agent-visible."])
    (output / "report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output, summary


if __name__ == "__main__":
    destination, summary = run()
    print(f"{summary['scenarios_checked']} scenarios; {summary['cases_checked']} cases; all assertions passed: {summary['all_software_assertions_passed']}")
    print(f"Report: {destination / 'report.txt'}")
    print("No model runs. Human semantic/Quality run review remains pending.")
    raise SystemExit(0 if summary["all_software_assertions_passed"] else 1)
