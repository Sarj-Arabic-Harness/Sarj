"""Run an original Sarj task with ALLaM and the recorded full interaction loop."""
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path

from transaction_session import ROOT, load_case, make_trial, verify_sources
from transport_stage1 import check_server_record, write_json
from validate import strict_json

MODEL_ID = "humain-ai/ALLaM-7B-Instruct-preview"
MODEL_REVISION = "a28dd1e67420cde72d3629c8633a974cf7d9c366"
SERVED_MODEL = "sarj-allam-7b"
CONTEXT_LENGTH = 4096
MAX_OUTPUT_TOKENS = 512
TEMPLATE_KWARGS = {}
SAMPLING = {"temperature": 0.7, "top_p": 0.8, "top_k": 20, "seed": 0}


def evaluate_record(record, summary):
    """Recording/transport faults cannot become scored model failures."""
    if record.get("evaluation_eligible") is not True or summary.get("evaluation_eligible") is not True:
        return {"task_id": record.get("task", {}).get("task_id"),
                "evaluation_status": "infrastructure_error", "task_success": None,
                "checks": {}, "axes": {},
                "reason": "Adapter evidence is incomplete or the run has an infrastructure failure.",
                "review_provenance": {"kind": "none", "independent_human_review": False}}
    from evaluation.evaluate import evaluate_run
    return evaluate_run(record, review=None)


def check_configuration(metadata, server):
    check_server_record(server, metadata)
    if (metadata.get("model_id") != MODEL_ID
            or metadata.get("served_model_name") != SERVED_MODEL
            or metadata.get("context_length") != CONTEXT_LENGTH
            or metadata.get("chat_template_kwargs") != TEMPLATE_KWARGS):
        raise ValueError("Use the recorded ALLaM-7B, 4096-token native-template setup for this package")
    revision = metadata.get("revision", "")
    if revision != MODEL_REVISION:
        raise ValueError("Use the exact pinned ALLaM revision for this package")


def package_hashes():
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(ROOT.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True)
    parser.add_argument("--model-config", type=Path, required=True)
    parser.add_argument("--server-record", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    provenance = verify_sources()
    case = load_case(args.task)
    metadata = strict_json(args.model_config.read_text(encoding="utf-8"))
    server = strict_json(args.server_record.read_text(encoding="utf-8"))
    check_configuration(metadata, server)
    from transformers import AutoTokenizer
    import xgrammar as xgr
    from combined_protocol import ACTION_SCHEMA, build_initial_messages
    from transaction_loop import VERSION, run_transaction
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, revision=metadata["revision"],
                                               trust_remote_code=False, local_files_only=True)
    if tokenizer.chat_template != metadata["chat_template"]:
        raise ValueError("Tokenizer template differs from the recorded setup")
    grammar = str(xgr.Grammar.from_json_schema(ACTION_SCHEMA, any_whitespace=False, separators=(",", ":")))
    messages = build_initial_messages(case)
    ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, **TEMPLATE_KWARGS)
    remaining = CONTEXT_LENGTH - len(ids) - MAX_OUTPUT_TOKENS
    print("Original task:", args.task, flush=True)
    print("User request:", case["agent_input"]["user_request"], flush=True)
    print(f"Input tokens: {len(ids)}; space after {MAX_OUTPUT_TOKENS}-token reserve: {remaining}", flush=True)
    print("Original task limits:", json.dumps(case["protocol"]["limits"]), flush=True)
    args.output_root.mkdir(parents=True, exist_ok=True)
    write_json(args.output_root / "preflight.json", {
        "task_id": args.task, "model_id": MODEL_ID, "revision": MODEL_REVISION,
        "input_tokens": len(ids), "context_length": CONTEXT_LENGTH,
        "reserved_output_tokens": MAX_OUTPUT_TOKENS, "remaining_tokens": remaining,
        "initial_context_fits": remaining >= 0, "chat_template_kwargs": TEMPLATE_KWARGS,
        "messages": messages, "token_ids": ids, "model_calls": 0,
        "history_truncated": False, "benchmark_task_score": None})
    if remaining < 0:
        raise ValueError("Initial input exceeds context; no model call made")
    if not args.run:
        print("Preflight passed. No model or interpreter call made.", flush=True)
        return 0
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        raise ValueError("Configure OPENAI_API_KEY locally for the fixed-reply interpreter")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = args.output_root / (args.task + "-" + stamp)
    output.mkdir(parents=True, exist_ok=False)
    for name, value in (("case.public.json", case), ("model_config.json", metadata),
                        ("server_launch.json", server), ("action_schema.json", ACTION_SCHEMA),
                        ("provenance.json", provenance)):
        write_json(output / name, value)
    (output / "action_grammar.ebnf").write_text(grammar, encoding="utf-8")
    write_json(output / "setup.json", {
        "version": VERSION, "task_id": args.task, "model_id": MODEL_ID,
        "original_runtime_and_deterministic_evaluator": True,
        "semantic_review_integrated": False, "human_approval": "not_recorded",
        "original_request_policy_tools_and_limits": True, "task_events_supported": True,
        "limits": case["protocol"]["limits"], "adapter_max_output_tokens": MAX_OUTPUT_TOKENS,
        "context_length": CONTEXT_LENGTH, "chat_template_kwargs": TEMPLATE_KWARGS,
        "sampling": SAMPLING,
        "wall_time_basis": "Original Trial clock; measured simulator latency is excluded",
        "grammar_scope": "Generic four-action shape only; no forced names, arguments or action sequence",
        "automatic_retries": 0, "history_truncated": False, "json_repair": False,
        "package_versions": {k: version(k) for k in ("vllm", "torch", "transformers", "xgrammar", "jsonschema")},
        "package_sha256": package_hashes()})
    print("Records:", output, flush=True)
    print("All service tools operate on a fresh local simulation.", flush=True)
    trial = make_trial(args.task, output)
    summary = run_transaction(trial, tokenizer, output, grammar=grammar,
                              model=SERVED_MODEL, max_tokens=MAX_OUTPUT_TOKENS,
                              context_length=CONTEXT_LENGTH,
                              chat_template_kwargs=TEMPLATE_KWARGS, sampling_kwargs=SAMPLING)
    record = strict_json((output / "record.json").read_text(encoding="utf-8"))
    evaluation = evaluate_record(record, summary)
    write_json(output / "evaluation.json", evaluation)
    print("\nTermination:", json.dumps(summary["termination"], ensure_ascii=False), flush=True)
    print("Final answer:", summary.get("final_answer"), flush=True)
    print("Evaluation:", evaluation["evaluation_status"], flush=True)
    for name, check in evaluation.get("checks", {}).items():
        label = "PENDING" if check["passed"] is None else "PASS" if check["passed"] else "FAIL"
        print(f"  {name}: {label} — {check.get('reason', '')}", flush=True)
    print("Task success:", evaluation["task_success"], flush=True)
    print("Human/content review remains pending; reaching a final answer does not establish success.", flush=True)
    print("Records:", output, flush=True)
    if evaluation["evaluation_status"] in ("evaluator_error", "infrastructure_error"):
        return 3
    return 0 if summary["termination"]["status"] == "final" else 2


if __name__ == "__main__":
    raise SystemExit(main())
