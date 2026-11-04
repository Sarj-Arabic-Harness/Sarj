#!/usr/bin/env python3
"""Compare current public contracts and pending evaluations with pre-cleanup hashes.

Read-only, no API calls. This is a regression probe against retained records,
not permission to grade historical experiments with a newer checkout.
"""
from contextlib import nullcontext
import hashlib
import importlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from evaluation.evaluate import evaluate_run


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify():
    baseline = read(Path(__file__).with_name("regression_baseline.json"))
    manifest = read(ROOT / "domains/government/scenarios/manifest.json")
    failures = []
    checked_files = 0
    conditions_checked = 0
    evaluations_checked = 0
    for entry in manifest["tasks"]:
        task_id = entry["task_id"]
        if task_id not in baseline["tasks"]:
            continue  # Later tasks do not retroactively enter this ten-task audit.
        before = baseline["tasks"][task_id]
        module = entry["path"].replace("/", ".")
        conditions = importlib.import_module(module + ".conditions")
        tools = importlib.import_module(module + ".tools")
        checks = importlib.import_module(module + ".checks")
        corpus = tools.trusted_corpus()
        if len(corpus["documents"]) != before["source_documents"]:
            failures.append(task_id + ": source document count changed")
        for relative, expected in before["content_sha256"].items():
            if relative in baseline["documented_content_exceptions"]:
                expected_after = baseline["documented_content_exceptions"][relative]["after_sha256"]
                if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != expected_after:
                    failures.append("Documented protocol-note update changed: " + relative)
                continue
            checked_files += 1
            if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != expected:
                failures.append("Task/source/reference content changed: " + relative)
        report = read((ROOT / entry["pilot_report_ref"]).with_suffix(".json"))
        pair = ROOT / report.get("pair_path", report.get("pair"))
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            if digest(trial.public_view()) != before["public_view_sha256"][language]:
                failures.append(task_id + "/" + language + ": public input changed")
            if digest(conditions.condition_metadata(language)) != before["condition_sha256"][language]:
                failures.append(task_id + "/" + language + ": condition metadata changed")
            conditions_checked += 1
            episode = pair / language
            record = read(episode / "record.json")
            context = checks.artifact_context(episode) if hasattr(checks, "artifact_context") else nullcontext()
            with context:
                result = evaluate_run(record)
            if digest(result) != baseline["current_code_evaluation_sha256"][task_id + "/" + language]:
                failures.append(task_id + "/" + language + ": regression evaluation changed")
            evaluations_checked += 1
    if set(baseline["tasks"]) - {entry["task_id"] for entry in manifest["tasks"]}:
        failures.append("An original reviewed task is no longer registered")
    return {"kind": "before_after_software_regression_not_model_rescoring",
            "base_commit": baseline["base_commit"],
            "tasks": len(baseline["tasks"]), "public_inputs_and_conditions_checked": conditions_checked,
            "current_code_evaluations_compared": evaluations_checked,
            "original_task_source_reference_files_checked": checked_files,
            "documentation_only_exception": baseline["documented_content_exceptions"],
            "failures": failures, "passed": not failures,
            "model_API_calls": 0, "human_reviews": 0}


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["passed"] else 1)
