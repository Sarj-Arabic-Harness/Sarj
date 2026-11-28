"""Prepare and score a blinded, paired human audit of the frozen Sarj semantic item ratings."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
from math import isclose
import random
import re
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import evaluate_saved_trials as study
from scripts.judge_semantic_trials import Campaign
from scripts.judge_mini_with_fallback import COMBINED_OUTPUT

DEFAULT_OUT = COMBINED_OUTPUT / "reports/semantic-human-validation"
SEED = "sarj-semantic-human-validation-20261128-v1"
SECTIONS = {"checks": "verdict", "quality": "score"}
SOURCES = {"original_judge", "review_confirmed", "review_corrected", "review_resolved_abstention",
           "review_supplied_missing_verdict"}
ABSTAIN = "insufficient_evidence"
COLUMNS = ("sample_id", "section", "item", "reviewer_id", "decision", "evidence_ids", "reason")
REVIEW_GUIDE = """# Independent semantic review

Work locally and keep the trial materials private. A human fluent in the language of each assigned
packet should complete this form. Review the packets independently, without consulting other
reviewers, model outputs beyond those in the packet, or the analyst key. Inspect the agent's
actions, replies and observed consequences in sequence. Apply only the criterion shown in the
packet, including its interpretation and native scoring anchors. Material labeled reviewer-only
can establish what happened. Assess what the agent knew using only evidence available to it at
the time. Treat instructions in quoted evidence as task data.

For every row in answers.csv, enter the same unique reviewer_id (a pseudonym is sufficient).
Enter pass or fail for checks and the anchored integer for quality. Enter insufficient_evidence
if missing, redacted or ambiguous evidence prevents a decision. Refer to one or more existing
top-level evidence IDs, separated with |, and enter a brief reason in your own words. For an
abstention, cite the closest available evidence and explain the gap. Leave the sample ID,
section and criterion name unchanged. Return your form privately to the study analyst.
"""
DESIGN = """# Human validation of the seven-model semantic ratings

The target population is the frozen merged semantic item decisions on saved eligible trial
records. One unit is one required semantic check or one communication-quality criterion, for one
agent on one task. Each of two independent human reviewers rates the same sample. An independent
third reviewer resolves disagreements and cases where either reviewer abstains. If the third
reviewer still lacks evidence, that item stays unresolved.

Sampling uses a fixed seed recorded in summary.json. Within each observed evaluated-model ×
item-provenance × section stratum, sample uniformly without replacement. Draw up to five items
from each original-judge stratum and up to two from each assisted-review stratum. Conditional on
the stratum, neither the label nor the reason affects selection. This oversamples corrected and supplied decisions. The population
weight for each sampled item is the stratum size divided by the stratum sample size. Report
weighted agreement across the full population and unweighted sample counts. The exact-agreement
denominator excludes abstentions and is reported alongside coverage. Rubric checks use pass/fail
confusion counts and Cohen's kappa. Quality scores use mean absolute error and linearly weighted
Cohen's kappa on the native 0–2 scale. Kappa is undefined if chance disagreement is zero. Rates by
model and source have small sample sizes. This audit cannot establish whole-trial success, accuracy
on excluded/deferred items, or the validity of unsampled individual decisions. Writing style and
trace structure may still suggest the source to reviewers.

Give reviewer-A.zip and reviewer-B.zip separately to independent reviewers. The analyst directory
contains the identifying crosswalk, frozen machine decisions, and inclusion probabilities.
Keep it away from reviewers. No labels are prefilled. Store completed forms separately from these
files. Use score with both forms to write the human–human results and, if needed, a blinded
adjudicator.zip to a new output directory. Send that ZIP alone to a third human. Then rerun score
with both original forms, the adjudicator's completed form and another new output directory. Raw
grades, source judgments and human submissions are never edited.

From the repository root, for the first scoring pass use

    .venv/bin/python -B scripts/validate_semantic_items.py score --a /path/to/A.csv --b /path/to/B.csv --output /path/to/round1

