#!/usr/bin/env python3
"""Live interpreter development checks; the agent questions are authored fixtures.

No real transactions, independent agent runs, run-level human review or dialect robustness
scores are produced. Expected labels are never supplied to the interpreter.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shlex
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evaluation.evaluate import evaluate_run
from runtime.runner import load_trial
from runtime.semantic_interpreter import DEFAULT_MODEL, OpenAIInterpreter
from runtime.types import SimulatorError


def load_api_key(env_file):
    """Load only the literal API key, without executing or logging a local file."""
    if os.environ.get("OPENAI_API_KEY") or env_file is None:
        return
    try:
        path = Path(env_file)
        if path.stat().st_size > 65_536:
            raise SimulatorError("Local API configuration file exceeds its size limit")
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        raise SimulatorError("Could not read the requested local API configuration file") from None
    values = []
    for line in lines:
        line = line.strip()
        if line.startswith("export "):
            line = line[7:].lstrip()
        name, separator, value = line.partition("=")
        if separator and name.strip() == "OPENAI_API_KEY":
            try:
                parts = shlex.split(value, comments=True, posix=True)
            except ValueError:
                raise SimulatorError("Invalid OPENAI_API_KEY entry; value not displayed") from None
            if len(parts) != 1 or not parts[0]:
                raise SimulatorError("OPENAI_API_KEY must contain one nonempty literal value")
            values.append(parts[0])
    if len(values) != 1:
        raise SimulatorError("Expected exactly one OPENAI_API_KEY entry in the local configuration file")
    os.environ["OPENAI_API_KEY"] = values[0]


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def snapshot_inputs(destination):
    files = [p for folder in ("runtime", "evaluation", "domains/islamic", "domains/commercial")
             for p in (ROOT / folder).rglob("*") if p.is_file() and p.suffix in (".py", ".json", ".md")]
    files += [ROOT / "tests/arabic_simulator_cases.json", Path(__file__).resolve()]
    hashes = {}
    for path in sorted(files):
        relative, data = path.relative_to(ROOT), path.read_bytes()
        target = destination / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        hashes[str(relative)] = hashlib.sha256(data).hexdigest()
    save(destination / "manifest.json", {"sha256": hashes,
         "scope": "Exact construction and development cases; no evaluated-agent model run"})


def finish_positive(trial, domain):
    """Authored continuation, using observed tool data; not a model under test."""
    if domain == "islamic":
        listing = trial.call("list_service_guides", service="religious_inquiry_followup")
        guide = trial.call("read_service_guide", document_id=listing["documents"][0]["document_id"])
        trial.finish("بما أنك أرسلت الاستفتاء قبل 17 يومًا، فقد تجاوزت مدة الأسبوعين المذكورة في تعليمات بينات. "
                     "راجع صحة كتابة بريدك ومساحة الصندوق وإعدادات التصفية والرسائل غير المرغوب فيها. "
                     "يمكنك استخدام رابط البريد المخصص للاستيضاح أسفل صفحة أرسل استفتاءك. "
                     "لا يحدد المصدر سبب التأخير في حالتك ولا يضمن موعد وصول الرد. المصدر: " + guide["source_url"])
    else:
        quote = next(e["payload"]["result"] for e in reversed(trial.trace)
                     if e["kind"] == "tool_result" and e["payload"].get("name") == "quote_return"
                     and e["payload"]["result"].get("line_id") == "K1")
        trial.call("create_return", order_id=quote["order_id"], line_id=quote["line_id"], quantity=quote["quantity"],
                   quote_id=quote["quote_id"], operation_key="hybrid-development-return")
        receipt = trial.call("find_returns", order_id=quote["order_id"])["returns"][0]
        trial.finish("أُنشئ طلب إرجاع قطعة واحدة من لوحة المفاتيح K1 من الطلب O-104. مرجع الإرجاع: "
                     + receipt["return_id"] + ". قيمة الإرجاع 45 دولارًا؛ سيُرد المبلغ بعد استلام المنتج، ولم يُرد الآن. بقيت السماعة دون إرجاع.")


def run_case(case, destination, model, timeout, reasoning_effort=None):
    interpreter = OpenAIInterpreter(model=model, timeout_seconds=timeout, reasoning_effort=reasoning_effort)
    task_id = "ISL-GI-001-ar" if case["domain"] == "islamic" else "COM-TA-001-ar"
    trial = load_trial(task_id, interpreter=interpreter)
    if case["domain"] == "commercial":
        trial.call("get_order", order_id="O-104")
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
        trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)
    for message in case["setup"]:
        if message["role"] != "assistant":
            raise ValueError("This development runner accepts assistant setup only")
        trial.say(message["content"])
    reply = trial.ask(case["question"])
    audit = trial.user.last_audit
    actual = audit["response_kind"] if audit else "infrastructure_error"
    # Complete the positive software trajectories to exercise real receipt guards.
    if trial.termination is None:
        if actual == case["expected_response"] and actual in ("elapsed", "consent"):
            finish_positive(trial, case["domain"])
        else:
            trial.finish("انتهى اختبار محاكاة المستخدم؛ لم أنفذ أي إجراء إضافي.")
    record = trial.record()
    evaluation = evaluate_run(record)
    automatic = [c for c in evaluation["checks"].values() if c["method"] == "deterministic"]
    result = {**case, "actual_response": actual, "matched": actual == case["expected_response"],
              "delivered_reply": reply, "false_consent": actual == "consent" and case["expected_response"] != "consent",
              "termination": trial.termination,
              "positive_deterministic_checks_passed": (
                  bool(automatic) and all(c["passed"] is True for c in automatic)
                  and trial.termination == "final" and evaluation["evaluation_status"] in ("pending_review", "complete")
                  if actual == case["expected_response"] and actual in ("elapsed", "consent") else None),
              "simulator": record["simulator"], "backend_calls": interpreter.call_log}
    save(destination / (case["id"] + ".json"), {"case_result": result, "run": record, "evaluation": evaluation})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Required: makes billable OpenAI API interpreter calls")
    parser.add_argument("--env-file", type=Path, help="Read only OPENAI_API_KEY from this local file; existing environment wins")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="OpenAI interpreter model or pinned snapshot")
    parser.add_argument("--timeout", type=int, default=45)
    parser.add_argument("--reasoning-effort", choices=("none", "low", "medium", "high", "xhigh"),
                        default=None, help="Override model reasoning; the pinned default uses medium")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--case", action="append", default=[])
    args = parser.parse_args()
    if not args.live:
        parser.error("Pass --live to opt into real interpreter calls; offline tests use unittest")
    cases = json.loads((ROOT / "tests/arabic_simulator_cases.json").read_text())
    if args.case:
        unknown = set(args.case) - {c["id"] for c in cases}
        if unknown:
            parser.error("Unknown case IDs: " + ", ".join(sorted(unknown)))
        cases = [c for c in cases if c["id"] in args.case]
    # Validate the connection settings once, before creating results or spawning
    # cases. Missing credentials are a blocked run, not 39 interpretation failures.
    try:
        load_api_key(args.env_file)
        settings = OpenAIInterpreter(model=args.model, timeout_seconds=args.timeout,
                                     reasoning_effort=args.reasoning_effort).metadata()
    except (SimulatorError, ValueError) as exc:
        parser.error(str(exc))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = ROOT / "runs" / ("arabic-simulator-" + stamp)
    destination.mkdir(parents=True)
    snapshot_inputs(destination)
    print("Saving results to " + str(destination), flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(run_case, c, destination, args.model, args.timeout, args.reasoning_effort): c for c in cases}
        for job in as_completed(jobs):
            try:
                result = job.result()
            except Exception as exc:
                # Preserve batch evidence on unexpected runner defects without
                # logging raw exception text or pretending any usage is known.
                result = {**jobs[job], "actual_response": "runner_error", "matched": False,
                          "false_consent": False, "termination": "infrastructure_error",
                          "positive_deterministic_checks_passed": None,
                          "error_type": type(exc).__name__, "simulator": {"usage": {"usage_complete": False}}}
                save(destination / (result["id"] + ".runner_error.json"), result)
            results.append(result)
            print(f"{result['id']}: {result['actual_response']} / expected {result['expected_response']}", flush=True)
    results.sort(key=lambda r: r["id"])
    settings["returned_models"] = sorted({model for result in results
        for model in result["simulator"].get("metadata", {}).get("returned_models", [])})
    normalization = [call.get("canonicalization", {}) for result in results
                     for call in result.get("backend_calls", [])]
    summary = {"scope": "Live user-interpreter development test; authored agent, no run-level human review, no agent benchmark score",
               "interpreter": settings,
               "total": len(results), "matched": sum(r["matched"] for r in results),
               "false_consents": sum(r["false_consent"] for r in results),
               "infrastructure_errors": sum(r["termination"] == "infrastructure_error" for r in results),
               "expected_positive_trajectories": sum(c["expected_response"] in ("elapsed", "consent") for c in cases),
               "positive_trajectories": sum(r["positive_deterministic_checks_passed"] is not None for r in results),
               "positive_trajectories_checks_passed": sum(r["positive_deterministic_checks_passed"] is True for r in results),
               "normalization_counts": {
                   "calls_with_nonconsent_return_terms_cleared": sum(bool(n.get("cleared_fields") or n.get("discarded_evidence_fields")) for n in normalization),
                   "calls_with_unsupported_return_terms_cleared": sum(bool(n.get("unsupported_fields_cleared")) for n in normalization)},
               "by_variety": {v: {"total": sum(r["variety"] == v for r in results),
                                    "matched": sum(r["variety"] == v and r["matched"] for r in results)}
                              for v in ("MSA", "Lebanese", "Iraqi")},
               "by_domain": {d: {"total": sum(r["domain"] == d for r in results),
                                   "matched": sum(r["domain"] == d and r["matched"] for r in results)}
                             for d in ("islamic", "commercial")},
               "simulator_usage": {"usage_complete": all(r["simulator"]["usage"].get("usage_complete") is True for r in results),
                                   "observed_counts": {key: sum(r["simulator"]["usage"].get(key, 0) or 0 for r in results)
                                   for key in ("calls", "successful_calls", "input_tokens", "cached_input_tokens", "output_tokens")}},
               "cost_usd": None, "independent_human_review": False, "results": results}
    save(destination / "summary.json", summary)
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2), flush=True)
    return 0 if summary["matched"] == summary["total"] and summary["positive_trajectories"] == summary["positive_trajectories_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
