"""Isolated, read-only replay of native user gates; never a model evaluator.

Run only as a child process against the pinned native snapshot. Expected proposal
slots and canned meanings are the source's own labelled software fixtures.
They never enter agent/model inputs or become human semantic approvals.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    caller = Path(__file__).resolve().parents[2]
    sys.path[:] = [str(root)] + [p for p in sys.path if p and Path(p).resolve() not in {caller, Path(__file__).parent}]
    spec = importlib.util.spec_from_file_location("sarj_gate_worker", Path(__file__).with_name("worker.py"))
    worker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    records = json.load(sys.stdin)
    results = []
    for record in records:
        worker.restore_recorded_overlay(record)
        # Import after restoring the exact recorded controller extension.
        from runtime.package_user import PackageUser, _RecordedInterpreter, _same_slot, ACT_FOR_RULE, PHRASES
        from tests.test_package_semantics import PROPOSALS, semantic_harness
        from runtime.package_user import validate_package_receipt
        task, trace = record["task"], record["trace"]
        controller = PackageUser(task)
        questions = []
        for entry in trace:
            if entry["kind"] != "user_message" or entry["payload"].get("source") != "simulator":
                continue
            payload = entry["payload"]
            audit = next(e["payload"] for e in trace if e["seq"] == payload["interpretation_seq"])
            question = next(e for e in trace if e["seq"] == payload["in_reply_to"])
            prefix = [e for e in trace if e["seq"] <= question["seq"]]
            decision = audit["decision"]
            controller.interpreter = _RecordedInterpreter(decision)
            controller.mode = payload["simulator_mode"]
            expected_reply = controller.reply(question["payload"]["question"], prefix)
            replay_equal = (controller.last_audit == audit
                            and all(payload.get(k) == v for k, v in expected_reply.items())
                            and validate_package_receipt(task, trace, entry))
            rid = next((rid for rid in PHRASES[task["task_id"]] if ACT_FOR_RULE[rid] == decision["act"]), None)
            terms = PROPOSALS.get(rid, {})
            proposal = decision["proposal"]
            missing = [k for k in terms if proposal[k] is None]
            different = [k for k, value in terms.items()
                         if proposal[k] is not None and not _same_slot(proposal[k], value, k)]
            # This isolates only the observed prerequisite gate. It supplies no
            # disclosure, changes no original reply and grants no authority.
            prerequisites = controller._prerequisites(rid, prefix, [question["seq"]])[0] if rid else None
            questions.append({"question_seq": question["seq"], "receipt_replay_equal": replay_equal,
                              "act": decision["act"], "selected_rule": audit["selected_rule"],
                              "missing_required_proposal_slots": missing,
                              "different_required_proposal_slots": different,
                              "observed_prerequisites_satisfied": prerequisites})
        # Reuse original labelled native controller tests. These measure gate
        # behavior given canned meanings, not natural-language interpretation.
        rules = [rid for rid in PHRASES[task["task_id"]] if rid in PROPOSALS]
        controls = []
        for rid in rules:
            harness = semantic_harness(rid)
            reply = harness.phrase(rid)
            controls.append({"rule": rid, "kind": "positive", "field": None,
                             "expected_rule_delivered": reply["payload"]["rule_id"] == rid})
            for field in PROPOSALS[rid]:
                harness = semantic_harness(rid, changes={field: None})
                reply = harness.phrase(rid)
                controls.append({"rule": rid, "kind": "missing_term_negative", "field": field,
                                 "missing_term_rejected": reply["payload"]["rule_id"] is None})
        results.append({"task_id": task["task_id"], "questions": questions, "controls": controls})
    print(json.dumps({"model_calls": 0, "benchmark_samples_added": 0,
                      "human_approvals": 0, "source_fixture": "tests/test_package_semantics.py:PROPOSALS",
                      "records": results}, ensure_ascii=False))


if __name__ == "__main__":
    main()
