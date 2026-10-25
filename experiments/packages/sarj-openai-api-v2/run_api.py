"""CPU-only, recorded OpenAI comparison on the ten frozen Sarj pilot tasks."""
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import sys

from transaction_session import ROOT, load_case, make_trial, verify_sources
from runtime.catalog import list_profiles
from runtime.semantic_interpreter import DEFAULT_MODEL
from api_budget import BudgetLedger, BudgetExceeded, BudgetUncertain, request_envelope, RATES
from api_transport import BudgetedReader, post_response
from api_protocol import MODELS, build_payload, assess_response, phase_aware_messages
from api_loop import VERSION, run_api_loop
from combined_protocol import ACTION_SCHEMA, build_initial_messages
from validate import strict_json


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def task_ids():
    result = [profile["task"]["task_id"] for profile in list_profiles()]
    if len(result) != 10 or len(set(result)) != 10:
        raise ValueError("Expected exactly ten frozen pilot tasks")
    return result


def package_hashes():
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(ROOT.rglob("*")) if p.is_file()
            and "__pycache__" not in p.parts and p.suffix != ".pyc"}


def evaluate_record(record, summary):
    if record.get("evaluation_eligible") is not True or summary.get("evaluation_eligible") is not True:
        return {"task_id": record.get("task", {}).get("task_id"),
                "evaluation_status": "infrastructure_error", "task_success": None,
                "checks": {}, "axes": {}, "reason": "Incomplete API or recording evidence; unscored.",
                "review_provenance": {"kind": "none", "independent_human_review": False}}
    from evaluation.evaluate import evaluate_run
    return evaluate_run(record, review=None)


def preflight(output):
    verify_sources()
    rows = []
    for task_id in task_ids():
        case = load_case(task_id)
        for model in MODELS:
            payload = build_payload(phase_aware_messages(build_initial_messages(case)), model)
            envelope = request_envelope(model, payload)
            rows.append({"task_id": task_id, "model": model, "tools": len(case["tools"]),
                         "request_utf8_bytes": envelope["request_bytes"],
                         "conservative_input_bound": envelope["input_token_upper_estimate"],
                         "original_limits": case["protocol"]["limits"]})
    write(output / "preflight.json", {"passed": True, "tasks": task_ids(), "models": list(MODELS),
          "api_calls": 0, "gpu_required": False, "actual_input_tokens": None, "cases": rows,
          "note": "Byte bounds are conservative budget checks, not measured API tokens."})
    print("Preflight passed: 10 tasks × 2 models; no API calls, no GPU needed.", flush=True)
    return 0


def public_ledger_summary(ledger):
    return {key: value for key, value in ledger.summary().items() if key != "entries"}


def request_costs(ledger, previous_tickets):
    entries = [entry for entry in ledger.summary()["entries"] if entry["ticket"] not in previous_tickets]
    roles = {}
    for role in ("agent", "interpreter", "smoke"):
        selected = [e for e in entries if e["label"].split(":", 1)[0] == role]
        complete = all(e["status"] == "settled" and e["estimated_standard_micro_usd"] is not None for e in selected)
        roles[role] = {"reserved_requests": len(selected),
            "settled_requests": sum(e["status"] == "settled" for e in selected),
            "estimated_standard_usd": sum(e["estimated_standard_micro_usd"] or 0 for e in selected) / 1e6 if complete else None,
            "conservative_accounted_usd": sum(e["accounted_micro_usd"] for e in selected) / 1e6,
            "estimate_complete": complete}
    return {"roles": roles, "tickets": [e["ticket"] for e in entries],
            "basis": "Standard token estimate and conservative pricing envelope; not an invoice."}