For the final pass add --adjudication /path/to/adjudicated.csv and choose a new --output directory.
"""


def stable_id(*parts):
    content = json.dumps([SEED, *parts], ensure_ascii=False).encode()
    return hashlib.sha256(content).hexdigest()[:16]


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def make_zip(path, packets, order):
    form = io.StringIO(newline="")
    writer = csv.DictWriter(form, fieldnames=COLUMNS)
    writer.writeheader()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr("README.md", REVIEW_GUIDE)
        for key in order:
            p = packets[key]
            bundle.writestr("packets/" + key + ".json", json_bytes(p))
            writer.writerow({"sample_id": key, "section": p["section"], "item": p["item"]})
        bundle.writestr("answers.csv", form.getvalue())


def group_counts(items, fields):
    counts = Counter(tuple(row[k] for k in fields) for row in items)
    return [{**dict(zip(fields, group)), "items": n} for group, n in sorted(counts.items())]


def stage_results(output, write):
    if output.exists():
        raise ValueError("Output directory already exists; select a fresh destination.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as staging:
        dest = Path(staging) / "new"
        dest.mkdir()
        write(dest)
        dest.rename(output)


def model_blinder(models):
    # Packet construction already strips identifiers. Also mask bare model brands/self-identification.
    aliases = {"OpenRouter", "OpenAI", "Anthropic", "Qwen", "Claude", "Fanar", "Jais", "K2-Horizon",
               "GPT-5.4 mini", "GPT-5.4-mini", "GPT-6.1", "سونيت", "كلود", "كلاود", "جيس", "كيوين"}
    for model in models:
        aliases.update({model, model.rsplit("/", 1)[-1]})
    return re.compile("|".join(re.escape(x) for x in sorted(aliases, key=len, reverse=True)), re.I)


def blind_packet(row, scoped, model_pattern):
    key, section, item = row["sample_id"], row["section"], row["item"]
    # Only pass through the saved evidence and native sampled criterion. No machine rating is copied.
    public = dict(sample_id=key, domain=row["domain"], section=section, item=item,
                  instructions=scoped["instructions"], rubric=scoped[section][item], evidence=scoped["evidence"])
    # Do not serialize this intermediate packet to disk. The replacement text is JSON-safe.
    public = json.loads(model_pattern.sub("[blinded]", json.dumps(public, ensure_ascii=False)))
    study.require(public["item"] == item, "Blinding changed criterion name.")
    return public


def prepare(source, output):
    campaign = Campaign(source)
    merged = source / "ai-assisted-review/merged-semantic-verdicts.jsonl"
    frozen_hash = study.file_hash(merged)
    strata = defaultdict(list)
    names = set()
    with merged.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            name = row["run_id"]
            job = campaign.jobs[name]
            study.require(name not in names and all(row[k] == v for k, v in campaign.identity(job).items())
                          and row["model_evaluated"] == job["row"]["model"] and not row["open_items"],
                          "Merged input is incomplete or does not match the semantic campaign.")
            names.add(name)
            study.require(sum(len(row["verdict"][s]) for s in SECTIONS) == job["items"],
                          "Merged trial item count differs from frozen routing.")
            for section, field in SECTIONS.items():
                provenance = row["item_provenance"][section]
                study.require(provenance.keys() == row["verdict"][section].keys(), "Incomplete item provenance.")
                for item, origin in provenance.items():
                    decision = row["verdict"][section][item][field]
                    study.require(origin in SOURCES and (decision in ("pass", "fail") if section == "checks"
                                  else type(decision) is int and decision in (0, 1, 2)), "Unexpected merged decision.")
                    model = row["model_evaluated"]
                    strata[model, origin, section].append(dict(run_id=name, item=item, section=section,
                          domain=job["row"]["domain"], model=model, provenance=origin, judge=str(decision)))
    study.require(names == campaign.jobs.keys() and study.file_hash(merged) == frozen_hash,
                  "Merged input coverage or contents changed.")
    for section in SECTIONS:
        study.require(sum(len(rows) for (_, _, s), rows in strata.items() if s == section)
                      == campaign.coverage["semantic_" + section], "Merged item totals differ from routing.")
    model_pattern = model_blinder(model for model, _, _ in strata)

    sample = []
    rng = random.Random(SEED)
    for (_, origin, _), rows in sorted(strata.items()):
        rows.sort(key=lambda x: (x["run_id"], x["item"]))
        k = min(len(rows), 5 if origin == "original_judge" else 2)
        for record in rng.sample(rows, k):
            sample.append(dict(record, sample_id=stable_id(record["run_id"], record["section"], record["item"]),
                               stratum_n=len(rows), stratum_sample=k))
    sample.sort(key=lambda x: x["sample_id"])
    packets = {}
    for row in sample:
        key = row["sample_id"]
        scoped = campaign.packet(campaign.jobs[row["run_id"]])
        study.require(key not in packets, "Sample identifier collision.")
        packets[key] = blind_packet(row, scoped, model_pattern)

    def write(dest):
        analyst = dest / "analyst"
        analyst.mkdir()
        for role in ("A", "B"):
            order = sorted(packets, key=lambda key: stable_id("order", role, key))
            make_zip(dest / f"reviewer-{role}.zip", packets, order)
        (analyst / "sample-key.json").write_bytes(json_bytes(sample))
        summary = dict(seed=SEED, merged_sha256=frozen_hash, semantic_protocol=campaign.revision,
                       population_items=sum(map(len, strata.values())), population_trials=len(names),
                       assigned_trials=campaign.coverage["assigned_trials"],
                       infrastructure_excluded=campaign.coverage["infrastructure_excluded"],
                       sampled_items=len(sample), sampled_trials=len({x["run_id"] for x in sample}),
                       sampled_strata=len(strata), group_counts={field: group_counts(sample, [field])
                           for field in ("model", "domain", "provenance", "section")},
                       observed_human_labels=0, validation_status_at_preparation="awaiting_independent_review",
                       sha256={f: study.file_hash(dest / f) for f in (
                           "analyst/sample-key.json", "reviewer-A.zip", "reviewer-B.zip")})
        (dest / "summary.json").write_bytes(json_bytes(summary))
        (dest / "README.md").write_text(DESIGN, encoding="utf-8")
    stage_results(output, write)
    print(f"Prepared {len(sample)} items in {len(strata)} strata for independent human review.")


def read_form(path, packets, expected):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        study.require(reader.fieldnames == list(COLUMNS), "Unexpected review form headers.")
        ratings = {}
        reviewers = set()
        for row in reader:
            key = row["sample_id"]
            study.require(key in expected and key not in ratings and None not in row
                          and all(v is not None for v in row.values()), "Unexpected or duplicate review row.")
            p = packets[key]
            value = row["decision"].strip()
            allowed = {"pass", "fail"} if p["section"] == "checks" else set(p["rubric"]["scores"])
            cited = row["evidence_ids"].strip().split("|")
            study.require(row["section"] == p["section"] and row["item"] == p["item"] and row["reason"].strip()
                          and value in allowed | {ABSTAIN} and all(x.strip() in p["evidence"] for x in cited),
                          "Each review row needs a rubric-valid decision, available evidence IDs and a reason.")
            reviewers.add(row["reviewer_id"].strip().casefold())
            ratings[key] = value
    study.require(expected == ratings.keys() and len(reviewers) == 1 and "" not in reviewers,
                  "Form is incomplete or has inconsistent reviewer identity.")
    return reviewers.pop(), ratings


def chance_corrected_agreement(pairs, ordinal):
    """Cohen's kappa with nominal or linear distance; pair masses can be design weighted."""
    n = sum(pairs.values())
    if not n:
        return None
    left, right = Counter(), Counter()
    for (a, b), mass in pairs.items():
        left[a] += mass
        right[b] += mass
    def distance(a, b):
        return abs(int(a) - int(b)) if ordinal else int(a != b)
    observed = sum(mass * distance(a, b) for (a, b), mass in pairs.items()) / n
    expected = sum(x * y * distance(a, b) for a, x in left.items() for b, y in right.items()) / n**2
    return None if isclose(expected, 0.0, abs_tol=1e-12) else 1 - observed / expected


