"""Compare final SARJ decisions with the original blinded, all-trial validation sample."""

import hashlib
import json
from collections import Counter
from pathlib import Path

from evaluation import offline_audit_sampling, offline_validation
from evaluation.offline_audit_reporting import _csv, audit_strict_vote
from evaluation.offline_reporting import QUALITY


def write_validation(study_dir, output_dir, rows, verdicts):
    """Export machine decisions and measure agreement only where human votes exist."""
    study = json.loads((Path(study_dir) / "study.json").read_text())
    design = study["human_validation"]
    source = Path(design["source_study"])
    output = Path(output_dir) / "validation"
    output.mkdir(parents=True, exist_ok=True)
    cohort = [r for r in rows if r["cohort"] == design["cohort"]]
    held = {r["run_id"]: r for r in cohort if r["split"] == "validation"}
    pilot = [r for r in cohort if r["split"] == "pilot"]
    if len(held) != design["validation_trials"] or len(pilot) != design["pilot_trials"]:
        raise ValueError("Validation or development-pilot size differs from study design")
    if {r["task_id"] for r in pilot} & {r["task_id"] for r in held.values()}:
        raise ValueError("A development-pilot task appears in the validation sample")

    binary_sample = source / "validation-sample.csv"
    quality_sample = source / "validation-quality-sample.csv"
    binary = offline_validation._read_rows(binary_sample, offline_audit_sampling.MANIFEST)
    quality = offline_validation._read_rows(quality_sample, offline_validation.QUALITY_MANIFEST_FIELDS)
    required_keys = {(run, key) for run, row in held.items()
                     for key in [offline_validation.STRICT, *row["audit_checks"]]}
    required_quality = {(run, key) for run, row in held.items() if row["quality_applicable"] for key in QUALITY}
    if {(r["sample_id"], r["check_id"]) for r in binary} != required_keys:
        raise ValueError("Held-out categorical manifest does not match the required study checks")
    if {(r["sample_id"], r["criterion_id"]) for r in quality} != required_quality:
        raise ValueError("Held-out quality manifest does not match applicable native criteria")
    strata = Counter((r["model"], r["domain"], r["outcome"]) for r in cohort)
    for entry in [*binary, *quality]:
        row = held[entry["sample_id"]]
        if (entry["model"], entry["domain"]) != (row["model"], row["domain"]):
            raise ValueError("Validation manifest model/domain differs from the selected trial")
        if "original_outcome" in entry and (entry["original_outcome"] != row["outcome"] or
                int(entry["population_n"]) != strata[row["model"], row["domain"], row["outcome"]]):
            raise ValueError("Validation manifest outcome stratum differs from the original cohort")

    binary_answers = []
    for entry in binary:
        run, check = entry["sample_id"], entry["check_id"]
        if check == offline_validation.STRICT:
            value = audit_strict_vote(verdicts[run])
        else:
            value = verdicts[run]["checks"][check]["verdict"]
            if value == "insufficient_evidence":
                value = "abstain"
        binary_answers.append(dict(sample_id=run, check_id=check, verdict=value))
    quality_answers = []
    for entry in quality:
        run, criterion = entry["sample_id"], entry["criterion_id"]
        score = verdicts[run]["quality"][criterion]["score"]
        quality_answers.append(dict(sample_id=run, criterion_id=criterion, score="abstain" if score is None else score))
    binary_predictions = output / "judge-validation.csv"
    quality_predictions = output / "judge-quality-validation.csv"
    _csv(binary_predictions, ["sample_id", "check_id", "verdict"], binary_answers)
    _csv(quality_predictions, ["sample_id", "criterion_id", "score"], quality_answers)
    human_a, human_b = [source / f"validation-human-{role}.csv" for role in ("a", "b")]
    quality_a, quality_b = [source / f"validation-quality-human-{role}.csv" for role in ("a", "b")]
    binary_report = offline_audit_sampling.audit_validation_report(
        binary_sample, binary_predictions, human_a, human_b)
    quality_report = offline_validation.quality_validation_report(
        quality_sample, quality_a, quality_b, judge=quality_predictions)
    binary_categories = [binary_report["strict_trials"], *binary_report["by_check_sample"].values()]
    quality_categories = list(quality_report["by_criterion"].values())
    submitted = {}
    for role in ("human_a", "human_b"):
        submitted[role] = {
            "binary": sum(r["sample_rows"] - r[role]["missing"] for r in binary_categories),
            "quality": sum(r["n_expected"] - r[role]["n_missing"] for r in quality_categories),
        }
    comparable = sum(r["reference_vs_judge"]["n_comparable"] for r in binary_categories + quality_categories)
    forms_complete = all(s["binary"] == len(binary) and s["quality"] == len(quality) for s in submitted.values())
    status = ("complete_forms" if forms_complete else "partial_forms") if any(
        count for sub in submitted.values() for count in sub.values()) else "awaiting_independent_human_reviews"
    summary = dict(
        status=status, cohort=design["cohort"], source_study=str(source), population_trials=len(cohort),
        models=sorted({r["model"] for r in held.values()}), heldout_trials=len(held), pilot_trials=len(pilot),
        original_outcomes=dict(Counter(r["outcome"] for r in held.values())),
        binary_rows=len(binary), quality_trials=quality_report["n_eligible_validation_trials"],
        quality_rows=len(quality), human_submissions=submitted, comparable_items=comparable,
        strict_comparisons=binary_report["strict_trials"]["reference_vs_judge"]["n_comparable"],
    )
    inputs = (binary_sample, quality_sample, human_a, human_b, quality_a, quality_b)
    report = dict(
        summary=summary,
        comparison_target="Final benchmark decisions from deterministic rules, the semantic judge and "
                          "supplemental review. The held-out sample covers only its original three models.",
        input_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
        categorical=binary_report, quality=quality_report,
    )
    (output / "validation-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return summary