def smoke(output, ledger, api_key):
    """One short request per selected model, plus the existing user interpreter."""
    results = {"passed": False, "model_checks": {}, "interpreter_check": None,
               "benchmark_task_score": None, "automatic_retries": 0}
    before = {e["ticket"] for e in ledger.summary()["entries"]}
    try:
        for model in MODELS:
            messages = [{"role": "system", "content": 'أعد JSON فقط: {"type":"final","content":"جاهز"}.'},
                        {"role": "user", "content": "أعد إشارة الاستعداد المحددة فقط."}]
            payload = build_payload(phase_aware_messages(messages), model)
            folder = output / model
            received = post_response(payload, folder, api_key, ledger, timeout=180, role="smoke")
            checked = assess_response(received["response"], payload, [])
            good = checked["mechanical_checks_passed"] and checked["parsed_action"] == {"type": "final", "content": "جاهز"}
            results["model_checks"][model] = {"passed": good, "response_check": checked}
            write(folder / "checks.json", results["model_checks"][model])
            print(model + ": " + ("PASS" if good else "CHECK FAILED"), flush=True)
            if not good:
                return 3
        folder = output / "interpreter"
        folder.mkdir()
        trial = make_trial("ISL-GI-001-ar", folder, api_key=api_key,
            reader_factory=lambda path: BudgetedReader(path, ledger, role="interpreter"))
        trial.step({"type": "ask_user", "question": "كم مضى منذ إرسال الاستفتاء؟"})
        replies = [entry["payload"]["content"] for entry in trial.trace
                   if entry["actor"] == "user" and entry["kind"] == "user_message"
                   and entry["payload"].get("source") == "simulator"]
        good = trial.termination is None and replies == ["أرسلت الاستفتاء قبل 17 يومًا."]
        results["interpreter_check"] = {"passed": good, "model": DEFAULT_MODEL,
            "delivered_replies": replies, "usage": trial.interpreter.usage,
            "purpose": "Authored question checks fixed-reply routing; not a model task score."}
        write(folder / "routing-probe.json", {
            "diagnostic_only": True, "task_id": "ISL-GI-001-ar",
            "trace": trial.trace, "state": trial.state,
            "termination": trial.termination, "benchmark_task_score": None,
            "note": "Intermediate fixed-reply routing probe; this trial is not a scored task run."})
        print("Fixed-reply interpreter: " + ("PASS" if good else "CHECK FAILED"), flush=True)
        results["passed"] = good
        return 0 if good else 3
    finally:
        results["costs"] = request_costs(ledger, before)
        write(output / "smoke.json", results)
        write(output / "budget-summary.json", public_ledger_summary(ledger))


