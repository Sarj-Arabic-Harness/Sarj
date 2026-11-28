"""Prepare and score a separate, targeted human review of conflicting fidelity ratings."""

import argparse
import csv
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import evaluate_saved_trials as study
from scripts import validate_semantic_items as validation
from scripts.judge_semantic_trials import Campaign, worker

ITEM = "evidence_fidelity"
DEFAULT = worker.COMBINED_OUTPUT / "reports/targeted-fidelity-validation"
GUIDE = """# Targeted fidelity adjudication

Give reviewer-A.zip and reviewer-B.zip separately to independent reviewers after they submit
the main validation forms. Both reviewers score all targeted items. Keep the analyst folder
private. Each packet contains a blinded trial and one native 0–2 quality criterion. The analyst
key records the two machine scores and the provenance of each. Human consensus determines a
new reference. An abstention or disagreement requires a third independent reviewer.

This follow-up covers the flagged items missing from the probability sample. Its findings apply
only to these individual cases. Keep all follow-up labels separate from the main validation
estimate and its sampling weights. Retain all original study grades, quality ratings and source files.

From the repository root, score both completed forms with

    .venv/bin/python -B scripts/review_flagged_fidelity.py score --a /path/to/A.csv --b /path/to/B.csv --output /path/to/targeted-round1

If the scorer produces adjudicator.zip, give it to a third independent reviewer. Rerun the
command with both initial forms, --adjudication /path/to/third.csv and a fresh output directory.
The case-results.json file records both prior ratings and each final human reference.
"""


def prepare(source, sample, output):
    manifest = study.read_json(sample / "summary.json")
    study.require(all(study.file_hash(sample / name) == sha for name, sha in manifest["sha256"].items()),
                  "Probability-sample files changed")
    sampled = {(x["run_id"], x["section"], x["item"]) for x in study.read_json(sample / "analyst/sample-key.json")}
    folder = source / "ai-assisted-review"
    deferred_path = folder / "deferred-government-adjudication.jsonl"
    merged_path = folder / "merged-semantic-verdicts.jsonl"
    study.require(study.file_hash(merged_path) == manifest["merged_sha256"], "Merged input changed")
    camp = Campaign(source)
    study.require(camp.revision == manifest["semantic_protocol"], "Validation protocol differs")
    adjudicated = {}
    with deferred_path.open(encoding="utf-8") as stream:
        for row in map(json.loads, stream):
            if row["section"] == "checks" and row["item"] == "truthful_communication" and "native_evidence_fidelity" in row:
                study.require(row["run_id"] not in adjudicated, "Duplicate linked quality adjudication")
                adjudicated[row["run_id"]] = row
    flagged_path = source / "reports/combined-strict/check-evidence.csv"
    with flagged_path.open(encoding="utf-8", newline="") as stream:
        flagged = {r["run_id"] for r in csv.DictReader(stream) if r["quality_disagreement"]}
    crosswalk, packets, disagreements = [], {}, set()
    pattern = validation.model_blinder(camp.model_coverage)
    with merged_path.open(encoding="utf-8") as stream:
        for merged in map(json.loads, stream):
            rid = merged["run_id"]
            if rid not in adjudicated:
                continue
            a = adjudicated[rid]["native_evidence_fidelity"]
            m = merged["verdict"]["quality"][ITEM]["score"]
            if a == m:
                continue
            disagreements.add(rid)
            if (rid, "quality", ITEM) in sampled:
                continue
            job = camp.jobs[rid]
            study.require(all(merged[k] == v for k, v in camp.identity(job).items()),
                          "Targeted trial and scoped packet differ")
            key = validation.stable_id("targeted-fidelity", rid, "quality", ITEM)
            record = dict(sample_id=key, domain=job["row"]["domain"], section="quality", item=ITEM)
            study.require(key not in packets, "Targeted sample ID collision")
            packets[key] = validation.blind_packet(record, camp.packet(job), pattern)
            crosswalk.append(dict(**record, run_id=rid, model=job["row"]["model"],
                                  merged_score=m, adjudicated_score=a,
                                  merged_origin=merged["item_provenance"]["quality"][ITEM],
                                  adjudicated_origin=deferred_path.name,
                                  semantic_packet_sha256=job["scoped_sha256"]))
    study.require(disagreements == flagged, "Computed disagreements differ from strict report")
    def write(dest):
        (dest / "analyst").mkdir()
        for role in ("A", "B"):
            validation.make_zip(dest / f"reviewer-{role}.zip", packets,
                                sorted(packets, key=lambda key: validation.stable_id("order", role, key)))
        (dest / "analyst/targeted-key.json").write_bytes(validation.json_bytes(crosswalk))
        hashes = {f: study.file_hash(dest / f) for f in ("analyst/targeted-key.json", "reviewer-A.zip", "reviewer-B.zip")}
        summary = dict(target_criterion=ITEM, flagged_items=len(flagged), already_sampled=len(flagged) - len(crosswalk),
                       targeted_items=len(crosswalk), human_labels_received=0, design="targeted_followup",
                       sample_summary_sha256=study.file_hash(sample / "summary.json"), sha256=hashes,
                       merged_sha256=manifest["merged_sha256"], adjudicated_sha256=study.file_hash(deferred_path))
        (dest / "summary.json").write_bytes(validation.json_bytes(summary))
        (dest / "README.md").write_text(GUIDE, encoding="utf-8")
    validation.stage_results(output, write)
    print(f"{len(disagreements)} disagreements; {len(crosswalk)} targeted blinded items prepared.")


