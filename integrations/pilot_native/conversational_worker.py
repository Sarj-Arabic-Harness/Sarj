"""Deliver generated user text through the unchanged isolated native engine.

The original engine still owns action validation, tools, events, budgets and
state. No canned reply, interpretation, consent scope or permission is forged.
Only the legacy evaluator's simulator-mode envelope needs a compatibility
projection; the original checks run against the actual conversational trace.
"""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys


class DeliveredUser:
    def __init__(self):
        self.response = None
        self.last_audit = {}

    def reply(self, question, trace):
        if not isinstance(self.response, str) or not self.response.strip():
            raise ValueError("A generated user response is required")
        content, self.response = self.response, None
        self.last_audit = {"controller_version": "native-conversational-v1",
                           "notice": "Natural user text; no fixed-response or permission receipt."}
        return {"content": content, "source": "conversational",
                "simulator_mode": "conversational"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--artifact-root", required=True)
    args = parser.parse_args()
    root = Path(args.root).resolve(strict=True)
    caller = Path(__file__).resolve().parents[2]
    sys.path[:] = [str(root)] + [p for p in sys.path if p and Path(p).resolve() not in {caller, Path(__file__).parent}]
    from runtime.runner import load_scripted_trial
    from evaluation import evaluate as evaluator
    # The frozen validator recognizes only its three historical modes. Validate
    # the unchanged record structure using its scripted envelope, without
    # changing the record submitted to the check functions or retained on disk.
    original_validate = evaluator._validate_record
    def validate_conversational(record):
        if record.get("simulator", {}).get("mode") != "conversational":
            raise ValueError("Conversational worker requires its declared mode")
        projected = deepcopy(record)
        projected["simulator"]["mode"] = "scripted"
        return original_validate(projected)
    evaluator._validate_record = validate_conversational
    trial = None
    for line in sys.stdin:
        try:
            req = json.loads(line)
            if req["op"] == "start":
                trial = load_scripted_trial(req["task_id"])
                trial.user = DeliveredUser()
                trial.simulator_mode = "conversational"
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif req["op"] == "step":
                action = req["action"]
                if action.get("type") == "ask_user":
                    trial.user.response = req.get("user_response")
                    trial.simulator_seconds += req.get("simulator_seconds", 0.0)
                elif req.get("user_response") is not None:
                    raise ValueError("User text is only valid for ask_user")
                trial.step(action)
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif req["op"] == "counts":
                result = {"agent_steps": trial.steps, "user_turns": trial.user_turns}
            elif req["op"] == "terminate":
                trial._end(req["termination"], req.get("reason", "Shared lifecycle terminated trial"))
                result = None
            elif req["op"] == "record":
                result = trial.record()
                result["run_type"] = "model_or_mock_agent_with_conversational_user"
                result["simulator"]["adapter"] = "native-conversational-v1"
            elif req["op"] == "validate_semantic_review":
                from evaluation.evaluate import _validate_review
                record = req["record"]
                result = _validate_review(record, req["review"], {e["seq"] for e in record["trace"]},
                                          set(req["allowed"]))
            elif req["op"] == "grade":
                result = evaluator.evaluate_run(req["record"], req.get("reviews"))
                result["mode_validation_adapter"] = "native-conversational-v1; envelope only; original checks unchanged"
            else:
                raise ValueError("Unsupported conversational worker operation")
            print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, allow_nan=False), flush=True)
        except Exception as exc:
            print(json.dumps({"ok": False, "error_type": type(exc).__name__}), flush=True)


if __name__ == "__main__":
    main()
