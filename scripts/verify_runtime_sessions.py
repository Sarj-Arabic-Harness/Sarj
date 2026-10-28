#!/usr/bin/env python3
"""Compare the pre-refactor local runner with all paired positive/negative controls.

The baseline root must be a trusted local backup containing runtime/runner.py.
No baseline snapshot or source task is rewritten. These are engineering runs.
"""
import argparse
from collections import Counter
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from examples.curated_control import action
from integrations.curated.pack import register
from runtime.packs import PackRegistry


def comparable(record):
    result = {
        key: deepcopy(record[key])
        for key in (
            "termination",
            "error",
            "initial_state",
            "final_state",
            "final_response",
            "digests",
        )
    }
    result["trace"] = [
        {
            k: deepcopy(v)
            for k, v in event.items()
            if k not in {"timestamp", "elapsed_seconds"}
        }
        for event in record["trace"]
    ]
    result["metrics"] = {
        k: deepcopy(v) for k, v in record["metrics"].items() if k != "wall_seconds"
    }
    return result


def verify(baseline_root):
    path = Path(baseline_root).resolve(strict=True) / "runtime/runner.py"
    spec = importlib.util.spec_from_file_location("sarj_pre_session_runner", path)
    before = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(before)
    registry = PackRegistry()
    register(registry, ROOT)
    rows = []
    for language in ("en", "ar"):
        pack = registry.get("sarj-curated-" + language)
        for task in pack.tasks():
            for mode in ("positive", "negative"):
                control = lambda view: action(view, mode)
                original = before.run_task(task, control, ROOT, bindings=pack.bindings)
                current = pack.run(task, control)
                if comparable(original) != comparable(current):
                    raise AssertionError(
                        "Runtime parity failed: " + task["task_id"] + "/" + mode
                    )
                old_grade, new_grade = pack.grade(task, original), pack.grade(
                    task, current
                )
                for field in (
                    "checks",
                    "task_success",
                    "status",
                    "native_medagent_verifier",
                ):
                    if old_grade[field] != new_grade[field]:
                        raise AssertionError(
                            "Grader parity failed: " + task["task_id"] + "/" + field
                        )
                rows.append(
                    {
                        "task_id": task["task_id"],
                        "family": task["domain_context"]["pilot_family"],
                        "language": language,
                        "control": mode,
                        "parity": True,
                        "grading_status": new_grade["status"],
                        "task_success": new_grade["task_success"],
                    }
                )
    return {
        "status": "pass",
        "purpose": "engineering_control_not_model_performance",
        "compared_trials": len(rows),
        "actual_executions": 2 * len(rows),
        "families": dict(Counter(r["family"] for r in rows)),
        "semantic_review": "pending",
        "trials": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = verify(args.baseline_root)
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
        out.write("\n")
    print(json.dumps({k: v for k, v in result.items() if k != "trials"}, indent=2))
