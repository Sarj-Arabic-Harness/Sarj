"""CLI for deterministic reference replay and authored negative trajectories."""

import argparse
import json
from pathlib import Path
from .engine import replay


def load_tasks(path=None):
    source = Path(path) if path else Path(__file__).with_name("tasks.json")
    data = json.loads(source.read_text(encoding="utf-8"))
    if data.get("format_version") != 1 or not isinstance(data.get("tasks"), list):
        raise ValueError("Expected format_version 1 and a tasks list")
    ids = [task["id"] for task in data["tasks"]]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate task identifiers")
    return data["tasks"]


def main():
    parser = argparse.ArgumentParser(description="Educational synthetic Sarj reference replay; no LLM calls.")
    parser.add_argument("--all", action="store_true", help="Run all reference trajectories (default).")
    parser.add_argument("--task", help="Run one task identifier.")
    parser.add_argument("--tasks-file", help="Use a different author-controlled JSON fixture file.")
    parser.add_argument("--negatives", action="store_true", help="Also verify authored failing trajectories are rejected.")
    parser.add_argument("--trace-dir", type=Path, help="Write trusted diagnostic JSON, including private expected results; do not expose to agents.")
    args = parser.parse_args()
    tasks = load_tasks(args.tasks_file)
    if args.task:
        tasks = [task for task in tasks if task["id"] == args.task]
        if not tasks:
            parser.error("Unknown task identifier")
    if args.trace_dir:
        args.trace_dir.mkdir(parents=True, exist_ok=True)
    ok = 0
    failures = []
    negative_count = 0
    for task in tasks:
        env, result = replay(task)
        print(f"{'PASS' if result['success'] else 'FAIL'} {task['id']}: {task['title']} ({result['attempts']} calls)")
        if result["success"]:
            ok += 1
        else:
            failures.append({"task": task["id"], "kind": "reference", "result": result})
            for error in result["errors"]:
                print(f"  {error}")
        if args.trace_dir:
            payload = {"notice": "Trusted author diagnostics; not agent input", "grade": result,
                       "expected": task["expected"], "diagnostics": env.diagnostic_snapshot()}
            (args.trace_dir / f"{task['id']}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        if args.negatives:
            for negative in task.get("negatives", []):
                negative_count += 1
                _, bad = replay(task, negative["steps"])
                rejected = not bad["success"]
                print(f"  {'REJECTED' if rejected else 'UNEXPECTED PASS'} negative: {negative['name']}")
                if not rejected:
                    failures.append({"task": task["id"], "kind": "negative_passed", "name": negative["name"]})
    print(f"References passed: {ok}/{len(tasks)}; negative trajectories checked: {negative_count}.")
    print("These are executable teaching examples, not a validated benchmark or model evaluation.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
