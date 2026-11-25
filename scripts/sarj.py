#!/usr/bin/env python3
"""Local Sarj framework CLI; no model requests in packs/tasks/check commands."""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import importlib.metadata
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from runtime.adapters import strict_json
from runtime.experiments import resolve_config, registry_for, select_tasks, preflight, run_experiment, write_json, grade_record, provenance
from runtime.packs import builtin_registry
from runtime.paths import benchmark_config, read_config
from evaluation.check_functions import digest


def refine_selection(config, *, families=None, task_ids=None):
    """Narrow an explicit cohort; a CLI filter must not expand it to its source pool."""
    config = deepcopy(config)
    allowed = set(config.get('task_ids', []))
    if families and allowed:
        probe = {**deepcopy(config), 'agent': {'type': 'reference'}, 'user_simulator': {'mode': 'scripted'}}
        rows = select_tasks(probe, registry_for(resolve_config(probe)))
        def family(task):
            return task.get('pilot_family', task.get('domain_context', {}).get('pilot_family'))
        present = {family(t) for _, t in rows}
        if not set(families) <= present:
            raise ValueError('Requested family is absent from this active cohort')
        allowed = {t['task_id'] for _, t in rows if family(t) in families}
        config['task_ids'] = sorted(allowed)
    if families:
        config['families'] = families
    if task_ids:
        if allowed and not set(task_ids) <= allowed:
            raise ValueError('Requested task is outside this cohort; select an explicit preserved config')
        config['task_ids'] = task_ids
    return config


