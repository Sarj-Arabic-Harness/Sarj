"""Verify the archived 100 Qwen trials using Python 3.11+ and no model calls."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import tarfile

ROOT = Path(__file__).resolve().parent
RUN = ROOT / "output/qwen-100-workflow-20261205"

def read(path):
    return json.loads(path.read_bytes())

def digest(obj):
    data = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main(archive):
    frozen = read(RUN / "backup/verification.json")
    with archive.open("rb") as stream:
        require(hashlib.file_digest(stream, "sha256").hexdigest() == frozen["archive_sha256"], "Archive checksum differs")
    results = read(RUN / "results.json")
    cases = {c["task_id"]: c for c in read(RUN / "condition.json")["cases"]}
    rows = results["rows"]
    require(len(rows) == len(cases) == len({r["case"] for r in rows}) == 100, "Unexpected trial count")
    require({r["case"] for r in rows} == set(cases), "Trial IDs differ from agreed selection")
    model = read(RUN / "serving/deployments.json")["qwen"]["model"]
    folders = {str(PurePosixPath(r["receipt"]).parent): r for r in rows}
    require(len(folders) == 100, "Duplicate result location")
    checked = {p: {} for p in folders}
    outcomes = Counter()
    domains = {}
    matched_summaries = set()
    manifest = None
    actual_hashes = {}
    native_text_errors = 0
    simulator_calls = 0
    for row in rows:
        domains.setdefault(row["domain"], Counter())[row["outcome"]] += 1
    with tarfile.open(archive, "r|gz") as stream:
        for member in stream:
            path = PurePosixPath(member.name)
            require(not path.is_absolute() and ".." not in path.parts and (member.isfile() or member.isdir()), "Unexpected archive path")
            if not member.isfile():
                continue
            require(member.name not in actual_hashes, "Duplicate evidence member")
            data = stream.extractfile(member).read()
            if member.name == "ARCHIVE-SHA256SUMS":
                require(manifest is None, "Duplicate manifest")
                require(hashlib.sha256(data).hexdigest() == frozen["manifest_sha256"], "Manifest checksum differs")
                manifest = dict((name, value) for value, name in (line.split("  ", 1) for line in data.decode().splitlines()))
                continue
            actual_hashes[member.name] = hashlib.sha256(data).hexdigest()
            if member.name in ("condition.json", "results.json"):
                require(data == (RUN / member.name).read_bytes(), member.name)
                matched_summaries.add(member.name)
            folder = str(path.parent)
            if folder not in folders:
                continue
            name = path.name
            row = folders[folder]
            case = cases[row["case"]]
            seen = checked[folder]
            if name.startswith("harness-epoch-") and name.endswith(".jsonl"):
                require(member.size > 0 and name not in seen, "Invalid harness trace")
                seen[name] = True
            if name not in ("record.json", "evaluation.json", "complete.json"):
                continue
            require(name not in seen, "Duplicate archive entry")
            obj = json.loads(data)
            if name == "complete.json":
                seen[name] = obj
                continue
            require(obj["task_id"] == case["runner_id"] and row["domain"] == case["domain"], folder)
            seen[name] = (digest(obj), obj["run_id"])
            if name == "record.json":
                require(obj["execution_kind"] == "evaluated_agent" and digest(obj["task_snapshot"]) == case["task_sha256"], folder)
                calls = obj["agent"]["inference_calls"]
                returned = [c["returned_model"] for c in calls if c.get("returned_model")]
                require(returned and set(returned) == {model} and len(calls) == row["model_calls"], folder)
                require(len(returned) == row["returned_qwen"] and obj["termination"] == row["stop"], folder)
                sim = len((obj.get("user_simulator") or {}).get("inference_calls", []))
                errors = sum(c.get("error_type") == "native_tool_call_returned_as_text" for c in calls)
                require(sim == row["simulator_calls"] and errors == row["dispatch_as_text"], folder)
                simulator_calls += sim
                native_text_errors += errors
            else:
                outcome = obj["status"]
                if outcome == "scored":
                    outcome = "passed" if obj["task_success"] else "failed"
                require(outcome == row["outcome"], folder)
                outcomes[outcome] += 1
    require(actual_hashes == manifest and len(actual_hashes) == frozen["evidence_files"], "Evidence inventory differs")
    for folder, seen in checked.items():
        rec, run_id = seen["record.json"]
        grade, evaluation_id = seen["evaluation.json"]
        receipt = seen["complete.json"]
        require(run_id == evaluation_id and rec == folders[folder]["record_sha256"], folder)
        require(receipt == {"record_sha256": rec, "evaluation_sha256": grade}, folder)
        require(any(name.endswith(".jsonl") for name in seen), "Missing trace: " + folder)
    require(matched_summaries == {"condition.json", "results.json"}, "Missing frozen summary")
    require(dict(outcomes) == results["by_outcome"] and domains == results["by_domain"], "Outcome totals differ")
    require(simulator_calls == results["simulator_calls"] and native_text_errors == results["native_text_errors"], "Call counts differ")
    print(json.dumps({"verified_cases": len(checked), "outcomes": outcomes, "simulator_calls": simulator_calls,
                      "native_call_as_text_errors": native_text_errors}, sort_keys=True))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    main(parser.parse_args().archive)