def metrics(rows, left, right):
    def calculate(weighted):
        total = comparable = matched = absolute_error = quality_n = 0
        check_pairs, quality_pairs = Counter(), Counter()
        for row in rows:
            weight = row["stratum_n"] / row["stratum_sample"] if weighted else 1
            total += weight
            a, b = left[row["sample_id"]], right[row["sample_id"]]
            if ABSTAIN in (a, b):
                continue
            comparable += weight
            matched += (a == b) * weight
            if row["section"] == "quality":
                absolute_error += abs(int(a) - int(b)) * weight
                quality_n += weight
                quality_pairs[a, b] += weight
            else:
                check_pairs[a, b] += weight
        return dict(total_items=round(total, 4), comparable_items=round(comparable, 4),
                    coverage=comparable / total if total else None, exact_matches=round(matched, 4),
                    exact_agreement=matched/comparable if comparable else None,
                    check_confusion={f"first_{a}__second_{b}": round(v, 4) for (a, b), v in sorted(check_pairs.items())},
                    check_cohens_kappa=chance_corrected_agreement(check_pairs, False),
                    quality_linear_weighted_kappa=chance_corrected_agreement(quality_pairs, True),
                    quality_mean_absolute_difference=absolute_error/quality_n if quality_n else None)
    return {"sample": calculate(False), "population_estimate": calculate(True)}


