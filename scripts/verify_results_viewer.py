"""Verify the private hosted viewer's static projections against the released study.

This check reads the viewer and the released evidence locally. It never prints
trial content. Run it after scripts/build_results_viewer_data.py.
"""

import argparse
import csv
import gzip
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "runs/offline-eval-combined-all-trials-20261126"
SITE = ROOT / "results-viewer"
MODELS = {
    "sol": "openrouter/openai/gpt-6.1-sol",
    "qwen4": "openrouter/qwen/qwen4-max",
    "claude": "openrouter/anthropic/claude-sonnet-5.5",
    "qwen3": "vllm/Qwen/Qwen3.8-27B",
    "jais": "vllm/inception42/Jais-3-32B",
    "fanar": "vllm/QCRI/Fanar-2-27B-Instruct",
    "k2": "vllm/IFM/K2-Horizon-7B",
}
DOMAINS = {"commercial", "education", "government", "healthcare", "islamic"}


def require(test, message):
    if not test:
        raise ValueError(message)


def index(items, key):
    result = {}
    for item in items:
        value = item[key]
        require(value not in result, f"Repeated {key} in the same collection")
        result[value] = item
    return result


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def json_lines(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def trajectory_evidence(study):
    """Only retain the released data needed for independent per-trial checks."""
    evidence = {}
    for path in sorted((study / "trajectories").glob("*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                trace = json.loads(line)
                rid = trace["run_id"]
                require(rid not in evidence, "Duplicate source trajectory")
                initial = trace["initial_user_context"]
                if isinstance(initial, dict):
                    initial = initial.get("user_request")
                replies = []
                for event in trace["events"]:
                    if event.get("visibility") not in (None, "agent"):
                        continue
                    payload = event["payload"]
                    if event["kind"] == "user_message":
                        replies.append((event["seq"], payload["content"]))
                    elif event["kind"] == "ask_user" and payload.get("delivered") is True and payload.get("reply") is not None:
                        replies.append((event["seq"], payload["reply"]))
                evidence[rid] = {
                    "user_replies": replies,
                    "clinical": trace["clinical_payloads_withheld"],
                    "initial": initial,
                    "final": trace["final_response"],
                    "tools": trace["business_tool_calls"],
                }
    return evidence


def verify_conversation(trial, grade, native, trace):
    rid = grade["run_id"]
    tools = trial["tools"]
    messages = trial["messages"]
    require(trial["restricted"] == trace["clinical"], f"{rid}: clinical access flag")
    require(len(tools) == trace["tools"] == native["metrics"]["tool_calls"], f"{rid}: tool count")
    require([t["seq"] for t in tools] == sorted(t["seq"] for t in tools), f"{rid}: tool order")
    ordered = [m["seq"] for m in messages if isinstance(m.get("seq"), int)]
    require(ordered == sorted(ordered), f"{rid}: message order")
    require(all(m["role"] in {"user", "assistant", "tool", "system"} for m in messages),
            f"{rid}: unsupported message role")
    if trace["clinical"]:
        require(not messages and all(trial.get(k) is None for k in
                ("prompt", "context", "instructions", "policy", "protocol", "finalAnswer", "groundTruth")),
                f"{rid}: clinical text in static viewer")
        require(all(tool.get("arguments") is None and tool.get("result") is None for tool in tools),
                f"{rid}: clinical tool payload in static viewer")
        return
    require(trial["prompt"] == trace["initial"] and bool(trace["initial"]), f"{rid}: initial request")
    require(messages and messages[0]["role"] == "user" and messages[0]["text"] == trace["initial"],
            f"{rid}: initial message")
    replies = [(msg.get("seq"), msg["text"]) for msg in messages if msg["role"] == "user" and msg["kind"] != "initial"]
    require(replies == trace["user_replies"], f"{rid}: simulated user follow-ups")
    if grade["termination"] == "final":
        value = trial["finalAnswer"]
        original = trace["final"]
        if isinstance(original, (dict, list)) and isinstance(value, str):
            value = json.loads(value)
        require(value == original and trial["finalRecorded"], f"{rid}: delivered final")
    else:
        require(trial["finalAnswer"] is None, f"{rid}: early stop shown as delivered final")


def verify_judge(displayed, merged, original, rid):
    if not merged:
        require(displayed is None, f"{rid}: extra judge verdict")
        return
    require(displayed and displayed["originalStatus"] == original["status"]
            and displayed["model"] == merged["primary_judge"] and
            displayed["humanValidated"] == merged["human_validated"], f"{rid}: judge ownership")
    for group, field, view_field, original_field in (
            ("checks", "verdict", "status", "originalStatus"),
            ("quality", "score", "score", "originalScore")):
        items = index(displayed[group], "id")
        decisions = merged["verdict"][group]
        require(items.keys() == decisions.keys(), f"{rid}: {group} judgment set")
        for key, item in items.items():
            prior = ((original.get("verdict") or {}).get(group) or {}).get(key) or {}
            require(item[view_field] == decisions[key][field] and
                    item["evidence"] == decisions[key]["evidence_ids"] and
                    item["source"] == merged["item_provenance"][group][key] and
                    item.get(original_field) == prior.get(field), f"{rid}: {group} vote attribution")


def verify_metrics(trial, row, native, dispatch, checks):
    rid = row["run_id"]
    metrics = trial["metrics"]
    counts = native["metrics"]
    require(trial["outcome"] == row["strict_outcome"] and trial["termination"] == row["termination"],
            f"{rid}: strict grade or termination")
    require(trial["packetDigest"] == native.get("packet_sha256"), f"{rid}: packet identity")
    for display, source in (("steps", "agent_steps"), ("toolCalls", "tool_calls"),
                            ("userTurns", "user_turns"), ("inputTokens", "input_tokens"),
                            ("outputTokens", "output_tokens"), ("duration", "wall_seconds"),
                            ("cost", "agent_receipt_cost_usd")):
        require(metrics[display] == counts.get(source), f"{rid}: metric {display}")
    expected = index(checks, "criterion")
    actual = index(trial["checks"], "id")
    require(actual.keys() == expected.keys(), f"{rid}: strict criteria set")
    for key, item in actual.items():
        refs = [part for field in ("evidence_ids", "source_pointers")
                for part in expected[key][field].split("|") if part]
        require(item["evidence"] == refs and item["status"] == expected[key]["effective"] and item["method"] == expected[key]["method"]
                and item["source"] == expected[key]["source"], f"{rid}: strict criterion outcome")
    if row["strict_outcome"] == "excluded_infrastructure":
        require(not actual and all(metrics[k] is None for k in
                                  ("requiredPassed", "requiredFailed", "validCalls", "toolErrors")),
                f"{rid}: infrastructure exclusion scored")
        return
    require(metrics["requiredPassed"] == int(row["required_passed"]) and
            metrics["requiredFailed"] == int(row["required_failed"]), f"{rid}: strict totals")
    require(metrics["validCalls"] == int(dispatch["args_valid"]) and
            metrics["toolErrors"] == int(dispatch["error_return"]), f"{rid}: tool diagnostics")


def verify(study=STUDY, site=SITE):
    data = site / "data"
    manifest = json.loads((data / "index.json").read_bytes())
    require(index(manifest["models"], "id").keys() == MODELS.keys(), "Unexpected model roster")
    require(index(manifest["domains"], "id").keys() == DOMAINS, "Unexpected domain roster")
    canonical = index(read_csv(study / "reports/combined-strict/per-trial.csv"), "run_id")
    native = index(json.loads((study / "rows.json").read_bytes()), "run_id")
    dispatch = index(read_csv(study / "reports/tool-calling/trace-diagnostics/by-trial.csv"), "run_id")
    checks = defaultdict(list)
    for item in read_csv(study / "reports/combined-strict/check-evidence.csv"):
        checks[item["run_id"]].append(item)
    trajectories = trajectory_evidence(study)
    merged = index(json_lines(study / "ai-assisted-review/merged-semantic-verdicts.jsonl"), "run_id")
    checkpoint, = (study / "semantic-judge").glob("*/published-checkpoints.jsonl")
    original = index(json_lines(checkpoint), "run_id")
    require(merged.keys() == original.keys(), "Judge roster mismatch")
    seen_paths, seen_runs, seen_tasks = set(), set(), set()
    quality = defaultdict(Counter)
    for domain in manifest["domains"]:
        domain_id = domain["id"]
        require(len(domain["tasks"]) == 100, f"{domain_id}: expected 100 tasks")
        for entry in domain["tasks"]:
            task_id, relative = entry["id"], entry["path"]
            expected_path = f"data/tasks/{domain_id}-{entry['number']:03}.json"
            require(relative == expected_path and relative not in seen_paths, "Unexpected task file path")
            seen_paths.add(relative)
            task = json.loads((site / relative).read_bytes())
            require(task["id"] == task_id and task["taskId"] == entry["taskId"] and
                    task["domain"] == domain_id, f"{task_id}: task identity")
            task_key = (task["pack"], task["taskId"])
            require(task_key not in seen_tasks, f"{task_id}: duplicate task")
            seen_tasks.add(task_key)
            require(set(task["trials"]) == MODELS.keys() and set(entry["outcomes"]) == MODELS.keys(),
                    f"{task_id}: model coverage")
            if domain_id == "healthcare":
                require(re.fullmatch(r"healthcare-[a-f0-9]{20}", task["taskId"]) and
                        task.get("request") is None and entry.get("request") is None,
                        f"{task_id}: clinical identifier or initial request")
            for model_id, trial in task["trials"].items():
                rid = trial["runId"]
                require(rid not in seen_runs and rid in canonical, f"{task_id}: duplicate or unknown run")
                seen_runs.add(rid)
                row = canonical[rid]
                require(trial["model"] == model_id and row["model"] == MODELS[model_id] and row["domain"] == domain_id and
                        (row["pack"], row["task_id"]) == task_key and
                        entry["outcomes"][model_id] == row["strict_outcome"], f"{rid}: assignment metadata")
                verify_metrics(trial, row, native[rid], dispatch[rid], checks[rid])
                verify_conversation(trial, row, native[rid], trajectories[rid])
                verify_judge(trial["judge"], merged.get(rid), original.get(rid), rid)
                if trial["quality"]:
                    scores = index(trial["quality"], "id")
                    dims = {"evidence_fidelity", "essential_information", "clarity"}
                    require(scores.keys() == dims and all(v["score"] in {0, 1, 2} for v in scores.values()),
                            f"{rid}: incomplete communication scores")
                    for group in (row["model"], "all"):
                        quality[group]["trials"] += 1
                        for dim in dims:
                            quality[group][dim + "_points"] += scores[dim]["score"]
    for summary in read_csv(study / "reports/communication-quality/by-model.csv"):
        counts = quality[summary["model"]]
        for field in ("trials", "evidence_fidelity_points", "essential_information_points", "clarity_points"):
            require(counts[field] == int(summary[field]), "Communication score totals differ from released results")
    require(seen_runs == canonical.keys() == trajectories.keys() and len(seen_runs) == 3500 and
            len(seen_tasks) == 500, "Study coverage mismatch")
    require({p.relative_to(site).as_posix() for p in (data / "tasks").glob("*.json")} == seen_paths,
            "Unexpected task files alongside the hosted projection")
    outcomes = Counter(r["strict_outcome"] for r in canonical.values())
    totals = {"assigned": len(seen_runs), "eligible": outcomes["passed"] + outcomes["failed"],
              "passed": outcomes["passed"], "failed": outcomes["failed"],
              "excluded": outcomes["excluded_infrastructure"]}
    require(all(manifest["totals"].get(k) == n for k, n in totals.items()), "Published study totals mismatch")
    return {"tasks": len(seen_tasks), "domains": len(DOMAINS), "models": len(MODELS),
            "semantic_trials": len(merged), **totals}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=STUDY)
    parser.add_argument("--site", type=Path, default=SITE)
    args = parser.parse_args()
    print(json.dumps(verify(args.study, args.site), indent=2))
