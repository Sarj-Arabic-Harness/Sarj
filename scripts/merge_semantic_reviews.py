"""Export the effective semantic verdict and item provenance for each trial, offline."""
from collections import Counter
from pathlib import Path
import fcntl
import json
import os
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.offline_judge import validate_verdict
from scripts import evaluate_saved_trials as study
from scripts.judge_semantic_trials import Campaign, worker


def merge(study_path):
    camp = Campaign(study_path)
    folder = study_path / "ai-assisted-review"
    reviews_path = folder / "semantic-item-review.json"
    overview = study.read_json(folder / "overview.json")
    study.require(overview["semantic_review_sha256"] == study.file_hash(reviews_path)
                  and overview["semantic_protocol"] == camp.revision, "Review snapshot differs")
    reviews = {}
    for row in study.read_json(reviews_path):
        key = (row["run_id"], row["section"], row["item"])
        study.require(key not in reviews and row["protocol"] == camp.revision, "Invalid review identity")
        reviews[key] = row

    out = folder / "merged-semantic-verdicts.jsonl"
    counts = Counter()
    with (camp.folder.parent / "run.lock").open("rb") as lock:
        fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
        records = camp.load_records()
        study.require(records.keys() == camp.jobs.keys(), "Some trials still lack a checkpoint")
        tmp = None
        try:
            with NamedTemporaryFile(mode="w", dir=folder, encoding="utf-8", delete=False) as stream:
                tmp = Path(stream.name)
                for name, job in sorted(camp.jobs.items()):
                    record = records[name]
                    packet = camp.packet(job)
                    base = record["status"] == "provisional"
                    flags = {(f["section"], f["item"]) for f in record.get("review_flags", [])}
                    verdict = {"checks": {}, "quality": {}}
                    provenance = {"checks": {}, "quality": {}}
                    open_items = 0
                    for section, field in (("checks", "verdict"), ("quality", "score")):
                        for item in packet[section]:
                            original = record["verdict"][section][item] if base else None
                            row = reviews.pop((name, section, item), None)
                            required = not base or (section, item) in flags
                            study.require(required == (row is not None), "Review scope differs from checkpoint")
                            if row is None:
                                effective = original
                                origin = "original_judge"
                            else:
                                expected = "flagged_provisional" if base else record["status"]
                                study.require(row["source"] == expected and
                                              row["semantic_packet_sha256"] == job["scoped_sha256"],
                                              "Review input differs from checkpoint")
                                if row["disposition"] == "supported":
                                    value = row["decision"]
                                    study.require(value not in (None, "insufficient_evidence"), "Empty supported decision")
                                    if not base:
                                        origin = "review_supplied_missing_verdict"
                                    elif original[field] == value:
                                        origin = "review_confirmed"
                                    elif original[field] in (None, "insufficient_evidence"):
                                        origin = "review_resolved_abstention"
                                    else:
                                        origin = "review_corrected"
                                else:
                                    study.require(row["disposition"] == "needs_review", "Unexpected review state")
                                    value = "insufficient_evidence" if section == "checks" else None
                                    origin = "unresolved"
                                    open_items += 1
                                effective = {field: value, "reason": row["reason"], "evidence_ids": row["evidence_ids"]}
                            verdict[section][item] = effective
                            provenance[section][item] = origin
                            counts[origin] += 1
                    validate_verdict(packet, verdict)
                    status = "partially_scored" if open_items else "fully_scored"
                    counts[status] += 1
                    entry = dict(camp.identity(job), model_evaluated=job["row"]["model"],
                                 primary_judge=record["model"], original_judge_status=record["status"],
                                 original_checkpoint_sha256=study.file_hash(camp.record_path(job)),
                                 status=status, open_items=open_items, human_validated=False,
                                 verdict=verdict, item_provenance=provenance)
                    stream.write(json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + "\n")
                study.require(not reviews, "Review contains extra items")
            os.replace(tmp, out)
        finally:
            if tmp is not None:
                tmp.unlink(missing_ok=True)
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    merge(worker.COMBINED_OUTPUT)
