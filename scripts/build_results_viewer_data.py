"""Build the static Sarj results viewer from the seven-model study's released evidence."""

import argparse
import csv
import gzip
import hashlib
import json
import tempfile
from collections import Counter, defaultdict
from contextlib import ExitStack
from pathlib import Path
from zipfile import ZipFile

from results_viewer_expectations import ReferenceCatalog
from results_viewer_timeline import dialogue


ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "runs/offline-eval-combined-all-trials-20261126"
OUTPUT = ROOT / "results-viewer/data"

# These two manifests identify the privacy-reviewed release, independent of which
# checkout runs the build. Native (controlled) study inputs are a different format.
TRAJECTORY_MANIFEST = "90ff7bddeb59d4668c9e23ef336cf7a76c80d81436533a630d2c88f706aedd4d"
RESULT_MANIFEST = "b89594ed4d8201b8e4cd27f8fd763d850c963fe898d4b6747ee343a47c08cc56"

MODELS = {
    "openrouter/openai/gpt-6.1-sol": ("sol", "GPT-6.1 Sol"),
    "openrouter/qwen/qwen4-max": ("qwen4", "Qwen4 Max"),
    "openrouter/anthropic/claude-sonnet-5.5": ("claude", "Claude Sonnet 5.5"),
    "vllm/Qwen/Qwen3.8-27B": ("qwen3", "Qwen3.8-27B"),
    "vllm/inception42/Jais-3-32B": ("jais", "Jais-3-32B"),
    "vllm/QCRI/Fanar-2-27B-Instruct": ("fanar", "Fanar-2-27B-Instruct"),
    "vllm/IFM/K2-Horizon-7B": ("k2", "K2-Horizon-7B"),
}
DOMAINS = {
    "education": "Education",
    "healthcare": "Healthcare",
    "islamic": "Islamic services",
    "commercial": "Commercial support",
    "government": "Government services",
}
ADAPTER_DIAGNOSTICS = {
    "Return exactly one native function call and no free text": "The adapter required exactly one function call with no accompanying text.",
    "Business function requires its exact arguments wrapper": "The model used an invalid argument wrapper for a business function.",
    "Native final answer violates public response schema": "The final answer did not satisfy the response schema.",
    "Native action violates public schema": "The proposed action did not satisfy the action schema.",
    "Native response has no call or final answer": "The model response contained no function call or final answer.",
    "Invalid native function arguments": "The proposed function arguments were invalid.",
    "Non-JSON native arguments": "The proposed function arguments were not valid JSON.",
    "Native arguments must be an object": "The proposed function arguments were not an object.",
    "Over-limit final response": "The final response exceeded the length limit.",
    "Empty or over-limit dialogue action": "The proposed dialogue action was empty or exceeded the length limit.",
}


def verify(path, digest):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != digest:
        raise ValueError(f"Source differs from the released manifest: {path.name}")


def records(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream)


def by_run(rows):
    items = {}
    for row in rows:
        key = row["run_id"]
        if key in items:
            raise ValueError("Duplicate run in input table")
        items[key] = row
    return items


