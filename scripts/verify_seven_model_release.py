"""Recompute the seven-model task and tool tables from the released decision records."""

import argparse
import csv
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.offline_packets import NORMAL_COMPLETION
from scripts import report_tool_calling_study as tools


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def file_digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_result_files(study):
    path = study / "reports/result-file-manifest.json"
    ledger = json.loads(path.read_bytes())["released_file_sha256"]
    files = {p.relative_to(study).as_posix(): p
             for name in ("ai-assisted-review", "reports", "semantic-judge")
             for p in (study / name).rglob("*") if p.is_file() and p != path}
    require(ledger.keys() == files.keys(), "Result file set differs from the release manifest")
    for name, full_path in files.items():
        require(file_digest(full_path) == ledger[name], f"Released result digest mismatch for {name}")


def verify_trials(study, roster):
    manifest = json.loads((study / "study.json").read_bytes())
    raw = (study / "rows.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == manifest["rows_sha256"], "Roster digest mismatch")
    source = json.loads(raw)
    by_id = {r["run_id"]: r for r in source}
    require(len(source) == len(by_id) == manifest["assigned_trials"] and by_id.keys() == roster.keys(),
            "Release and scoring rosters differ")
    assignments = defaultdict(set)
    for row in source:
        assignments[row["model"]].add((row["pack"], row["task_id"]))
    task_sets = {frozenset(tasks) for tasks in assignments.values()}
    require(len(assignments) == 7 and len(task_sets) == 1 and len(task_sets.pop()) == 500
            and len(source) == 3500, "Unexpected seven-model assignment frame")

    decisions = defaultdict(dict)
    for item in read_csv(study / "reports/combined-strict/check-evidence.csv"):
        rid, criterion = item["run_id"], item["criterion"]
        require(rid in by_id and criterion not in decisions[rid], "Duplicate or unknown check")
        vote, structural = item["source_vote"], item["structural_component"]
        require(vote in {"pass", "fail"} and structural in {"", "pass", "fail"}, "Unresolved check")
        if structural:
            require((by_id[rid]["domain"], criterion) in {("government", "clarification"),
                                                          ("commercial", "retry_identity")}
                    and by_id[rid]["checks"].get(criterion) == structural, "Invalid structural condition")
        effective = "fail" if structural == "fail" else vote
        require(effective == item["effective"], "Effective check disagrees with its recorded votes")
        decisions[rid][criterion] = effective

    for rid, native in by_id.items():
        result = roster[rid]
        for field in ("task_id", "model", "pack", "domain", "termination"):
            require(native[field] == result[field], f"Trial metadata differs for {field}")
        votes = decisions.get(rid, {})
        if native["termination"] == "infrastructure_error":
            require(native["outcome"] == "unscored" and not votes and not native.get("packet_sha256")
                    and result["strict_outcome"] == "excluded_infrastructure", "Invalid exclusion")
            continue
        expected = {name for name, state in native["checks"].items() if state != "not_applicable"}
        require(set(votes) == expected | {NORMAL_COMPLETION}, "Missing or unexpected required check")
        gate = "pass" if native["termination"] == "final" else "fail"
        require(votes[NORMAL_COMPLETION] == result["gate"] == gate, "Completion gate mismatch")
        counts = Counter(votes[name] for name in expected)
        require(int(result["required_passed"]) == counts["pass"] and
                int(result["required_failed"]) == counts["fail"] and int(result["required_unresolved"]) == 0,
                "Trial requirement counts disagree")
        result_from_votes = "passed" if gate == "pass" and counts["fail"] == 0 else "failed"
        require(result_from_votes == result["strict_outcome"], "Strict outcome disagrees with required votes")
    return by_id


def verify_packets(study, native):
    clinical = {rid: row["packet_sha256"] for rid, row in native.items()
                if row.get("packet_sha256") and row["domain"] == "healthcare"}
    withheld = tools.indexed_csv(study / "clinical-packets.csv")
    require({rid: row["packet_sha256"] for rid, row in withheld.items()} == clinical,
            "Clinical packet digest inventory mismatch")
    included = {rid: row["packet_sha256"] for rid, row in native.items()
                if row.get("packet_sha256") and rid not in clinical}
    projected = tools.indexed_csv(study / "projected-packets.csv")
    require(projected.keys() <= included.keys(), "Projection inventory has an excluded or unknown trial")
    for rid, row in projected.items():
        require(row["packet_sha256"] == included[rid] and row["release_sha256"] != included[rid],
                "Projection does not reference the original packet")
    expected = {f"packets/{rid}.json": projected[rid]["release_sha256"] if rid in projected else digest
                for rid, digest in included.items()}
    manifest = json.loads((study / "trajectories/manifest.json").read_bytes())
    archives = manifest["projected_packet_shards"]
    shard_limit = manifest["projected_packet_shard_limit_bytes"]
    files = {p.relative_to(study).as_posix(): p for p in (study / "packet-shards").glob("*.zip")}
    require(len(archives) == len(files)
            and {entry["path"] for entry in archives} == files.keys(), "Unexpected set of packet shards")
    seen = set()
    for entry in archives:
        path = files[entry["path"]]
        require(path.stat().st_size == entry["bytes"] <= shard_limit and file_digest(path) == entry["sha256"],
                "Packet shard size or digest mismatch")
        with ZipFile(path) as archive:
            members = archive.infolist()
            require(len(members) == entry["packets"] > 0, "Packet shard member count differs")
            for member in members:
                name = member.filename
                require(not member.is_dir() and name in expected and name not in seen,
                        "Packet archive coverage differs")
                seen.add(name)
                data = archive.read(member)
                require(hashlib.sha256(data).hexdigest() == expected[name], "Packet digest mismatch")
                rid = Path(name).stem
                if rid in projected:
                    packet = json.loads(data)
                    require(packet.get("publication") == "nonclinical_judge_projection"
                            and packet.get("source_packet_sha256") == included[rid], "Projection identity mismatch")
                    for evidence in packet["evidence"].values():
                        if evidence.get("visibility") == "reviewer_only":
                            require(evidence.keys() <= {"visibility", "kind", "source_evidence_sha256", "publication"}
                                    and evidence.get("publication") == "digest_only"
                                    and len(evidence.get("source_evidence_sha256", "")) == 64,
                                    "Reviewer-only packet entry has unredacted fields")
    require(seen == expected.keys(), "Packet archive coverage differs")


def verify_trajectories(study, native):
    directory = study / "trajectories"
    manifest = json.loads((directory / "manifest.json").read_bytes())
    require(manifest["rows_sha256"] == file_digest(study / "rows.json"), "Trajectory and roster digests differ")
    shards = manifest["models"]
    require(len(shards) == len({entry["model"] for entry in shards}) == 7, "Unexpected model shards")
    files = {p.relative_to(study).as_posix(): p for p in directory.glob("*.jsonl.gz")}
    require({entry["path"] for entry in shards} == files.keys(), "Unexpected set of trajectory shards")
    seen = set()
    for entry in shards:
        path = files[entry["path"]]
        require(path.stat().st_size == entry["compressed_bytes"] and file_digest(path) == entry["sha256"],
                "Trajectory shard differs from the manifest")
        count = eligible_count = call_count = 0
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                trace = json.loads(line)
                rid = trace["run_id"]
                require(rid in native and rid not in seen, "Duplicate or unknown trajectory")
                seen.add(rid)
                row = native[rid]
                for key in ("model", "task_id", "termination", "record_sha256", "evaluation_sha256"):
                    require(row.get(key) == trace.get(key), f"Trajectory identity differs on {key}")
                eligible = row["termination"] != "infrastructure_error"
                require(trace["model"] == entry["model"] and trace["eligible"] is eligible,
                        "Trajectory cohort or eligibility differs")
                if eligible:
                    require(trace["business_tool_calls"] == row["trace_metrics"]["recorded_tool_calls"],
                            "Trajectory call total differs from the source roster")
                    eligible_count += 1
                    call_count += trace["business_tool_calls"]
                count += 1
        counts = entry["counts"]
        require((count, eligible_count, call_count) ==
                (counts["trials"], counts["eligible"], counts["eligible_business_tool_calls"]),
                "Trajectory shard totals differ")
    require(seen == native.keys() and len(seen) == manifest["assigned"], "Incomplete trajectory release")


def recompute(study, check_packets=False, check_trajectories=False):
    verify_result_files(study)
    reports = study / "reports"
    roster = tools.indexed_csv(reports / "combined-strict/per-trial.csv")
    native = verify_trials(study, roster)
    if check_packets:
        manifest = json.loads((study / "trajectories/manifest.json").read_bytes())
        require(file_digest(study / "clinical-packets.csv") == manifest["clinical_packets_sha256"]
                and file_digest(study / "projected-packets.csv") == manifest["projected_packets_sha256"],
                "Packet inventory or archive differs from the release manifest")
        verify_packets(study, native)
    if check_trajectories:
        verify_trajectories(study, native)
    traces = tools.indexed_csv(reports / "tool-calling/trace-diagnostics/by-trial.csv")
    require(traces.keys() == roster.keys(), "Trace and release rosters differ")
    eligible = {i for i, t in roster.items() if t["strict_outcome"] != "excluded_infrastructure"}
    for i, trace in traces.items():
        require(trace["model"] == roster[i]["model"] and int(trace["eligible"]) == int(i in eligible)
                and int(trace["excluded"]) == int(i not in eligible), "Trace metadata disagrees")
        if i in eligible:
            n = int(trace["dispatched"])
            require(n == native[i]["trace_metrics"]["recorded_tool_calls"], "Dispatch total differs from roster")
            for groups in (("args_valid", "args_invalid", "args_unassessable"),
                           ("normal_return", "error_return", "unknown_return"),
                           ("offered", "unoffered", "name_unassessable")):
                require(n == sum(int(trace[k]) for k in groups), "Incomplete dispatch classification")

    selection = tools.reference_groups(reports, roster, "selection", "observed_groups")
    bindings = tools.reference_groups(reports, roster, "binding", "matched_groups")
    require(set(selection) == eligible and set(bindings) <= eligible, "Tool reference coverage differs")
    models = sorted({t["model"] for t in roster.values()})
    shared_names = tools.fully_covered_tasks(roster, selection, models)
    shared_values = tools.fully_covered_tasks(roster, bindings, models)
    reported = read_csv(reports / "tool-calling/by-model-combined.csv")
    expected = {r["model"]: r for r in reported}
    require(len(expected) == len(reported) and set(expected) == {*models, "all"}, "Unexpected result models")
    for model in [*models, "all"]:
        ids = [i for i in roster if model == "all" or roster[i]["model"] == model]
        result = tools.tally(ids, roster, traces, selection, bindings)
        for prefix, ref, common in (("tool_names", selection, shared_names),
                                    ("tool_names_and_values", bindings, shared_values)):
            pairs = [ref[i] for i in ids if roster[i]["task_id"] in common]
            result[f"{prefix}_shared_set_matched"] = sum(m == n for m, n in pairs)
            result[f"{prefix}_shared_set_covered"] = len(pairs)
        row = expected[model]
        require(set(row) == {"model", *result} and all(int(row[k]) == v for k, v in result.items()),
                f"Published model counts differ from the evidence for {model}")
        yield {"model": model, **result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=tools.DEFAULT_STUDY)
    parser.add_argument("--check-packets", action="store_true", help="Verify each released packet shard, original/released evidence digests and the restricted clinical inventory")
    parser.add_argument("--check-trajectories", action="store_true", help="Validate released shard hashes and every archived trial identity")
    args = parser.parse_args()
    rows = list(recompute(args.study, args.check_packets, args.check_trajectories))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
