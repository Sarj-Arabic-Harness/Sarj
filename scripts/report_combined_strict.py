"""Build the seven-model strict endpoint offline from saved, separately attributed item decisions."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.offline_audit_reporting import _csv, audit_strict_vote
from evaluation.offline_judge import CHECK_VALUES, validate_verdict
from evaluation.offline_packets import NORMAL_COMPLETION
from scripts import evaluate_saved_trials as study
from scripts.judge_semantic_trials import Campaign, worker

OPEN = "insufficient_evidence"
MERGED = "merged-semantic-verdicts.jsonl"
FINAL = "deferred-final-282.jsonl"
BASE = "deferred/items.jsonl"
REVIEW = "deferred-check-review.jsonl"
GOV = "deferred-government-adjudication.jsonl"
STRICT = {"pass": "passed", "fail": "failed", "abstain": "unresolved"}
GUARDS = {("government", "clarification"), ("commercial", "retry_identity")}


def jsonlines(path):
    with path.open(encoding="utf-8") as stream:
        yield from map(json.loads, stream)


def decision(row):
    vote = row["decision"] if row["decision"] is not None else OPEN
    study.require(vote in CHECK_VALUES, "Unknown deferred check decision")
    return vote


def indexed_checks(study_path, rows):
    folder = study_path / "ai-assisted-review"
    overview = study.read_json(folder / "overview.json")
    entries = {}
    paths = [BASE, REVIEW, GOV]
    if (folder / FINAL).exists():
        paths.append(FINAL)
    file_hashes = {path: study.file_hash(folder / path) for path in paths}
    baseline = {}
    for name in paths:
        if name != FINAL:
            study.require(file_hashes[name] == overview["deferred_input_hashes"][name],
                          "Deferred input differs from verified review snapshot")
        seen = set()
        prior_open = {key for key, (_, value) in entries.items() if decision(value) == OPEN}
        for entry in jsonlines(folder / name):
            if entry["section"] != "checks":
                study.require(name == BASE, "Unexpected section in check overlay")
                continue
            key = entry["run_id"], entry["item"]
            row = rows[key[0]]
            study.require(key not in seen and row.get("packet_sha256"), "Duplicate or excluded deferred item")
            study.require(name != GOV or row["domain"] == "government", "Wrong follow-up domain")
            if name != GOV or "packet_sha256" in entry:
                study.require(entry["packet_sha256"] == row["packet_sha256"], "Deferred packet mismatch")
            if name == BASE:
                study.require(entry["evaluation_sha256"] == row["evaluation_sha256"], "Native input mismatch")
            else:
                study.require(key in prior_open, "Follow-up must address an open check")
            if name == FINAL:
                study.require(entry["prior_decision"] == baseline[key] and
                              all(entry[k] == row[k] for k in ("record_sha256", "evaluation_sha256")),
                              "Final follow-up differs from prior decision or retained inputs")
            decision(entry)
            seen.add(key)
            entries[key] = (name, entry)
        if name in (REVIEW, FINAL):
            study.require(seen == prior_open, "Incomplete deferred follow-up")
        if name == GOV:
            baseline = {key: decision(value) for key, (_, value) in entries.items()}
    return entries, baseline, file_hashes


def build_report(source):
    camp = Campaign(source)
    folder = source / "ai-assisted-review"
    rows = {r["run_id"]: r for r in study.load_rows(source)}
    task_sets = defaultdict(set)
    for row in rows.values():
        task_sets[row["model"]].add((row["pack"], row["task_id"]))
    study.require(len(rows) == 3500 and len(task_sets) == 7 and
                  len({frozenset(tasks) for tasks in task_sets.values()}) == 1 and
                  len(next(iter(task_sets.values()))) == 500, "Unexpected seven-model assignment frame")
    deferred, baseline, hashes = indexed_checks(source, rows)
    semantic = {}
    for record in jsonlines(folder / MERGED):
        rid = record["run_id"]
        study.require(rid not in semantic, "Duplicate merged semantic trial")
        semantic[rid] = record
    study.require(semantic.keys() == camp.jobs.keys(), "Missing or unexpected merged semantic trial")
    trial_rows, item_rows = [], []
    for rid, row in rows.items():
        trial = {key: row[key] for key in ("run_id", "task_id", "model", "domain", "pack", "termination")}
        trial.update(native_outcome=row["outcome"], native_grade=row["grade"],
                     semantic_routed=rid in semantic, gate="",
                     required_passed=0, required_failed=0, required_unresolved=0, required_open_before_final_review=0)
        if not row.get("packet_sha256"):
            study.require(row["termination"] == "infrastructure_error" and row["outcome"] == "unscored",
                          "Unexpected infrastructure exclusion")
            trial.update(strict_outcome="excluded_infrastructure", before_final_review="excluded_infrastructure")
            trial_rows.append(trial)
            continue
        packet = study.load_packet(source, row)
        expected = {k for k, v in row["checks"].items() if v != "not_applicable"} | {NORMAL_COMPLETION}
        study.require(expected == set(row["audit_checks"]) == packet["checks"].keys(), "Required check set differs")
        semantic_checks = {}
        provenance = {}
        interpretations = {}
        if rid in semantic:
            record = semantic[rid]
            job = camp.jobs[rid]
            study.require(all(record[k] == v for k, v in camp.identity(job).items())
                          and record["model_evaluated"] == row["model"]
                          and record["original_checkpoint_sha256"] == study.file_hash(camp.record_path(job)),
                          "Semantic trial identity or checkpoint changed")
            projected = camp.router.project(row, packet)
            study.require(study.digest(projected) == job["scoped_sha256"], "Scoped packet changed")
            checked = validate_verdict(projected, record["verdict"])
            semantic_checks = checked["checks"]
            provenance = record["item_provenance"]["checks"]
            study.require(semantic_checks.keys() == provenance.keys(), "Incomplete semantic attribution")
            interpretations = projected["checks"]
        composed, before_final = {}, {}
        for criterion in sorted(expected):
            key = rid, criterion
            study.require((key in deferred) != (criterion in semantic_checks), "Incomplete or overlapping routing")
            native = row["checks"].get(criterion, "")
            guard = quality_conflict = ""
            if criterion in semantic_checks:
                outcome = semantic_checks[criterion]["verdict"]
                src, method = MERGED, provenance[criterion]
                cited = semantic_checks[criterion]["evidence_ids"]
                pointers = []
                input_vote = outcome
                if interpretations[criterion].get("interpretation") and (row["domain"], criterion) in GUARDS:
                    study.require(native in ("pass", "fail"), "Structural component is missing")
                    guard = native
                    pointers = [f"rows.json/{rid}/checks/{criterion}"]
                    if native == "fail":
                        outcome = "fail"
                previous = outcome
            else:
                src, item = deferred.pop(key)
                outcome = input_vote = decision(item)
                method = item.get("method") or item.get("disposition") or "supplemental_review"
                previous = baseline[key]
                cited = item["evidence_ids"]
                pointers = item.get("source_pointers", [])
                if src == GOV and "native_evidence_fidelity" in item and rid in semantic:
                    quality = semantic[rid]["verdict"]["quality"].get("evidence_fidelity")
                    if quality and quality["score"] != item["native_evidence_fidelity"]:
                        quality_conflict = f"merged={quality['score']},adjudicated={item['native_evidence_fidelity']}"
            study.require(all(ref in packet["evidence"] for ref in cited) and
                          (outcome == OPEN or cited or pointers), "Missing check evidence reference")
            composed[criterion] = {"verdict": outcome}
            before_final[criterion] = {"verdict": previous}
            item_rows.append(dict(run_id=rid, criterion=criterion, native=native, source=src, method=method,
                                  source_vote=input_vote, structural_component=guard,
                                  quality_disagreement=quality_conflict, before_final_review=previous,
                                  effective=outcome, evidence_ids="|".join(cited), source_pointers="|".join(pointers)))
        trial["gate"] = composed[NORMAL_COMPLETION]["verdict"]
        checks = Counter(v["verdict"] for k, v in composed.items() if k != NORMAL_COMPLETION)
        trial.update(required_passed=checks["pass"], required_failed=checks["fail"], required_unresolved=checks[OPEN],
                     required_open_before_final_review=sum(v["verdict"] == OPEN for k, v in before_final.items()
                                                           if k != NORMAL_COMPLETION),
                     strict_outcome=STRICT[audit_strict_vote({"checks": composed})],
                     before_final_review=STRICT[audit_strict_vote({"checks": before_final})])
        trial_rows.append(trial)
    study.require(not deferred, "Deferred rows outside eligible required checks")
    study.require(len(item_rows) == camp.coverage["semantic_checks"] + camp.coverage["deferred_checks"],
                  "Eligibility or check count differs from routing")
    destination = source / "reports" / "combined-strict"
    destination.mkdir(parents=True, exist_ok=True)
    excluded_tasks = {(t["pack"], t["task_id"]) for t in trial_rows if t["strict_outcome"] == "excluded_infrastructure"}
    for trial in trial_rows:
        trial["eligible_for_all_models"] = (trial["pack"], trial["task_id"]) not in excluded_tasks
    models = [summarize(model, [r for r in trial_rows if r["model"] == model]) for model in sorted(task_sets)]
    all_models = summarize("all", trial_rows)
    _csv(destination / "per-trial.csv", trial_rows[0].keys(), trial_rows)
    _csv(destination / "per-model.csv", all_models.keys(), models + [all_models])
    _csv(destination / "check-evidence.csv", item_rows[0].keys(), item_rows)
    summary = dict(overall=all_models, by_model=models, eligible_check_and_gate_count=len(item_rows),
                   quality_score_disagreements=sum(bool(i["quality_disagreement"]) for i in item_rows),
                   structural_failures_overriding_semantic_passes=sum(
                       i["structural_component"] == "fail" and i["source_vote"] == "pass" for i in item_rows),
                   human_validated=False, rows_sha256=study.file_hash(source / "rows.json"), protocol=camp.revision,
                   source_sha256={**hashes, MERGED: study.file_hash(folder / MERGED)})
    study.atomic_json(destination / "summary.json", summary)
    return summary


def summarize(model, trials):
    counts = Counter(trial["strict_outcome"] for trial in trials)
    assigned = len(trials)
    eligible = assigned - counts["excluded_infrastructure"]
    common = [t for t in trials if t["eligible_for_all_models"]]
    common_passes = sum(t["strict_outcome"] == "passed" for t in common)
    return dict(model=model, assigned=assigned, eligible=eligible, excluded=counts["excluded_infrastructure"],
                semantic_routed=sum(t["semantic_routed"] for t in trials),
                all_deferred=eligible - sum(t["semantic_routed"] for t in trials),
                passed=counts["passed"], failed=counts["failed"], unresolved=counts["unresolved"],
                pass_pct_eligible=round(100 * counts["passed"] / eligible, 4),
                pass_pct_assigned=round(100 * counts["passed"] / assigned, 4),
                common_eligible_assignments=len(common), common_set_passed=common_passes,
                pass_pct_common_tasks=round(100 * common_passes / len(common), 4) if common else None,
                open_required_checks=sum(t["required_unresolved"] for t in trials),
                open_checks_before_final_review=sum(t["required_open_before_final_review"] for t in trials),
                trial_outcomes_changed_by_final_review=sum(t["before_final_review"] != t["strict_outcome"] for t in trials))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=worker.COMBINED_OUTPUT)
    print(json.dumps(build_report(parser.parse_args().study)["overall"], indent=2))
