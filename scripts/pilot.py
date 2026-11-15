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


def legacy_main(argv=None, *, corpus="pilot"):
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


PILOT_PLUGINS = {
    "sarj-pilot-native-ar": "integrations.pilot_native.pack:register",
    "sarj-pilot-curation-ar": "integrations.pilot_curation.pack:register",
    "sarj-pilot-government-ar": "integrations.pilot_government.bridge:register",
    "sarj-pilot-agent40-ar": "integrations.pilot_data.pack:register",
}
PILOT_DOMAINS = {"education", "healthcare", "islamic", "commercial", "government"}


def pilot_catalog(root=ROOT):
    """List selected identities without loading missing clinical/private state."""
    from collections import Counter
    selection = load_json(Path(root) / "configs/pilot100/selection.json")
    rows = selection["tasks"]
    counts = Counter(row["domain"] for row in rows)
    if (len(rows) != 100 or len({row["task_id"] for row in rows}) != 100
            or counts != Counter({domain: 20 for domain in PILOT_DOMAINS})):
        raise ValueError("Pilot selection must preserve 100 unique tasks, 20 per domain")
    return rows


def pilot_pack_id(row):
    if row["domain"] in {"education", "healthcare"}:
        return "sarj-pilot-agent40-ar"
    if row["domain"] == "government":
        return "sarj-pilot-government-ar"
    if row["source_path"].startswith("curation/"):
        return "sarj-pilot-curation-ar"
    return "sarj-pilot-native-ar"


def pilot_config(path, *, root=ROOT, available=False, task_ids=None, domains=None,
                 engineering=False):
    """Select explicitly; an absent source pack never silently shrinks a run."""
    config = load_json(path)
    rows = pilot_catalog(root)
    known = {row["task_id"] for row in rows}
    if task_ids and set(task_ids) - known:
        raise ValueError("Requested task ID is outside the frozen 100-task pilot")
    if available:
        rows = [row for row in rows if row["domain"] not in {"education", "healthcare"}]
    if domains:
        rows = [row for row in rows if row["domain"] in domains]
    if task_ids:
        rows = [row for row in rows if row["task_id"] in task_ids]
    if not rows or (task_ids and set(task_ids) != {row["task_id"] for row in rows}):
        raise ValueError("Requested task filters conflict with the explicit run scope")
    if set(config.get("packs", [])) != set(PILOT_PLUGINS):
        raise ValueError("Portable config must declare the four frozen pilot packs before filtering")
    if set(config.get("plugins", [])) != set(PILOT_PLUGINS.values()):
        raise ValueError("Portable config must declare the matching trusted pilot plugins")
    if config.get("infrastructure_retries") != 0:
        raise ValueError("Portable pilot keeps infrastructure_retries=0; retain failed attempts without automatic replay")
    if engineering:
        if config.get("execution_purpose") != "engineering_control" or config["agent"]["type"] != "reference":
            raise ValueError("Control requires an authored engineering reference config")
        if config.get("user_simulator", {}).get("mode") != "scripted":
            raise ValueError("Engineering controls use scripted users and make no model calls")
    else:
        if config.get("execution_purpose") != "model_evaluation" or config["agent"]["type"] != "inspect":
            raise ValueError("Model runs require an explicit model-evaluation config")
        user = config.get("user_simulator", {})
        if user.get("mode") != "hybrid" or not user.get("model"):
            raise ValueError("Model runs need an explicit hybrid user-interpreter model")
    packs = [key for key in PILOT_PLUGINS if key in {pilot_pack_id(row) for row in rows}]
    config.update(packs=packs, plugins=[PILOT_PLUGINS[key] for key in packs],
                  task_ids=[row["task_id"] for row in rows])
    return config, rows


