"""Regrade submitted reviews and summarize one completed experiment offline."""
from collections import Counter, defaultdict
import json
from pathlib import Path

from evaluation.check_functions import digest
from runtime.adapters import strict_json
from runtime.experiments import grade_record, verify_retained_artifacts


def counts(rows):
    totals = Counter("passed" if grade["task_success"] is True else "failed" if grade["task_success"] is False
                     else grade["status"] for grade in rows)
    if totals.keys() - {"passed", "failed", "pending_review", "unscored"}:
        raise ValueError("Unknown grading outcome")
    scored = totals["passed"] + totals["failed"]
    kinds = Counter(row.get("execution_kind", "unrecorded") for row in rows)
    report_rate = scored and not totals["pending_review"] and set(kinds) == {"evaluated_agent"}
    return {"trials": len(rows), "passed": totals["passed"], "failed": totals["failed"],
            "pending_review": totals["pending_review"], "unscored": totals["unscored"],
            "scored_denominator": scored, "execution_kinds": dict(kinds),
            "pass_rate_among_scored": totals["passed"] / scored if report_rate else None}


def reviewed_run(folder, submissions, registry):
    folder = Path(folder).resolve(strict=True)
    summary = json.loads((folder / "summary.json").read_bytes())
    experiment = json.loads((folder / "experiment.json").read_bytes())
    if summary["experiment_id"] != experiment["experiment_id"] or summary["trials"] != summary["planned_trials"]:
        raise ValueError("Review requires a complete experiment with matching metadata")
    latest = {}
    for attempt in summary["attempts"]:
        key = (attempt["pack_id"], attempt["task_id"], attempt["trial"])
        if key not in latest or attempt["attempt"] > latest[key]["attempt"]:
            latest[key] = attempt
    if len(latest) != summary["planned_trials"]:
        raise ValueError("Trial inventory differs from the study plan")
    config = experiment["config"]
    if config.get("task_ids"):
        expected = {(task_id, trial) for task_id in config["task_ids"]
                    for trial in range(1, config["trials_per_task"] + 1)}
        if expected != {(task, trial) for _, task, trial in latest}:
            raise ValueError("Trial identities differ from the configured cohort")
    submitted = {}
    if submissions is not None:
        directory = Path(submissions)
        if not directory.is_dir():
            raise ValueError("Review submissions must be a directory")
        submitted = {p.stem: p for p in directory.glob("*.json")}
        if not submitted:
            raise ValueError("No submitted review files found")
    unexpected = submitted.keys() - {a["run_id"] for a in latest.values()}
    if unexpected:
        raise ValueError("Submission is for an unknown trial or a superseded retry")
    grades, domains, reviewed = [], defaultdict(list), {}
    for (pack_id, task_id, trial), attempt in latest.items():
        location = (folder / attempt["path"]).resolve(strict=True)
        if not location.is_relative_to(folder):
            raise ValueError("Attempt path escapes experiment")
        original = json.loads((location / "evaluation.json").read_bytes())
        run_id = attempt["run_id"]
        if (original["run_id"], original["pack_id"], original["task_id"], original["trial_index"],
                original["attempt_index"]) != (run_id, pack_id, task_id, trial, attempt["attempt"]):
            raise ValueError("Recorded evaluation differs from the trial inventory")
        checkpoint = location / "complete.json"
        marker = json.loads(checkpoint.read_bytes()) if checkpoint.exists() else None
        if marker is not None and digest(original) != marker["evaluation_sha256"]:
            raise ValueError("Original evaluation differs from its checkpoint")
        grade = original
        if run_id in submitted:
            if original["status"] != "pending_review":
                raise ValueError("Only pending trials accept retrospective reviews")
            record = json.loads((location / "record.json").read_bytes())
            if (record["run_id"] != run_id or record["task_id"] != task_id or record["pack_id"] != pack_id
                    or (marker is not None and digest(record) != marker["record_sha256"])):
                raise ValueError("Submitted review has a mismatched attempt")
            verify_retained_artifacts(record, location)
            review = strict_json(submitted[run_id].read_text(encoding="utf-8"))
            if "reviews" in review and not any(r.get("decisions") or r.get("quality") for r in review["reviews"]):
                raise ValueError(f"No human judgments submitted for {run_id}")
            grade = grade_record(registry.get(pack_id), record["task_snapshot"], record, review)
            native_review = grade.get("native_evaluation", {}).get("review_provenance", {})
            identified = grade.get("reviewers") or native_review.get("kind") == "human"
            if grade["termination"] == "evaluator_error" or not identified:
                raise ValueError(f"Invalid or empty human review for {run_id}")
            reviewed[run_id] = {"submission_sha256": digest(review), "evaluation": grade}
        grades.append(grade)
        domains[grade["domain"]].append(grade)
    return {"experiment_id": experiment["experiment_id"], "model": experiment["config"]["agent"].get("model"),
            "original_summary_sha256": digest(summary), "outcomes": counts(grades),
            "by_domain": {domain: counts(rows) for domain, rows in domains.items()}, "reviewed": reviewed}
