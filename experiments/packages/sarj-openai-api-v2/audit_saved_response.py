"""Offline phase parsing diagnostic; never executes a selected action or API call."""
import argparse
import hashlib
import json
from pathlib import Path

from transaction_session import verify_sources, load_case
from api_protocol import assess_response
from validate import strict_json


def audit_saved(run_dir, output_root):
    verify_sources()
    run_dir, output_root = Path(run_dir), Path(output_root)
    if output_root.resolve().is_relative_to(run_dir.resolve()):
        raise ValueError("Keep diagnostic output outside the original run")
    steps = sorted((run_dir / "steps").glob("step-*"))
    if not steps:
        raise ValueError("No recorded step found")
    step = steps[-1]
    sources = {name: step / name for name in ("request.json", "response.raw.json", "response_check.json")}
    request, response, old_checks = (strict_json(sources[name].read_text(encoding="utf-8"))
        for name in ("request.json", "response.raw.json", "response_check.json"))
    task_id = run_dir.name
    case = load_case(task_id)
    checked = assess_response(response, request, case["tools"], case["protocol"]["limits"]["max_message_characters"])
    report = {"diagnostic_only": True, "task_id": task_id,
        "source_run": str(run_dir.resolve()), "source_step": step.name,
        "source_sha256": {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in sources.items()},
        "old_status": old_checks.get("status"), "old_errors": old_checks.get("errors"),
        "phase_aware_check": checked, "model_api_calls": 0, "interpreter_calls": 0,
        "tool_execution": False, "selected_action_executed": False,
        "original_run_modified": False, "benchmark_task_score": None,
        "note": "Parser diagnostic on a v1 response. The v2 interface instruction was not present when it was generated; no retroactive score or execution."}
    output_root.mkdir(parents=True, exist_ok=False)
    (output_root / "phase-replay.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Offline phase replay:", task_id)
    print("Old validation:", report["old_errors"])
    print("New parsing status:", checked["status"])
    print("Selected action (NOT executed):", json.dumps(checked.get("parsed_action"), ensure_ascii=False))
    print("Commentary disposition:", json.dumps(checked.get("phase_selection", {}).get("commentary_not_executed", []), ensure_ascii=False))
    print("No API calls, tool execution, scoring or changes to the original run.")
    print("Saved:", output_root / "phase-replay.json")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    report = audit_saved(args.run_dir, args.output_root)
    raise SystemExit(0 if report["phase_aware_check"]["mechanical_checks_passed"] else 3)