def write_json(path, data):
    with path.open("w", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        stream.write("\n")


def reference_list(value):
    return list(filter(None, value.split("|")))


def strict_checks(rows, packet):
    definitions = (packet or {}).get("checks", {})
    return [
        {
            "id": row["criterion"],
            "rule": definitions.get(row["criterion"], {}).get("rule"),
            "status": row["effective"],
            "method": row["method"],
            "source": row["source"],
            "evidence": reference_list(row["evidence_ids"]) + reference_list(row["source_pointers"]),
            "native": row["native"] or None,
            "sourceVote": row["source_vote"] or None,
            "structuralComponent": row["structural_component"] or None,
        }
        for row in rows
    ]


def failures(result, trace, diagnostics, checks):
    outcome = result["strict_outcome"]
    if outcome == "excluded_infrastructure":
        return ["An infrastructure interruption excluded this trial from scoring."]
    if outcome == "passed":
        return []
    termination = result["termination"]
    reasons = []
    if termination == "budget_exhausted":
        reasons.append("The agent exhausted its execution budget before delivering a final answer.")
    elif termination == "agent_error":
        # Map known diagnostic categories only. Arbitrary runtime text may be private.
        cause = None
        if not trace["clinical_payloads_withheld"]:
            for event in trace["events"]:
                if event["kind"] not in ("agent_error", "termination"):
                    continue
                payload = event["payload"]
                cause = ADAPTER_DIAGNOSTICS.get(payload.get("message") or payload.get("reason"))
                if cause:
                    break
        if cause:
            reasons.append(cause)
        elif diagnostics["terminal_adapter_rejection"] == "1":
            reasons.append("The runtime adapter rejected the model output before a final answer was delivered.")
        else:
            reasons.append("The agent stopped with an error. The cause was unconfirmed in the saved diagnostics.")
    missed = [check["id"] for check in checks if check["id"] != "__normal_completion__" and check["status"] == "fail"]
    if missed:
        reasons.append("Unmet required checks: " + ", ".join(missed) + ".")
    return reasons


def semantic_result(merged, original):
    if not merged:
        return None
    if original["status"] != merged["original_judge_status"]:
        raise ValueError("Original judge checkpoint does not match the merged decision")
    out = {
        "model": merged["primary_judge"],
        "originalStatus": original["status"],
        "humanValidated": merged["human_validated"],
        "status": merged["status"],
        "checks": [],
        "quality": [],
    }
    for section, field, label in (("checks", "verdict", "status"), ("quality", "score", "score")):
        original_items = (original.get("verdict", {}).get(section) or {})
        for name, item in (merged["verdict"].get(section) or {}).items():
            original_item = original_items.get(name) or {}
            out[section].append({
                "id": name,
                label: item[field],
                "originalStatus" if section == "checks" else "originalScore": original_item.get(field),
                "source": merged["item_provenance"][section][name],
                "evidence": item["evidence_ids"],
            })
    return out


def quality_scores(rid, judge, scores, reviewed):
    quality = {}
    for row in scores:
        decision, source, evidence = row["decision"], row["method"], row["evidence_ids"]
        if type(decision) is not int:
            item = reviewed[rid, row["item"]]
            decision, source, evidence = item["decision"], "deferred_quality_review", item["evidence_ids"]
        quality[row["item"]] = {"id": row["item"], "score": decision, "source": source, "evidence": evidence}
    for item in (judge or {}).get("quality", []):
        if item["id"] in quality:
            raise ValueError("A communication rating was assigned twice")
        quality[item["id"]] = {k: item[k] for k in ("id", "score", "source", "evidence")}
    return list(quality.values())


def metrics(row, result, diagnostics):
    usage = row["metrics"]
    excluded = result["strict_outcome"] == "excluded_infrastructure"
    return {
        "steps": usage.get("agent_steps"),
        "toolCalls": usage.get("tool_calls"),
        "userTurns": usage.get("user_turns"),
        "inputTokens": usage.get("input_tokens"),
        "outputTokens": usage.get("output_tokens"),
        "duration": usage.get("wall_seconds"),
        "cost": usage.get("agent_receipt_cost_usd"),
        "requiredPassed": None if excluded else int(result["required_passed"]),
        "requiredFailed": None if excluded else int(result["required_failed"]),
        "validCalls": None if excluded else int(diagnostics["args_valid"]),
        "toolErrors": None if excluded else int(diagnostics["error_return"]),
        "measurementStatus": usage.get("measurement_status"),
    }


def release_traces(study, manifest):
    indexed = {}
    for entry in manifest["models"]:
        path = study / entry["path"]
        verify(path, entry["sha256"])
        with gzip.open(path, "rb") as stream:
            for line in stream:
                row = json.loads(line)
                rid = row["run_id"]
                if rid in indexed or row["model"] != entry["model"]:
                    raise ValueError("Invalid trajectory identity")
                indexed[rid] = line
    return indexed


def release_packets(study, manifest, stack):
    archives = {}
    for entry in manifest["projected_packet_shards"]:
        path = study / entry["path"]
        verify(path, entry["sha256"])
        archive = stack.enter_context(ZipFile(path))
        for member in archive.namelist():
            rid = Path(member).stem
            if member != f"packets/{rid}.json" or rid in archives:
                raise ValueError("Invalid projected packet member")
            archives[rid] = archive
    return archives


def build(study, destination):
    manifest_path = study / "trajectories/manifest.json"
    result_path = study / "reports/result-file-manifest.json"
    verify(manifest_path, TRAJECTORY_MANIFEST)
    verify(result_path, RESULT_MANIFEST)
    manifest = json.loads(manifest_path.read_bytes())
    result_manifest = json.loads(result_path.read_bytes())
    verify(study / "rows.json", manifest["rows_sha256"])
    for name, digest in result_manifest["released_file_sha256"].items():
        verify(study / name, digest)

    roster = by_run(json.loads((study / "rows.json").read_bytes()))
    report = study / "reports"
    strict = by_run(csv_rows(report / "combined-strict/per-trial.csv"))
    diagnostics = by_run(csv_rows(report / "tool-calling/trace-diagnostics/by-trial.csv"))
    checks = defaultdict(list)
    for row in csv_rows(report / "combined-strict/check-evidence.csv"):
        checks[row["run_id"]].append(row)
    merged = by_run(records(study / "ai-assisted-review/merged-semantic-verdicts.jsonl"))
    judge_dir = study / "semantic-judge" / result_manifest["semantic_protocol"]
    checkpoints = by_run(records(judge_dir / "published-checkpoints.jsonl"))
    deferred = defaultdict(list)
    for row in records(study / "ai-assisted-review/deferred/items.jsonl"):
        if row["section"] == "quality":
            deferred[row["run_id"]].append(row)
    reviewed = {(r["run_id"], r["item"]): r for r in records(study / "ai-assisted-review/deferred-quality-review.jsonl")}
    trajectories = release_traces(study, manifest)
    if not (roster.keys() == trajectories.keys() == diagnostics.keys() == strict.keys()
            and merged.keys() == checkpoints.keys()):
        raise ValueError("Run identities differ across release inputs")

    assignments = defaultdict(dict)
    for rid, row in roster.items():
        task_key = (row["domain"], row["pack"], row["task_id"])
        model = row["model"]
        if model in assignments[task_key]:
            raise ValueError("Duplicate model–task assignment")
        assignments[task_key][model] = rid
    catalog = ReferenceCatalog(study)
    domains = []
    observed = Counter()
    eligible_quality_items = 0
    published = []
    with ExitStack() as stack:
        archives = release_packets(study, manifest, stack)
        for domain_id, domain_name in DOMAINS.items():
            tasks = []
            domain_tasks = sorted([key for key in assignments if key[0] == domain_id], key=lambda v: (v[2],v[1]))
            for ordinal, key in enumerate(domain_tasks, 1):
                _, pack, task_id = key
                public_id = f"{domain_id}-{ordinal:03d}"
                info = {"id": public_id, "taskId": task_id, "domain": domain_id, "pack": pack, "number": ordinal}
                trials = {}
                if assignments[key].keys() != MODELS.keys():
                    raise ValueError("Task is missing a model")
                for model, (model_id, _) in MODELS.items():
                    rid = assignments[key][model]
                    row = roster[rid]
                    result = strict[rid]
                    diag = diagnostics[rid]
                    packet = None
                    if rid in archives:
                        if domain_id == "healthcare" or result["strict_outcome"] == "excluded_infrastructure":
                            raise ValueError("Unexpected evaluator packet for a restricted or excluded assignment")
                        packet = json.loads(archives[rid].read(f"packets/{rid}.json"))
                        if packet["publication"] != "nonclinical_judge_projection":
                            raise ValueError("Expected a released nonclinical projection")
                    trace = json.loads(trajectories[rid])
                    transcript = dialogue(trace, packet)
                    public_initial = (packet or {}).get("evidence", {}).get("initial", {})
                    if public_initial and public_initial.get("visibility") != "public_at_start":
                        raise ValueError("The initial context is not released as task-visible evidence")
                    ref = catalog.describe(row, packet, ordinal)
                    if "title" not in info or (packet and not info["request"]):
                        info.update(title=ref["title"], request=transcript["prompt"])
                    check_items = strict_checks(checks[rid], packet)
                    judge = semantic_result(merged.get(rid), checkpoints.get(rid))
                    quality = quality_scores(rid, judge, deferred[rid], reviewed)
                    eligible_quality_items += len(quality)
                    outcome = result["strict_outcome"]
                    observed[outcome] += 1
                    trials[model_id] = {
                        **transcript,
                        "policy": public_initial.get("policy"),
                        "protocol": public_initial.get("protocol"),
                        "runId": rid, "packetDigest": row.get("packet_sha256"),
                        "model": model_id, "outcome": outcome, "termination": row["termination"],
                        "originalGrade": row["grade"],
                        "metrics": metrics(row, result, diag),
                        "checks": check_items, "expectations": ref["expectations"],
                        "groundTruth": ref["groundTruth"], "judge": judge, "quality": quality,
                        "failureReasons": failures(result, trace, diag, check_items),
                    }
                data = {**info, "trials": trials}
                relative = f"data/tasks/{public_id}.json"
                write_json(destination / "tasks" / f"{public_id}.json", data)
                tasks.append({**info, "path": relative, "outcomes": {m:x["outcome"] for m,x in trials.items()}})
                published.append(public_id)
            domains.append({"id": domain_id, "name": domain_name, "tasks": tasks})
    totals = {
        "assigned": sum(observed.values()), "eligible": observed["passed"]+observed["failed"],
        "passed": observed["passed"], "failed": observed["failed"], "excluded": observed["excluded_infrastructure"],
    }
    if (len(published), eligible_quality_items, totals, len(merged)) != (
        500, 8337, {"assigned":3500,"eligible":3478,"passed":1330,"failed":2148,"excluded":22}, 2880
    ):
        raise ValueError("Export totals differ from the seven-model study")
    index = {
        "version": 1, "models": [{"id": short, "name": name} for short,name in MODELS.values()],
        "domains": domains, "totals": totals,
    }
    write_json(destination / "index.json", index)
    return len(published), totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=OUTPUT, type=Path)
    args = parser.parse_args()
    # Build and validate every task before updating a served bundle. Publish the index last.
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent, prefix=".viewer-build-") as tmp:
        stage = Path(tmp)
        (stage / "tasks").mkdir()
        count, totals = build(STUDY, stage)
        (output / "tasks").mkdir(parents=True, exist_ok=True)
        for task in sorted((stage / "tasks").iterdir()):
            task.replace(output / "tasks" / task.name)
        (stage / "index.json").replace(output / "index.json")
    print(f"{count} tasks, {totals['assigned']} assignments, {totals['eligible']} eligible, {totals['passed']} passed.")


if __name__ == "__main__":
    main()
