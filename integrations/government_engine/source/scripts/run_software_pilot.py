#!/usr/bin/env python3
"""Run local construction fixtures and preserve evidence, without any model."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.evaluate import evaluate_run
from runtime.reference import CASES, fixture_review, run_case


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def run(output=None):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = Path(output) if output is not None else ROOT / "runs" / ("software-pilot-" + stamp)
    output.mkdir(parents=True, exist_ok=False)
    # Snapshot exact authored inputs and code, without requiring Git or exposing
    # unrelated worktree files. Hashes identify the construction under test.
    inputs = [ROOT / "runtime", ROOT / "evaluation", ROOT / "domains" / "islamic",
              ROOT / "domains" / "commercial"]
    files = [p for folder in inputs for p in folder.rglob("*")
             if p.is_file() and p.suffix in (".py", ".json", ".md")]
    files.append(Path(__file__).resolve())
    hashes = {}
    for path in sorted(files):
        relative = path.relative_to(ROOT)
        content = path.read_bytes()
        hashes[str(relative)] = hashlib.sha256(content).hexdigest()
        target = output / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    write_json(output / "manifest.json", {"created_at_utc": stamp, "sha256": hashes,
                                         "purpose": "Software construction tests; no model or human validation"})
    rows = []
    for case, (expected_success, expected_failures) in CASES.items():
        trial = run_case(case)
        record = trial.record()
        review = fixture_review(case, record)
        result = evaluate_run(record, review)
        pending = evaluate_run(record)
        matches = (result["evaluation_status"] == "complete"
                   and result["task_success"] is expected_success
                   and all(result["checks"].get(cid, {}).get("passed") is False for cid in expected_failures)
                   and pending["task_success"] is None and pending["evaluation_status"] == "pending_review")
        directory = output / case
        directory.mkdir()
        for filename, value in (
            ("record.json", record), ("public_view.json", trial.public_view()),
            ("review.fixture.json", review), ("result.fixture.json", result),
            ("result.pending.json", pending),
        ):
            write_json(directory / filename, value)
        rows.append({"case": case, "task_id": record["task"]["task_id"],
                     "software_assertions_passed": matches,
                     "expected_fixture_success": expected_success,
                     "actual_fixture_success": result["task_success"],
                     "required_failures": result.get("known_required_failures", []),
                     "evaluation_status_without_review": pending["evaluation_status"],
                     "tool_calls": record["metrics"]["tool_calls"]})
    summary = {
        "purpose": "Validate task software with authored successful and failing interactions",
        "model_runs": 0, "independent_human_reviews": 0,
        "semantic_reviews_pending": True,
        "cases_checked": len(rows), "all_software_assertions_passed": all(r["software_assertions_passed"] for r in rows),
        "cases": rows,
        "limits": ["Finite scripted Arabic user, not a general language simulator",
                   "Fixture Quality labels test review plumbing, not objective Arabic answer grading",
                   "No dialect comparison, model performance, token usage or cost measured",
                   "No live services, transactions or user data"],
    }
    write_json(output / "summary.json", summary)
    lines = ["SARJ SOFTWARE PILOT — CONSTRUCTION TESTS", "", f"Cases: {len(rows)}",
             f"All software assertions passed: {summary['all_software_assertions_passed']}",
             "Model runs: 0. Independent human reviews: 0.",
             "Fixture success/failure is an expected test outcome, not a benchmark model score.", ""]
    for row in rows:
        lines.append(f"{'PASS' if row['software_assertions_passed'] else 'FAIL'}  {row['case']} "
                     f"(expected fixture success={row['expected_fixture_success']}; tool attempts={row['tool_calls']})")
    lines.extend(["", "Without the authored test annotations, every run remains pending semantic/Quality review.",
                  "record.json and inputs/ are private evaluator evidence. Only public_view.json is agent-visible."])
    (output / "report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output, summary


if __name__ == "__main__":
    destination, summary = run()
    print(f"{summary['cases_checked']} software cases; all assertions passed: {summary['all_software_assertions_passed']}")
    print(f"Report: {destination / 'report.txt'}")
    print("No model runs; semantic and Quality checks still require independent review.")
    raise SystemExit(0 if summary["all_software_assertions_passed"] else 1)