def pilot_doctor(root=ROOT):
    """Offline readiness only: no provider object or model request is created."""
    import importlib.metadata
    from integrations.pilot_data import inspect_data
    from runtime.experiments import resolve_config, registry_for, select_tasks
    rows = pilot_catalog(root)
    dependencies, issues = {}, []
    for name in ("inspect-ai", "jsonschema", "openai", "openpyxl", "lxml", "PyMuPDF", "playwright",
                 "opentelemetry-sdk", "opentelemetry-exporter-otlp-proto-http"):
        try:
            dependencies[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            dependencies[name] = None
            issues.append("Missing installed dependency: " + name)
    try:
        data = inspect_data(root)
    except (ValueError, OSError, KeyError) as exc:
        data = {"status": "data_error", "error": str(exc)}
    try:
        from integrations.pilot_government.bridge import dependency_status
        browser = dependency_status(browser=True)
    except (ValueError, OSError, ImportError) as exc:
        browser = {"status": "missing", "error": str(exc)}
        issues.append(str(exc))
    checked = []
    config, _ = pilot_config(Path(root) / "configs/pilot100/reference.json", root=root,
                             available=True, engineering=True)
    # Validate each source adapter separately so one blocker cannot conceal another.
    for pack_id in config["packs"]:
        single = deepcopy(config)
        single.update(packs=[pack_id], plugins=[PILOT_PLUGINS[pack_id]],
                      task_ids=[row["task_id"] for row in rows if pilot_pack_id(row) == pack_id])
        try:
            registry = registry_for(resolve_config(single, root), root)
            selected = select_tasks(single, registry)
            validation = registry.get(pack_id).validate()
            checked.append({"pack_id": pack_id, "status": "ready", "tasks": len(selected), "validation": validation})
        except Exception as exc:
            checked.append({"pack_id": pack_id, "status": "blocked", "error_type": type(exc).__name__, "error": str(exc)})
            issues.append("Pack not ready: " + pack_id)
    if data.get("status") != "ready":
        issues.append("Selected education/healthcare source data is not ready")
    elif not (Path(root) / "runs/pilot100-data/manifest.json").is_file():
        issues.append("Source data is verified but subset is not prepared; run prepare_pilot_data.py --prepare")
    else:
        try:
            from runtime.packs import PackRegistry
            from integrations.pilot_data.pack import register
            registry = PackRegistry(); register(registry, root)
            subset = registry.get("sarj-pilot-agent40-ar")
            expected = {r["task_id"] for r in rows if pilot_pack_id(r) == subset.id}
            actual = {t["task_id"] for t in subset.tasks()}
            if actual != expected:
                raise ValueError("Prepared subset does not match the selected pilot task IDs")
            checked.append({"pack_id": subset.id, "status": "ready", "tasks": len(actual),
                            "validation": subset.validate()})
        except Exception as exc:
            issues.append("Prepared education/healthcare pack failed validation: " + str(exc))
    return {"status": "ready" if not issues else "blocked", "selected_tasks": len(rows),
            "dependencies": dependencies, "browser": browser, "packs": checked,
            "source_data": data, "issues": issues, "model_requests_made": 0,
            "notice": "Readiness checks do not establish task success or human content approval."}


def portable_main(argv=None):
    from runtime.experiments import resolve_config, registry_for, run_experiment
    parser = argparse.ArgumentParser(description="Portable 100-task pilot using the shared Sarj lifecycle")
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list", help="Show frozen pilot IDs without loading private state")
    listing.add_argument("--json", action="store_true")
    sub.add_parser("doctor", help="Offline dependencies, source hashes, and pack readiness")
    for name in ("control", "run"):
        command = sub.add_parser(name)
        command.add_argument("--config", type=Path, default=ROOT / "configs/pilot100/reference.json" if name == "control" else None,
                             required=name == "run")
        command.add_argument("--output", type=Path, required=True)
        command.add_argument("--resume", action="store_true", help="Continue untouched tasks; never replay retained attempts")
        command.add_argument("--task", action="append")
        command.add_argument("--domain", choices=sorted(PILOT_DOMAINS), action="append")
        if name == "control":
            command.add_argument("--available", action="store_true", help="Explicitly run the 60 Islamic/commercial/government controls only")
    args = parser.parse_args(argv)
    if args.command == "list":
        rows = pilot_catalog()
        data = [{"task_id": row["task_id"], "domain": row["domain"], "pack": pilot_pack_id(row),
                 "task_type": row.get("display_type", row.get("task_type_summary")),
                 "abilities": row.get("pilot_abilities", row.get("abilities")),
                 "review_status": row.get("review_status")} for row in rows]
        if args.json:
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print("Task ID | Domain | Task type | Ability codes")
            for row in rows:
                print(" | ".join(str(x) for x in (row["task_id"], row["domain"], row.get("display_type", ""), row.get("ability_codes", ""))))
            print("100 selected tasks; 20 per domain. Listing does not imply data availability or review approval.")
        return 0
    if args.command == "doctor":
        report = pilot_doctor()
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["status"] == "ready" else 2
    # Inspect's token-counting fallback needs its public vocabulary even for
    # mock providers. Use the bundled, verified cache, not a hidden download.
    from scripts.prepare_offline_deps import prepare_offline_deps
    prepare_offline_deps(ROOT)
    config, rows = pilot_config(args.config, available=getattr(args, "available", False),
                               task_ids=args.task, domains=args.domain, engineering=args.command == "control")
    print(json.dumps({"scope": "engineering_control" if args.command == "control" else "model_evaluation",
                      "selected_tasks": len(rows), "task_ids": [row["task_id"] for row in rows],
                      "resume": args.resume, "output": str(args.output.resolve())}, ensure_ascii=False, indent=2), flush=True)
    config = resolve_config(config)
    if (config["agent"].get("base_url")
            and not config["agent"].get("model", "").startswith("vllm/")):
        raise ValueError("Portable external-server runs require vllm/<served-name>, which uses VLLM_API_KEY separately")
    registry = registry_for(config)
    summary = run_experiment(config, args.output, registry=registry, resume=args.resume)
    print(json.dumps({"output": str(args.output.resolve()), "trials": summary["trials"],
                      "planned_trials": summary["planned_trials"], "pending_review": summary["pending_review"],
                      "infrastructure_attempts": summary["infrastructure_attempts"],
                      "notice": "Check evaluation files and review requirements; reaching final is not a pass."}, indent=2))
    return 1 if summary["infrastructure_attempts"] or summary["unscored"] else 0


def main(argv=None, *, corpus=None):
    values = list(sys.argv[1:] if argv is None else argv)
    if corpus is not None or (values and values[0] in {
            "replay", "interactive", "grade", "review-template", "translation-export", "translation-check"}):
        return legacy_main(values, corpus=corpus or "pilot")
    return portable_main(values)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"Pilot error: {exc}") from exc