def main(argv=None):
    values = list(sys.argv[1:] if argv is None else argv)
    if values[:1] == ['benchmark']:
        from scripts.benchmark_add import main as benchmark_main
        return benchmark_main(values[1:])
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser('benchmark', help='Unified benchmark intake; use benchmark --help')
    packs = sub.add_parser("packs")
    packs.add_argument("--config", type=Path)
    packs.add_argument("--language", choices=("ar", "en"))
    packs.add_argument('--benchmark', help='Explicit verified intake registration; never changes the default')
    packs.add_argument('--variant', default='ar')
    packs.add_argument("--all", action="store_true", help="Include other registered populations")
    tasks = sub.add_parser("tasks")
    tasks.add_argument("--pack", action="append")
    tasks.add_argument("--config", type=Path)
    tasks.add_argument("--language", choices=("ar", "en"))
    tasks.add_argument('--benchmark'); tasks.add_argument('--variant', default='ar')
    for name in ("check", "run"):
        command = sub.add_parser(name)
        command.add_argument("--config", type=Path)
        command.add_argument('--benchmark'); command.add_argument('--variant', default='ar')
        command.add_argument("--language", choices=("ar", "en"))
        command.add_argument("--control", choices=("positive", "negative"), help="Explicit engineering controls, never model performance")
        command.add_argument("--pack", action="append")
        command.add_argument("--family", action="append")
        command.add_argument("--task", action="append")
        command.add_argument("--model")
        command.add_argument("--base-url")
        command.add_argument("--trials", type=int)
        if name == "run":
            command.add_argument("--output", type=Path)
    grade = sub.add_parser("grade")
    grade.add_argument("--reviews", type=Path)
    form = sub.add_parser("review-template", help="Prepare a blank review form for an archived trial")
    for cmd in (grade, form):
        cmd.add_argument("--record", type=Path, required=True)
        cmd.add_argument("--output", type=Path, required=True)
        cmd.add_argument("--config", type=Path, help="Config that registers the archived pack")
    batch = sub.add_parser("grade-run", help="Apply completed reviews to one archived model run")
    batch.add_argument("--experiment", type=Path, required=True)
    batch.add_argument("--submissions", type=Path, help="Completed review JSON files named by final run ID")
    batch.add_argument("--output", type=Path, required=True)
    batch.add_argument("--config", type=Path)
    args = parser.parse_args(argv)
    if getattr(args,"control",None) and (args.config or args.model):
        parser.error('Choose --control alone, or an explicit --config/--model')
    if getattr(args, 'benchmark', None):
        if args.config or getattr(args, 'control', None) or getattr(args, 'language', None):
            parser.error('Choose --benchmark/--variant separately from --config, --control and --language')
        from runtime.benchmark_intake import config_for
        config_path = config_for(args.benchmark, args.variant)
    else:
        config_path=args.config or benchmark_config(getattr(args,'language','ar'),getattr(args,'control',None))
    if args.command in {"packs", "tasks"}:
        config = read_config(config_path)
        # Discovery loads explicit trusted registrations without requiring model credentials.
        discovery = deepcopy(config)
        discovery["agent"] = {"type": "reference"}
        discovery["user_simulator"] = {"mode": "scripted"}
        registry = registry_for(resolve_config(discovery))
        if args.command == "packs":
            visible=registry.packs() if args.all else [registry.get(p) for p in config['packs']]
            selected=select_tasks(discovery,registry)
            print(json.dumps([{**p.validate(),'selected_tasks':sum(pack.id==p.id for pack,_ in selected)} for p in visible], ensure_ascii=False, indent=2))
            return 0
        if args.pack:discovery['packs']=args.pack
        selected = select_tasks(discovery,registry)
        print(json.dumps([{"pack": p.id, "task_id": t["task_id"], "mode": p.mode(t), "status": p.manifest["status"]}
                          for p,t in selected], ensure_ascii=False, indent=2))
        return 0
    config = read_config(config_path)
    if args.command in {"grade", "review-template", "grade-run"}:
        grading=deepcopy(config);grading['agent']={'type':'reference'}
        registry = registry_for(resolve_config(grading))
        if args.command == "grade-run":
            from evaluation.reviewed_run import reviewed_run
            result = reviewed_run(args.experiment, args.submissions, registry)
            result["grading_provenance"] = provenance(ROOT)
            write_json(args.output, result)
            print(json.dumps(result["outcomes"]))
            return 0
        record = strict_json(args.record.read_text(encoding="utf-8"))
        marker = args.record.parent / "complete.json"
        if marker.is_file() and strict_json(marker.read_text())["record_sha256"] != digest(record):
            raise ValueError("Archived record differs from its checkpoint")
        pack = registry.get(record["pack_id"])
        task = record["task_snapshot"]
        if args.output.resolve() == args.record.resolve():
            raise ValueError("Choose an output separate from the archived record")
        if args.command == "review-template":
            template = pack.review_template(task, record)
            write_json(args.output, template)
            print(str(args.output.resolve()))
            return 0
        if args.reviews and args.output.resolve() == args.reviews.resolve():
            raise ValueError("Choose an output separate from the submitted review")
        reviews = strict_json(args.reviews.read_text(encoding="utf-8")) if args.reviews else None
        result = grade_record(pack, task, record, reviews)
        if result.get("termination") == "evaluator_error":
            raise ValueError("Review or grader validation failed; no new score written")
        current = provenance(ROOT)
        result["grading_provenance"] = current
        result["grading_environment_changed"] = bool(record.get("provenance_sha256") and digest(current) != record["provenance_sha256"])
        write_json(args.output, result)
        print(str(args.output.resolve()))
        return 0
    if args.pack:
        config["packs"] = args.pack
    config = refine_selection(config, families=args.family, task_ids=args.task)
    if args.model:
        existing = config["agent"] if config["agent"]["type"] == "inspect" else {}
        config["agent"] = {"type": "inspect", "request_timeout": 60,
                           "generation": {"max_tokens": 1600}, **existing, "model": args.model}
    if args.base_url:
        config["agent"]["base_url"] = args.base_url
    if args.trials is not None:
        config["trials_per_task"] = args.trials
    config = resolve_config(config)
    registry = registry_for(config)
    if args.command == "check":
        result = preflight(config, registry)
        current_folder = benchmark_config().parent.resolve()
        if Path(config_path).resolve().is_relative_to(current_folder):
            # Current cohort checks bind its declared cases and source artifacts,
            # not the obsolete 48-case repository-wide freeze inventory.
            from runtime.paths import current_benchmark
            from runtime.benchmark_intake import validate
            validated, _, _ = validate(current_benchmark()['intake'], ROOT)
            result['corpus'] = {key: value for key, value in validated.items() if key != 'binding'}
            result['corpus']['scope'] = 'current_benchmark_intake'
        else:
            from scripts.benchmark_data import validate_corpus
            result["corpus"] = validate_corpus(ROOT)
        result["versions"] = {name: importlib.metadata.version(name) for name in ("inspect-ai", "jsonschema", "openai", "anthropic")}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    output = args.output or ROOT / "runs" / ("sarj-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    result = run_experiment(config, output, registry=registry)
    print(json.dumps({"output": str(output.resolve()), "trials": result["trials"],
                      "strict_scored": result["strict_scored"], "pending_review": result["pending_review"],
                      "infrastructure_attempts": result["infrastructure_attempts"],
                      "execution_kinds": result["execution_kinds"]}, indent=2))
    return 1 if result["infrastructure_attempts"] or result["unscored"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        # Validation is safe to explain; provider errors are retained by type only.
        print("Sarj setup error: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
