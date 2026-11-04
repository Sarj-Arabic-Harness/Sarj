"""Preflight or run all ten frozen Sarj tasks sequentially, with no retries."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

from transaction_session import ROOT, verify_sources
from runtime.catalog import list_profiles
from transport_stage1 import write_json


def read_optional(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def run_category(summary, evaluation):
    """Report capacity/serving stops without turning them into task failures."""
    status = (summary.get("termination") or {}).get("status")
    if status == "context_limit":
        return "context_limit_unscored"
    if status == "output_truncated":
        return "output_limit_unscored"
    if not summary:
        return "no_run_summary"
    if summary.get("evaluation_eligible") is not True:
        return "serving_or_recording_error_unscored"
    if status == "final":
        return "completed_review_pending" if evaluation.get("task_success") is None else "completed_scored"
    return "model_or_task_stop"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-config", type=Path, required=True)
    parser.add_argument("--server-record", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    verify_sources()
    tasks = [p["task"]["task_id"] for p in list_profiles()]
    if len(tasks) != 10 or len(set(tasks)) != 10:
        raise ValueError("Expected exactly the ten reviewed pilot tasks")
    args.output_root.mkdir(parents=True, exist_ok=False)
    rows = []
    manifest = {"created_at": datetime.now(timezone.utc).isoformat(),
                "mode": "live" if args.run else "offline_preflight", "tasks": tasks,
                "automatic_retries": 0, "trials_per_task": 1,
                "model_config": str(args.model_config.resolve()),
                "server_record": str(args.server_record.resolve()),
                "all_tasks_attempted": False, "results": rows}
    write_json(args.output_root / "batch.json", manifest)
    try:
        for index, task in enumerate(tasks, 1):
            print(f"\n===== Task {index}/10: {task} =====", flush=True)
            task_root = args.output_root / task
            task_root.mkdir()
            command = [sys.executable, "-u", str(ROOT / "run_transaction.py"),
                       "--task", task, "--model-config", str(args.model_config.resolve()),
                       "--server-record", str(args.server_record.resolve()),
                       "--output-root", str(task_root.resolve())]
            if args.run:
                command.append("--run")
            write_json(task_root / "command.json", command)
            with (task_root / "console.log").open("w", encoding="utf-8") as log:
                child = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE,
                                         stderr=subprocess.STDOUT, text=True, bufsize=1)
                try:
                    for line in child.stdout:
                        print(line, end="", flush=True)
                        log.write(line)
                        log.flush()
                    code = child.wait()
                except BaseException:
                    child.terminate()
                    try:
                        child.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        child.kill()
                        child.wait()
                    raise
            runs = list(task_root.glob(task + "-*/summary.json"))
            summary = read_optional(runs[0]) if len(runs) == 1 else {}
            evaluation = read_optional(runs[0].parent / "evaluation.json") if len(runs) == 1 else {}
            rows.append({"task_id": task, "exit_code": code,
                         "record_directory": str(runs[0].parent) if len(runs) == 1 else None,
                         "termination": summary.get("termination"),
                         "run_category": run_category(summary, evaluation),
                         "evaluation_status": evaluation.get("evaluation_status", "not_available"),
                         "task_success": evaluation.get("task_success"),
                         "check_results": {k: v.get("passed") for k, v in evaluation.get("checks", {}).items()},
                         "model_calls": summary.get("model_calls"),
                         "tool_calls": summary.get("tool_calls"),
                         "user_turns": summary.get("user_turns"),
                         "agent_usage": summary.get("agent_usage"),
                         "interpreter_usage": summary.get("interpreter_usage")})
            write_json(args.output_root / "batch.json", manifest)
            if not args.run and code:
                print("Preflight failed; no live run started.", flush=True)
                return 3
        manifest["all_tasks_attempted"] = True
        manifest["human_review"] = "pending" if args.run else "not_applicable"
    finally:
        write_json(args.output_root / "batch.json", manifest)
    print("\nBatch records:", args.output_root, flush=True)
    if args.run:
        print("Task                 Termination                 Category / Evaluation", flush=True)
        for row in rows:
            termination = (row["termination"] or {}).get("status", "missing_record")
            print(f"{row['task_id']:20} {termination:27} {row['run_category']} / {row['evaluation_status']}", flush=True)
        print("No overall success rate is assigned while human checks remain pending.", flush=True)
    return 0 if all(r["exit_code"] == 0 for r in rows) else 2


if __name__ == "__main__":
    raise SystemExit(main())
