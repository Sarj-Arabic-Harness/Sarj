"""Prepare the seven-model Sarj study from the selected trial inventory and verified exports."""

import argparse
import csv
from collections import Counter
import os
from pathlib import Path
import shutil
import sys
import tempfile
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation import offline_judge, offline_packets, offline_salman_packets, offline_salman_source
from evaluation.check_functions import digest
from evaluation.offline_trace_metrics import measure_trace
from scripts import evaluate_saved_trials as study


DEFAULT_OUTPUT = ROOT / "runs/offline-eval-combined-all-trials-20261126"
DEFAULT_INDEX = ROOT / "runs/study-inventory-20261126/combined-trials.csv"


def read_index(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check_inventory(entries):
    study.require(Counter(r["cohort"] for r in entries) == {"Mohamad": 1500, "Salman": 2000},
                  "Expected 1,500 original and 2,000 additional assignments")
    ids = {r["run_id"] for r in entries}
    study.require(len(ids) == len(entries) and all(str(UUID(k)) == k for k in ids),
                  "Expected a unique canonical run UUID for each assignment")
    workloads = {}
    for row in entries:
        assignment = row["pack_id"], row["task_id"], row["domain"], row["trial_index"]
        tasks = workloads.setdefault(row["model"], set())
        study.require(assignment not in tasks, "Duplicate model/task assignment")
        tasks.add(assignment)
        study.require((row["outcome"] == "unscored") == (row["termination"] == "infrastructure_error"),
                      "Infrastructure classification conflicts with trial outcome")
    workloads = list(workloads.values())
    study.require(len(workloads) == 7 and len(workloads[0]) == 500 and
                  all(tasks == workloads[0] for tasks in workloads),
                  "Expected the same 500 tasks for all seven models")


def local_sources(local_study, entries):
    manifest = study.read_json(local_study / "study.json")
    study.require(manifest.get("scope") == "all", "Expected the all-trial local study")
    index = Path(manifest["inventory"])
    study.require(study.file_hash(index) == manifest["inventory_sha256"], "Local inventory changed")
    verified = {r["run_id"]: r for r in read_index(index)}
    rows = {r["run_id"]: r for r in study.load_rows(local_study)}
    local_ids = {r["run_id"] for r in entries if r["cohort"] == "Mohamad"}
    study.require(local_ids == rows.keys() == verified.keys(), "Local evidence coverage differs from inventory")
    snapshots = {}
    snapshot_hashes = {}
    for row in rows.values():
        key = row["pack"], row["task_id"]
        expected = verified[row["run_id"]]["task_snapshot_sha256"]
        study.require(snapshot_hashes.setdefault(key, expected) == expected,
                      "Local agents used different snapshots for a shared task")
        if key in snapshots:
            continue
        path = (ROOT / row["attempt_path"] / "record.json").resolve()
        study.require(path.is_relative_to((ROOT / "runs").resolve()), "Local record outside study runs")
        snapshot = study.read_json(path)["task_snapshot"]
        study.require(digest(snapshot) == expected and snapshot["task_id"] == row["task_id"],
                      "Local task snapshot differs from the verified inventory")
        snapshots[key] = snapshot
    return rows, snapshots, manifest


def check_assignment(entry, source, *, local=False):
    names = ("task_id", "domain", "model", "termination", "outcome")
    for field in names:
        study.require(source[field] == entry[field], "Trial identity or native outcome differs from inventory")
    study.require(source["pack" if local else "pack_id"] == entry["pack_id"], "Trial pack differs from inventory")
    if not local:
        for field in ("trial_index", "attempt_index"):
            study.require(source[field] == int(entry[field]), "Selected attempt differs from inventory")


def trace_metrics(trace):
    events = trace["events"]
    source = trace["trace_source"]
    if source == "trace":
        return measure_trace({"trace": [dict(event["payload"], type=event["kind"]) for event in events]})
    if source in ("curation_record.trace", "team_record.trace"):
        return measure_trace({source.split(".")[0]: {"trace": events}})
    raise ValueError("Unsupported trace source in evidence export")


def salman_row(entry, diagnostic, source, read_asset, snapshot, stage):
    check_assignment(entry, diagnostic)
    checks = {k: spec["result"]["status"] for k, spec in diagnostic["checks"].items()
              if spec["definition"]["required"]}
    trace = source if source is not None else diagnostic["behavior_evidence"]
    measured = trace_metrics(trace)
    study.require(measured["recorded_tool_calls"] == diagnostic["metrics"]["tool_calls"],
                  "Exported trace omits recorded tool calls")
    row = dict(run_id=entry["run_id"], task_id=entry["task_id"], model=entry["model"],
               domain=entry["domain"], pack=entry["pack_id"], termination=entry["termination"],
               outcome=entry["outcome"], grade=entry["outcome"], checks=checks, metrics=diagnostic["metrics"],
               trace_metrics=measured, record_sha256=diagnostic["record_sha256"],
               evaluation_sha256=diagnostic["evaluation_sha256"], quality_applicable=False,
               split="main", cohort="Salman")
    if source is None:
        study.require(row["outcome"] == "unscored", "An evaluable trial is missing evidence")
        row["split"] = "excluded"
        row["exclusion_reason"] = "infrastructure_error"
        return row
    check_assignment(entry, source)
    for key in ("record_sha256", "evaluation_sha256"):
        study.require(source["source_hashes"][key] == diagnostic[key], "Packet and diagnostics source hashes differ")
    packet = offline_salman_packets.build_packet(
        source, diagnostic, snapshot, read_asset=lambda ref: read_asset(row["run_id"], ref),
    )
    required = {k for k, state in checks.items() if state != "not_applicable"} | {offline_packets.NORMAL_COMPLETION}
    study.require(set(packet["checks"]) == required, "Blinded packet omits or adds applicable criteria")
    offline_judge.make_messages(packet)
    path = stage / "packets" / (row["run_id"] + ".json")
    study.atomic_json(path, packet)
    row.update(quality_applicable=bool(packet["quality"]), audit_checks=sorted(required),
               packet_sha256=study.file_hash(path))
    return row


def prepare(index, local_study, salman_repo, output):
    study.require(not output.exists(), "Combined study already exists; use it to resume")
    entries = read_index(index)
    check_inventory(entries)
    local, snapshots, local_manifest = local_sources(local_study, entries)
    diagnostics, evidence, read_asset, provenance = offline_salman_source.read_salman_source(salman_repo)
    additional = [r for r in entries if r["cohort"] == "Salman"]
    eligible = {r["run_id"] for r in additional if r["outcome"] != "unscored"}
    study.require(set(diagnostics) == {r["run_id"] for r in additional} and set(evidence) == eligible
                  and len(eligible) == 1978, "Additional trial evidence does not match the selected inventory")
    output.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".preparing-seven-models-", dir=output.parent))
    try:
        (stage / "packets").mkdir()
        rows = []
        for entry in entries:
            run_id = entry["run_id"]
            if entry["cohort"] == "Mohamad":
                row = dict(local[run_id], cohort="Mohamad")
                check_assignment(entry, row, local=True)
                file = Path("packets") / (run_id + ".json")
                shutil.copyfile(local_study / file, stage / file)
                (stage / file).chmod(0o600)
                study.require(study.file_hash(stage / file) == row["packet_sha256"], "Local packet changed")
            else:
                row = salman_row(entry, diagnostics[run_id], evidence.get(run_id), read_asset,
                                 snapshots[entry["pack_id"], entry["task_id"]], stage)
            rows.append(row)
        excluded = [r for r in entries if r["outcome"] == "unscored"]
        with (stage / "excluded-infrastructure.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(entries[0]))
            writer.writeheader()
            writer.writerows(excluded)
        study.require(len(excluded) == 22 and sum("packet_sha256" in r for r in rows) == 3478,
                      "Combined assignment reconciliation failed")
        study.atomic_json(stage / "rows.json", rows)
        study.atomic_json(stage / "study.json", {
            "version": 2, "scope": "all", "trials": len(rows), "assigned_trials": len(rows),
            "packets": len(rows) - len(excluded), "infrastructure_excluded": len(excluded),
            "rows_sha256": study.file_hash(stage / "rows.json"), "inventory": str(index),
            "inventory_sha256": study.file_hash(index), "local_study": str(local_study),
            "local_rows_sha256": local_manifest["rows_sha256"], "salman_source": provenance,
            "packet_builder_sha256": study.file_hash(Path(offline_salman_packets.__file__)),
            "human_validation": {"cohort": "Mohamad", "source_study": str(local_study),
                                 "validation_trials": sum(r["split"] == "validation" for r in rows),
                                 "pilot_trials": sum(r["split"] == "pilot" for r in rows)},
        })
        study.publish_report(stage, rows, {}, None, "all")
        os.rename(stage, output)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    print(f"Prepared {len(rows)} assignments, {len(rows) - len(excluded)} judge packets, "
          f"{len(excluded)} infrastructure exclusions in {output}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--local-study", type=Path, default=study.ALL_TRIALS_OUTPUT)
    parser.add_argument("--salman-repo", type=Path, required=True, help="Git repository containing the evidence commit")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    prepare(args.index.resolve(), args.local_study.resolve(), args.salman_repo.resolve(), args.output.resolve())


if __name__ == "__main__":
    main()