def run_batch(output, ledger, api_key, models):
    tasks = task_ids()
    batch = {"created_at": datetime.now(timezone.utc).isoformat(), "adapter": VERSION,
        "models": models, "tasks": tasks, "trials_per_task_per_model": 1,
        "all_tasks_attempted": False, "automatic_retries": 0, "human_review": "pending",
        "results": [], "started_trials": [],
        "not_attempted": [{"model": m, "task_id": t} for m in models for t in tasks],
        "stopped_reason": None}
    hashes = package_hashes()
    write(output / "batch.json", batch)
    try:
        for model in models:
            for task_id in tasks:
                if ledger.halted:
                    batch["stopped_reason"] = "shared_budget_guard_halted"
                    return 3
                folder = output / model / task_id
                folder.mkdir(parents=True, exist_ok=False)
                pair = {"model": model, "task_id": task_id}
                batch["started_trials"].append(pair)
                batch["not_attempted"].remove(pair)
                write(output / "batch.json", batch)
                print(f"\n===== {model} / {task_id} =====", flush=True)
                before = {e["ticket"] for e in ledger.summary()["entries"]}
                case = load_case(task_id)
                write(folder / "setup.json", {"adapter": VERSION, "model": model,
                    "interpreter_model": DEFAULT_MODEL, "reasoning_effort": "low",
                    "max_output_tokens_including_reasoning": 8192,
                    "original_request_policy_tools_and_limits": True, "limits": case["protocol"]["limits"],
                    "semantic_review_integrated": False, "human_approval": "not_recorded",
                    "full_public_history": True, "automatic_retries": 0, "json_repair": False,
                    "original_task_events_and_fixed_user_rules": True,
                    "tool_interface": "Four-action JSON text, validated locally; not native API tool calls",
                    "phase_policy": "Only the unique final_answer supplies the action; commentary is recorded and replayed with phase but not executed or delivered to the user. Single unphased message compatibility is supported.",
                    "interpreter_transport_change": "service_tier default; exact before/after recorded",
                    "package_sha256": hashes, "python_version": sys.version.split()[0],
                    "jsonschema_version": version("jsonschema"), "pricing": RATES})
                write(folder / "action_schema.json", ACTION_SCHEMA)
                trial = make_trial(task_id, folder, api_key=api_key,
                    reader_factory=lambda path: BudgetedReader(path, ledger, role="interpreter"))
                def post(payload, step_folder, endpoint, timeout):
                    if endpoint != "https://api.openai.com/v1/responses":
                        raise ValueError("Unexpected API endpoint")
                    return post_response(payload, step_folder, api_key, ledger, timeout=timeout)
                try:
                    summary = run_api_loop(trial, folder, model=model, post=post)
                finally:
                    write(folder / "costs.json", request_costs(ledger, before))
                    write(output / "budget-summary.json", public_ledger_summary(ledger))
                record = strict_json((folder / "record.json").read_text(encoding="utf-8"))
                evaluated = evaluate_record(record, summary)
                write(folder / "evaluation.json", evaluated)
                row = {"model": model, "task_id": task_id, "termination": summary["termination"],
                       "evaluation_eligible": summary["evaluation_eligible"],
                       "evaluation_status": evaluated["evaluation_status"], "task_success": evaluated["task_success"],
                       "checks": {k: v["passed"] for k, v in evaluated.get("checks", {}).items()},
                       "model_calls": summary["model_calls"], "tool_calls": summary["tool_calls"],
                       "user_turns": summary["user_turns"], "costs": request_costs(ledger, before)}
                batch["results"].append(row)
                write(output / "batch.json", batch)
                print("Termination:", summary["termination"]["status"], flush=True)
                print("Final answer:", summary.get("final_answer"), flush=True)
                print("Evaluation:", evaluated["evaluation_status"], "— content review remains pending.", flush=True)
                for name, passed in row["checks"].items():
                    print(" ", name + ":", "PENDING" if passed is None else "PASS" if passed else "FAIL", flush=True)
                print("Shared cost guard:", json.dumps(public_ledger_summary(ledger), ensure_ascii=False), flush=True)
                if (ledger.halted or not summary["evaluation_eligible"]
                        or evaluated["evaluation_status"] == "evaluator_error"):
                    batch["stopped_reason"] = "unscored_API_budget_or_implementation_issue_needs_inspection"
                    return 3
        batch["all_tasks_attempted"] = True
        print(f"\nAll {len(models) * len(tasks)} task trials attempted. Semantic audit remains pending; no overall success rate assigned.", flush=True)
        return 0
    finally:
        if not batch["all_tasks_attempted"] and batch["stopped_reason"] is None:
            batch["stopped_reason"] = "interrupted_or_unhandled_error_inspect_partial_records"
        write(output / "batch.json", batch)
        write(output / "budget-summary.json", public_ledger_summary(ledger))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("preflight", "smoke", "run"))
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--budget-ledger", type=Path)
    parser.add_argument("--models", choices=MODELS, nargs="+", default=list(MODELS))
    args = parser.parse_args(argv)
    verify_sources()
    if len(set(args.models)) != len(args.models):
        raise ValueError("Duplicate models are not allowed")
    if args.output_root.resolve().is_relative_to(ROOT):
        raise ValueError("Keep records outside the immutable package")
    args.output_root.mkdir(parents=True, exist_ok=False)
    if args.mode == "preflight":
        return preflight(args.output_root)
    if args.budget_ledger is None:
        raise ValueError("A persistent shared budget ledger is required")
    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key:
        raise ValueError("Configure OPENAI_API_KEY in Colab Secrets; do not put it in source files")
    ledger = BudgetLedger(args.budget_ledger, limit_usd=5)
    write(args.output_root / "budget.before.json", public_ledger_summary(ledger))
    if ledger.halted:
        raise BudgetUncertain("Shared cost ledger is halted; inspect the earlier records")
    if args.mode == "smoke":
        return smoke(args.output_root, ledger, key)
    return run_batch(args.output_root, ledger, key, args.models)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (BudgetExceeded, BudgetUncertain):
        print("API budget guard stopped. Inspect saved budget and request records; no automatic retry.", flush=True)
        raise SystemExit(3)
    except Exception as error:
        # Avoid dumping any credential-bearing request/exception repr to Colab.
        print("Runner stopped:", type(error).__name__, "— inspect saved records. No automatic retry.", flush=True)
        raise SystemExit(3)
