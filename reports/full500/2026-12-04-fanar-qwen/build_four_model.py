"""Verify the four-model public export, or rebuild it from the hosted Sarj receipts."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
from uuid import UUID

OUT = Path(__file__).resolve().parent / "outputs"
GPU_CSV_HASH = "7778e6b581bfd826cad7d2fb393a91b6967e4ad102198196977f0d95693dfd53"
HARNESS = "d1753d53703a6b1b6dc686fe41fda6179985bdc54fb71389c952615ef60a6956"
PROVENANCE = "eb017f6bb9135c6a91eea7bea437da514a954eb265d8edff5458ac0683789e79"
GPU_MODELS = ("QCRI/Fanar-2-27B-Instruct", "Qwen/Qwen3.8-27B")
HOSTED = {
    "sol": ("bedrock/openai.gpt-6.1-sol", "openai.gpt-6.1-sol",
            "48b06d50-31b2-483b-b5e8-00da9521aeab",
            "082fd041d63d61b238e72f4b10a94cfcbca63853a7b220d0fb1b3089213c917e"),
    "sonnet": ("bedrock/us.anthropic.claude-sonnet-5-5", "claude-sonnet-5-5",
               "7430327d-095a-4475-870b-6b8a2244fee6",
               "971f5f61131ed28d2f6964a9d105f481100f917127e662d1718d06f6346af05a"),
}
MODELS = (*GPU_MODELS, *(spec[0] for spec in HOSTED.values()))
DOMAINS = ("commercial", "education", "government", "healthcare", "islamic")
OUTCOMES = ("passed", "failed", "pending_review", "unscored")
COLUMNS = "model domain pack_id task_id trial_index attempt_index run_id termination outcome tool_calls model_requests".split()
RECEIPTS = "model task_id run_id record_sha256 evaluation_sha256 public_row_sha256".split()
# This fingerprint binds the hosted public rows to the original complete.json checkpoints.
HOSTED_RECEIPTS_HASH = "09c71ef9bf936ea8c6c06ccb5027558fa652f2ebad4475b3838fe4fce09cfef7"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(value):
    return sha(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode())


def read_json(path):
    def unique_keys(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), f"Duplicate JSON key in {path.name}")
        return obj

    def reject_constant(value):
        raise ValueError(f"Invalid JSON number {value} in {path.name}")

    return json.loads(path.read_bytes(), object_pairs_hook=unique_keys, parse_constant=reject_constant)


def csv_bytes(columns, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def read_csv(path, columns):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == columns, f"Unexpected columns in {path.name}")
        rows = list(reader)
    require(all(None not in row and all(row.values()) for row in rows), f"Incomplete rows in {path.name}")
    return rows


def origin_cases():
    path = OUT / "selected-trials.csv"
    require(sha(path.read_bytes()) == GPU_CSV_HASH, "Original GPU export hash differs")
    rows = read_csv(path, COLUMNS)
    cases = {r["task_id"]: (r["domain"], r["pack_id"]) for r in rows if r["model"] == GPU_MODELS[0]}
    require(Counter(domain for domain, _ in cases.values()) == {d: 50 for d in DOMAINS}, "GPU roster differs")
    for task, (domain, _) in cases.items():
        if domain == "healthcare":
            require(re.fullmatch(r"healthcare-[0-9a-f]{20}", task), "Expected public healthcare alias")
    return rows, cases


def outcome(evaluation):
    status, success = evaluation["status"], evaluation["task_success"]
    if status == "scored" and type(success) is bool:
        return "passed" if success else "failed"
    require(status in ("pending_review", "unscored") and success is None, "Inconsistent evaluator outcome")
    return status


def trial_stats(rows):
    grades = Counter(r["outcome"] for r in rows)
    return {
        "trials": len(rows),
        "outcomes": {outcome: grades[outcome] for outcome in OUTCOMES},
        "terminations": dict(sorted(Counter(r["termination"] for r in rows).items())),
        "trials_with_tool_calls": sum(int(r["tool_calls"]) > 0 for r in rows),
        "tool_calls": sum(int(r["tool_calls"]) for r in rows),
        "model_requests": sum(int(r["model_requests"]) for r in rows),
    }


def verify_rows(gpu, cases, rows, receipts):
    require([r for r in rows if r["model"] in GPU_MODELS] == gpu, "GPU rows differ from original")
    require(len(rows) == 1000 and len({r["run_id"] for r in rows}) == 1000, "Missing or reused run ID")
    expected = {(m, task) for m in MODELS for task in cases}
    require({(r["model"], r["task_id"]) for r in rows} == expected, "Four-model case coverage differs")
    for r in rows:
        require(cases[r["task_id"]] == (r["domain"], r["pack_id"]), "Wrong case domain or pack")
        require(r["trial_index"] == r["attempt_index"] == "1", "Expected one original attempt per trial")
        require(str(UUID(r["run_id"])) == r["run_id"] and r["outcome"] in OUTCOMES, "Invalid trial ID or outcome")
        for k in ("model_requests", "tool_calls"):
            require(re.fullmatch(r"0|[1-9][0-9]*", r[k]), f"Invalid {k}")
    hosted = {r["run_id"]: r for r in rows if r["model"] not in GPU_MODELS}
    require(len(receipts) == 500 and {r["run_id"] for r in receipts} == set(hosted), "Hosted receipt coverage differs")
    for receipt in receipts:
        row = hosted[receipt["run_id"]]
        require(all(row[k] == receipt[k] for k in ("model", "task_id")), "Wrong receipt identity")
        require(all(re.fullmatch(r"[0-9a-f]{64}", receipt[k]) for k in RECEIPTS[-3:]), "Invalid receipt digest")
        require(digest(row) == receipt["public_row_sha256"], "Exported row differs from receipt index")
    require(digest(receipts) == HOSTED_RECEIPTS_HASH, "Hosted checkpoint index fingerprint differs")


def summary(rows):
    models = {}
    for model in MODELS:
        selected = [r for r in rows if r["model"] == model]
        models[model] = {**trial_stats(selected), "by_domain": {
            d: trial_stats([r for r in selected if r["domain"] == d]) for d in DOMAINS
        }}
    return {"cases": 250, "models": models, "trials": len(rows)}


def public_id(task, domain):
    if domain == "healthcare":
        return "healthcare-" + sha(b"sarj-release-task-v1\0" + task.encode())[:20]
    return task


def hosted_row(folder, config_hash, experiment, spec, case):
    model, returned, _, _ = spec
    domain, pack = case
    marker, record, evaluation = [read_json(folder / (name + ".json"))
                                  for name in ("complete", "record", "evaluation")]
    require(marker == {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)},
            "Hosted record/evaluation checkpoint mismatch")
    task = folder.parents[1].name
    expected = {"task_id": task, "pack_id": pack, "trial_index": 1, "attempt_index": 1,
                "execution_kind": "evaluated_agent", "run_id": record["run_id"], "termination": record["termination"]}
    require(all(record[k] == evaluation[k] == v for k, v in expected.items()), "Trial/evaluation identity mismatch")
    snapshot = record["task_snapshot"]
    require(snapshot["task_id"] == task and snapshot["domain"] == evaluation["domain"] == domain, "Wrong task snapshot")
    require((record["experiment_id"], record["config_sha256"], record["provenance_sha256"]) ==
            (experiment, config_hash, PROVENANCE), "Record belongs to another experiment or revision")
    agent = record["agent"]
    require((agent["adapter"], agent["model"], agent["harness_sha256"]) ==
            ("sarj_arabic_harness", model, HARNESS), "Wrong evaluated agent")
    simulator = record["user_simulator"]
    require(simulator["mode"] == ("none" if domain == "government" else "conversational"), "Wrong user role")
    for call in simulator.get("inference_calls", []):
        require(call["returned_model"] == "gpt-5.4-mini-2026-03-17", "Wrong user simulator")
    calls = agent["inference_calls"]
    requested = model.split("/", 1)[1]
    for call in calls:
        require(call["request"]["model"] == requested, "Wrong request model")
        require(call.get("returned_model") == returned or
                (call.get("returned_model") is None and record["termination"] == "infrastructure_error"),
                "Unexpected returned model")
    metrics = record["metrics"]
    require(len(calls) == metrics["agent_inference_attempts"] == metrics["agent_calls"] and len(calls) > 0,
            "Incomplete evaluated-model request accounting")
    require(type(metrics["tool_calls"]) is int and metrics["tool_calls"] >= 0, "Missing pack tool counter")
    row = {"model": model, "domain": domain, "pack_id": pack, "task_id": public_id(task, domain),
           "trial_index": "1", "attempt_index": "1", "run_id": record["run_id"], "termination": record["termination"],
           "outcome": outcome(evaluation), "tool_calls": str(metrics["tool_calls"]), "model_requests": str(len(calls))}
    receipt = {k: row[k] for k in ("model", "task_id", "run_id")}
    receipt.update(marker, public_row_sha256=digest(row))
    return row, receipt


def extract(run_root, cases):
    rows, receipts = [], []
    restored = (run_root / "hosted-inventory.json").is_file()
    trials = run_root / "trials" if restored else run_root
    manifests = run_root / "provenance" if restored else run_root
    for label, spec in HOSTED.items():
        model, _, experiment, config_hash = spec
        directory = trials / label
        manifest = read_json(manifests / label / "experiment.json")
        config = manifest["config"]
        require(manifest["experiment_id"] == experiment and digest(manifest["provenance"]) == PROVENANCE and
                digest(config) == manifest["config_sha256"] == config_hash, "Wrong hosted run manifest")
        require(config["agent"] == {"type": "arabic_harness", "model": model, "harness_sha256": HARNESS} and
                config["user_simulator"]["model"] == "openai/gpt-5.4-mini", "Unexpected manifest roles")
        roster = set(config["task_ids"])
        require(len(roster) == len(config["task_ids"]) == 500, "Unexpected hosted source roster")
        sources = {}
        for raw in roster:
            task = raw if raw in cases else public_id(raw, "healthcare")
            if task in cases:
                require(public_id(raw, cases[task][0]) == task and task not in sources, "Invalid public ID or collision")
                sources[task] = raw
        require(set(sources) == set(cases), "Hosted manifest does not contain the GPU cohort")
        for task, (domain, pack) in cases.items():
            raw = sources[task]
            candidates = list(directory.glob(f"*/{raw}/trial-*/attempt-*"))
            folder = directory / pack / raw / "trial-001" / "attempt-001"
            require(candidates == [folder], f"Missing or ambiguous matched attempt for {model} / {task}")
            row, receipt = hosted_row(folder, config_hash, experiment, spec, (domain, pack))
            rows.append(row)
            receipts.append(receipt)
    return rows, receipts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-root", type=Path,
                        help="original structured-final run directory or verified hosted-archive restore destination")
    parser.add_argument("--write", action="store_true", help="regenerate the three four-model exports from --run-root")
    args = parser.parse_args()
    if args.write and not args.run_root:
        parser.error("--write requires --run-root")
    gpu, cases = origin_cases()
    if args.run_root:
        hosted, receipts = extract(args.run_root, cases)
        rows = gpu + hosted
    else:
        rows = read_csv(OUT / "four-model-trials.csv", COLUMNS)
        receipts = read_csv(OUT / "hosted-receipts.csv", RECEIPTS)
    verify_rows(gpu, cases, rows, receipts)
    artifacts = {"four-model-trials.csv": csv_bytes(COLUMNS, rows),
                 "hosted-receipts.csv": csv_bytes(RECEIPTS, receipts),
                 "four-model-summary.json": (json.dumps(summary(rows), indent=2) + "\n").encode()}
    if args.write:
        with tempfile.TemporaryDirectory(dir=OUT) as tmp:
            for name, content in artifacts.items():
                (Path(tmp) / name).write_bytes(content)
            for name in artifacts:
                (Path(tmp) / name).replace(OUT / name)
    else:
        for name, content in artifacts.items():
            require((OUT / name).read_bytes() == content, f"{name} differs from the verified data")
    print(f"Verified {len(rows)} trials across 4 models, {len(cases)} cases and {len(receipts)} hosted checkpoints.")


if __name__ == "__main__":
    main()