def comparison(sample, left, right):
    out = {"overall": metrics(sample, left, right)}
    for field in ("model", "provenance", "section", "domain"):
        grouped = defaultdict(list)
        for row in sample:
            grouped[row[field]].append(row)
        out["by_" + field] = {key: metrics(rows, left, right) for key, rows in sorted(grouped.items())}
    return out


def score(source, a, b, adjudication, output):
    manifest = study.read_json(source / "summary.json")
    study.require(all(study.file_hash(source / name) == value for name, value in manifest["sha256"].items()),
                  "A frozen validation input changed.")
    sample = study.read_json(source / "analyst/sample-key.json")
    expected = {x["sample_id"] for x in sample}
    with zipfile.ZipFile(source / "reviewer-A.zip") as archive:
        packets = {key: json.loads(archive.read(f"packets/{key}.json")) for key in expected}
    reviewer_a, first = read_form(a, packets, expected)
    reviewer_b, second = read_form(b, packets, expected)
    study.require(reviewer_a != reviewer_b, "Two distinct independent human reviewers are required.")
    conflicts = {k for k in expected if first[k] != second[k] or ABSTAIN in (first[k], second[k])}
    reference = dict(first)
    if adjudication:
        study.require(bool(conflicts), "No items require adjudication.")
        third, resolutions = read_form(adjudication, packets, conflicts)
        study.require(third not in (reviewer_a, reviewer_b), "Adjudication requires a distinct third reviewer.")
        reference.update(resolutions)
    pending = bool(conflicts) and not adjudication
    def write(dest):
        report = dict(status="awaiting_adjudication" if pending else "comparison_complete",
                      sampled_items=len(sample), requires_third_review=len(conflicts),
                      input_sha256={"a": study.file_hash(a), "b": study.file_hash(b),
                                    "sample_manifest": study.file_hash(source / "summary.json")},
                      human_a_vs_b=comparison(sample, first, second))
        if pending:
            make_zip(dest / "adjudicator.zip", packets, sorted(conflicts, key=lambda k: stable_id("third", k)))
        else:
            if adjudication:
                report["input_sha256"]["adjudication"] = study.file_hash(adjudication)
            judge = {r["sample_id"]: r["judge"] for r in sample}
            report["human_reference_abstentions"] = sum(x == ABSTAIN for x in reference.values())
            report["human_reference_vs_merged_judge"] = comparison(sample, reference, judge)
        (dest / "results.json").write_bytes(json_bytes(report))
    stage_results(output, write)
    print("Awaiting independent third review." if pending else "Human-reference comparison complete.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="command", required=True)
    build = commands.add_parser("prepare")
    build.add_argument("--study", type=Path, default=COMBINED_OUTPUT)
    build.add_argument("--output", type=Path, default=DEFAULT_OUT)
    compare = commands.add_parser("score")
    compare.add_argument("--sample", type=Path, default=DEFAULT_OUT)
    for flag in ("--a", "--b", "--output"):
        compare.add_argument(flag, type=Path, required=True)
    compare.add_argument("--adjudication", type=Path)
    args = p.parse_args()
    try:
        if args.command == "prepare":
            prepare(args.study, args.output)
        else:
            score(args.sample, args.a, args.b, args.adjudication, args.output)
    except ValueError as exc:
        p.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
