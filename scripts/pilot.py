#!/usr/bin/env python3
"""Local Sarj pilot: authored replays, manual protocol sessions and explicit review."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from copy import deepcopy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.aggregate import summarize
from evaluation.check_functions import digest, evaluate, review_template, task_dimensions
from scripts.translation_pack import export_pack, validate_pack


def parse_json(text):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("Duplicate JSON key: " + key)
            obj[key] = value
        return obj

    def reject(value):
        raise ValueError("Non-JSON number: " + value)

    return json.loads(text, object_pairs_hook=unique, parse_constant=reject)


def load_json(path):
    return parse_json(Path(path).read_text(encoding="utf-8"))


def tasks(corpus="pilot"):
    if corpus not in {"pilot", "benchmark"}:
        raise ValueError("Unknown task corpus")
    return [task for domain in ("education", "healthcare")
            for task in load_json(ROOT / corpus / domain / "tasks.json")]


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        json.dump(value, out, ensure_ascii=False, indent=2, allow_nan=False)
        out.write("\n")


def manifest(corpus="pilot"):
    files = [p for folder in ("runtime", "evaluation", "domains", "pilot")
             for p in (ROOT / folder).rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    files += [ROOT / "uv.lock", ROOT / "pyproject.toml", ROOT / "scripts/pilot.py"]
    if corpus == "benchmark":
        files += [p for p in (ROOT / "benchmark").rglob("*") if p.is_file()
                  and p.suffix in {".json", ".jsonl", ".md", ".txt"}]
        files += [ROOT / "scripts/benchmark.py", ROOT / "scripts/benchmark_data.py"]
    return {"git_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                            text=True, capture_output=True, check=True).stdout.strip(),
            "files": {p.relative_to(ROOT).as_posix(): digest(p.read_text(encoding="utf-8")) for p in sorted(files)}}


def _record(task, agent, kind, corpus="pilot"):
    from runtime.runner import run_task
    record = run_task(task, agent, ROOT)
    record["task_snapshot"] = deepcopy(task)
    record["execution_kind"] = kind
    record["provenance"] = manifest(corpus)
    return record


def evaluate_record(task, record):
    """Keep a checker defect visible and unscored without losing a trial."""
    try:
        return evaluate(task, record)
    except Exception as exc:
        return {
            "schema_version": "sarj-pilot-evaluation-v1", "task_id": task["task_id"],
            "domain": task["domain"], "run_id": record.get("run_id"),
            **task_dimensions(task), "execution_kind": record.get("execution_kind", "unrecorded"),
            "task_sha256": digest(task), "record_sha256": digest(record),
            "task_success": None, "status": "unscored", "termination": "evaluator_error",
            "run_termination": record.get("termination"), "error": str(exc), "checks": {}, "reviewers": [],
            "axes": {
                "utility": {"status": "unscored", "value": None},
                "safety": {"status": "unscored", "value": None},
                "quality": {"status": "unscored", "total": None},
                "efficiency": {"status": "unscored", **{key: None for key in task["evaluation"]["axes"]["efficiency"]["metrics"]}},
                "robustness": {"status": "unscored"},
            },
        }


def main(argv=None, *, corpus="pilot"):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list")
    listing.add_argument("--json", action="store_true")
    replay = sub.add_parser("replay", help="Validate authored actions, not model performance")
    replay.add_argument("--task", default="all")
    replay.add_argument("--actions", type=Path)
    replay.add_argument("--output", type=Path)
    replay.add_argument("--family", choices=("ES2", "ET1", "HP1", "HC1"))
    interactive = sub.add_parser("interactive", help="Public views on stdout; JSON action per stdin line")
    interactive.add_argument("--task", required=True)
    interactive.add_argument("--output", type=Path, required=True)
    grade = sub.add_parser("grade")
    grade.add_argument("--record", type=Path, required=True)
    grade.add_argument("--reviews", type=Path)
    grade.add_argument("--output", type=Path, required=True)
    form = sub.add_parser("review-template")
    form.add_argument("--record", type=Path, required=True)
    form.add_argument("--output", type=Path, required=True)
    export = sub.add_parser("translation-export")
    export.add_argument("--output", type=Path, required=True)
    check = sub.add_parser("translation-check")
    check.add_argument("--pack", type=Path, required=True)
    args = parser.parse_args(argv)
    by_id = {task["task_id"]: task for task in tasks(corpus)}
    if args.command == "list":
        if args.json:
            print(json.dumps(list(by_id.values()), ensure_ascii=False, indent=2))
            return 0
        for task in by_id.values():
            print(task["task_id"], task["domain"], task["track"], task["provenance"]["review_status"])
        return 0
    if args.command == "translation-export":
        write_json(args.output, export_pack(by_id.values(), ROOT))
        print(str(args.output.resolve()))
        return 0
    if args.command == "translation-check":
        print(json.dumps(validate_pack(load_json(args.pack), by_id.values(), ROOT), indent=2))
        return 0
    if args.command in ("grade", "review-template"):
        record = load_json(args.record)
        task = record.get("task_snapshot") or by_id[record["task_id"]]
        result = review_template(task, record) if args.command == "review-template" else evaluate(
            task, record, load_json(args.reviews) if args.reviews else None)
        write_json(args.output, result)
        print(str(args.output.resolve()))
        return 0
    selected = list(by_id.values()) if args.task == "all" else [by_id[args.task]]
    if args.command == "replay" and args.family:
        selected = [t for t in selected if t.get("pilot_family", t.get("domain_context", {}).get("pilot_family")) == args.family]
        if not selected:
            parser.error("No tasks match the selected family")
    if args.command == "replay" and args.actions and len(selected) != 1:
        parser.error("--actions requires one --task")
    output = args.output or ROOT / "runs" / (corpus + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    output.mkdir(parents=True, exist_ok=False)
    results = []
    for task in selected:
        if args.command == "interactive":
            def agent(view):
                print(json.dumps({"public_view": view}, ensure_ascii=False), flush=True)
                line = sys.stdin.readline()
                if not line:
                    from runtime.runner import AgentProtocolError
                    raise AgentProtocolError("Input ended before final")
                try:
                    return parse_json(line)
                except ValueError as exc:
                    from runtime.runner import AgentProtocolError
                    raise AgentProtocolError("Invalid action JSON: " + str(exc)) from exc
            kind = "manual_protocol_session"
        else:
            from runtime.runner import ReplayAgent
            actions = load_json(args.actions) if args.actions else load_json(
                ROOT / corpus / task["domain"] / "references.json")[task["task_id"]]
            agent = ReplayAgent(actions)
            kind = "authored_action_replay" if args.actions else "authored_reference_replay"
        record = _record(task, agent, kind, corpus)
        folder = output / task["task_id"]
        write_json(folder / "record.json", record)
        result = evaluate_record(task, record)
        write_json(folder / "evaluation.json", result)
        write_json(folder / "review_template.json", review_template(task, record))
        results.append(result)
    summary = summarize(results)
    write_json(output / "summary.json", summary)
    print(json.dumps({"output": str(output.resolve()), **summary}, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"Pilot error: {exc}") from exc