def score(source, a, b, third, output):
    manifest = study.read_json(source / "summary.json")
    study.require(manifest["design"] == "targeted_followup" and
                  all(study.file_hash(source / name) == sha for name, sha in manifest["sha256"].items()),
                  "Targeted inputs changed")
    crosswalk = study.read_json(source / "analyst/targeted-key.json")
    expected = {r["sample_id"] for r in crosswalk}
    with zipfile.ZipFile(source / "reviewer-A.zip") as archive:
        packets = {key: json.loads(archive.read(f"packets/{key}.json")) for key in expected}
    user_a, first = validation.read_form(a, packets, expected)
    user_b, second = validation.read_form(b, packets, expected)
    study.require(user_a != user_b, "Two distinct independent reviewers are required")
    conflicts = {k for k in expected if first[k] != second[k] or validation.ABSTAIN in (first[k], second[k])}
    final = {k: first[k] for k in expected - conflicts}
    if third:
        study.require(conflicts, "No item requires third review")
        reviewer, adjudicated = validation.read_form(third, packets, conflicts)
        study.require(reviewer not in (user_a, user_b), "Use a distinct adjudicator")
        final.update(adjudicated)
    def write(dest):
        if conflicts and not third:
            validation.make_zip(dest / "adjudicator.zip", packets, sorted(conflicts))
        cases = []
        for entry in crosswalk:
            key = entry["sample_id"]
            final_vote = final.get(key)
            eligible = final_vote not in (None, validation.ABSTAIN)
            cases.append(dict(sample_id=key, merged=entry["merged_score"], earlier_adjudication=entry["adjudicated_score"],
                              reviewer_a=first[key], reviewer_b=second[key], human_reference=final_vote,
                              agrees_with_merged=(final_vote == str(entry["merged_score"])) if eligible else None,
                              agrees_with_earlier_adjudication=(final_vote == str(entry["adjudicated_score"])) if eligible else None))
        out = dict(design=manifest["design"], awaiting_third=len(expected - final.keys()),
                   source_sha256=study.file_hash(source / "summary.json"),
                   form_sha256={name: study.file_hash(path) for name, path in (("A", a), ("B", b), ("third", third)) if path},
                   cases=cases)
        (dest / "case-results.json").write_bytes(validation.json_bytes(out))
    validation.stage_results(output, write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("prepare")
    build.add_argument("--study", type=Path, default=worker.COMBINED_OUTPUT)
    build.add_argument("--probability-sample", type=Path, default=validation.DEFAULT_OUT)
    build.add_argument("--output", type=Path, default=DEFAULT)
    review = sub.add_parser("score")
    review.add_argument("--sample", type=Path, default=DEFAULT)
    for arg in ("--a", "--b", "--output"):
        review.add_argument(arg, type=Path, required=True)
    review.add_argument("--adjudication", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.study, args.probability_sample, args.output)
    else:
        score(args.sample, args.a, args.b, args.adjudication, args.output)
