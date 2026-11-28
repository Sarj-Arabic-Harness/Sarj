"""Blinded human validation for an independent judge of all selected Sarj trials.

Keep the sample manifest with the analyst. Give each reviewer their own blank
forms and the matching blinded packets. Whole-cohort estimates weight each
held-out trial by N/n in its model, domain and original outcome stratum.
"""
import argparse
import json
import math
from collections import Counter, defaultdict
from itertools import islice
from pathlib import Path

from evaluation import offline_validation as validation


COMPLETION = "__normal_completion__"
STRATUM = ("model", "domain", "original_outcome")
MANIFEST = (*validation.MANIFEST_FIELDS, "original_outcome")


def _interleave(groups, seed, purpose, excluded_tasks=None):
    order = sorted(groups, key=lambda key: validation._order(seed, purpose + "-stratum", repr(key)))
    queues = {
        key: iter(sorted(group, key=lambda row: validation._order(seed, purpose, row["run_id"])))
        for key, group in groups.items()
    }
    while order:
        remaining = []
        for key in order:
            row = next(queues[key], None)
            while row is not None and excluded_tasks is not None and row["task_id"] in excluded_tasks:
                row = next(queues[key], None)
            if row is not None:
                if excluded_tasks is not None:
                    excluded_tasks.add(row["task_id"])
                yield row
                remaining.append(key)
        order = remaining


def prepare_audit_review(rows, output, seed=validation.DEFAULT_SEED):
    """Reserve up to eight validation trials per model/domain and 35 pilot trials."""
    rows = list(rows)
    labels = {row["run_id"]: "main" for row in rows}
    if len(labels) != len(rows) or "" in labels:
        raise ValueError("selected run IDs must be unique and nonempty")
    if len({(row["model"], row["task_id"]) for row in rows}) != len(rows):
        raise ValueError("a selected model/task trial appears twice")

    strata = defaultdict(list)
    cells = defaultdict(dict)
    for row in rows:
        cell = row["model"], row["domain"]
        grade = row["outcome"]
        strata[(*cell, grade)].append(row)
        cells[cell][grade] = strata[(*cell, grade)]

    held_tasks = set()
    selected = []
    for cell, by_grade in cells.items():
        if len(by_grade) > 8:
            raise ValueError("more native outcome strata than validation slots in one model/domain")
        for row in islice(_interleave(by_grade, seed, "audit-validation"), 8):
            labels[row["run_id"]] = "validation"
            held_tasks.add(row["task_id"])
            selected.append(row)

    for row in islice(_interleave(strata, seed, "audit-pilot", excluded_tasks=held_tasks.copy()), 35):
        labels[row["run_id"]] = "pilot"

    sample_sizes = Counter((r["model"], r["domain"], r["outcome"]) for r in selected)
    manifest = []
    for row in sorted(selected, key=lambda r: r["run_id"]):
        cell = row["model"], row["domain"], row["outcome"]
        n, size = sample_sizes[cell], len(strata[cell])
        if "audit_checks" in row:
            checks = set(row["audit_checks"])
        else:
            checks = {k for k, v in row["checks"].items()
                      if (v["status"] if isinstance(v, dict) else v) in {"pass", "fail", "pending_review"}}
        if validation.STRICT in checks:
            raise ValueError("strict_success is reserved for the overall trial outcome")
        checks.add(COMPLETION)
        for check in [validation.STRICT, *sorted(checks)]:
            manifest.append(dict(sample_id=row["run_id"], check_id=check, model=cell[0], domain=cell[1],
                                 original_outcome=cell[2], split="validation", population_n=size,
                                 sample_n=n, weight=size / n))

    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    validation._write_once(output / "validation-sample.csv", MANIFEST, manifest)
    blank = [dict(sample_id=r["sample_id"], check_id=r["check_id"], reviewer_id="", verdict="", notes="")
             for r in manifest]
    for role in ("a", "b"):
        validation._write_once(output / f"validation-human-{role}.csv", validation.ANSWER_FIELDS, blank, answer=True)
    validation.write_quality_review_files(rows, labels, output)
    return labels


def audit_validation_report(sample, judge, human_a, human_b, adjudication=None):
    """Compare the independent judge with human consensus, including abstentions."""
    manifest = validation._read_rows(sample, MANIFEST)
    keys = {validation._key(r) for r in manifest}
    if not keys or len(keys) != len(manifest):
        raise ValueError("empty or duplicate sample manifest")
    trials = {r["sample_id"]: r for r in manifest if r["check_id"] == validation.STRICT}
    strata = Counter(tuple(r[k] for k in STRATUM) for r in trials.values())
    sizes = {}
    weights = {}
    for row in manifest:
        run, check = validation._key(row)
        if not run or not check or run not in trials or row["split"] != "validation":
            raise ValueError("invalid held-out sample")
        if any(row[k] != trials[run][k] for k in MANIFEST if k != "check_id") or (run, COMPLETION) not in keys:
            raise ValueError("inconsistent trial metadata or missing completion check")
        stratum = tuple(row[k] for k in STRATUM)
        n, size = int(row["sample_n"]), int(row["population_n"])
        if n != strata[stratum] or not (0 < n <= size) or sizes.setdefault(stratum, size) != size:
            raise ValueError("inconsistent model/domain/original-outcome stratum size")
        if not math.isclose(float(row["weight"]), size / n):
            raise ValueError("invalid trial weight")
        weights[(run, check)] = size / n

    predicted, _ = validation._read_votes(judge, keys, human=False)
    a, b, reference, _ = validation._human_reference(keys, human_a, human_b, adjudication)

    def summarize(subset):
        subset = sorted(subset)
        return {
            "sample_rows": len(subset),
            "human_a": validation._coverage(subset, a), "human_b": validation._coverage(subset, b),
            "reference": validation._coverage(subset, reference), "judge": validation._coverage(subset, predicted),
            "human_agreement": validation._agreement((a.get(k), b.get(k)) for k in subset),
            "reference_vs_judge": validation._agreement((reference.get(k), predicted.get(k)) for k in subset),
        }

    def weighted_summary(subset):
        population = math.fsum(weights[key] for key in subset)
        table = {r: {p: 0.0 for p in ("pass", "fail")} for r in ("pass", "fail")}
        for key in sorted(subset):
            ref, pred = reference.get(key), predicted.get(key)
            if ref in validation.DECISIVE and pred in validation.DECISIVE:
                table[ref][pred] += weights[key]
        comparable = math.fsum(value for row in table.values() for value in row.values())
        agree = table["pass"]["pass"] + table["fail"]["fail"]
        return {"estimated_trial_population": round(population), "paired_coverage": comparable / population,
                "agreement_among_comparable": validation._ratio(agree, comparable),
                "agreement_bounds_for_missing_or_abstained": [agree / population,
                                                              (agree + population - comparable) / population],
                "confusion_row_reference_column_prediction": table}

    strict = {(run, validation.STRICT) for run in trials}
    by_grade = defaultdict(set)
    by_check = defaultdict(set)
    for key in strict:
        by_grade[trials[key[0]]["original_outcome"]].add(key)
    for key in keys - strict:
        by_check[key[1]].add(key)
    return {
        "strict_trials": summarize(strict),
        "by_check_sample": {k: summarize(v) for k, v in sorted(by_check.items())},
        "weighted_trial_estimates": weighted_summary(strict),
        "weighted_trial_estimates_by_original_outcome": {k: weighted_summary(v) for k, v in sorted(by_grade.items())},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", required=True)
    parser.add_argument("--judge", required=True)
    parser.add_argument("--human-a", required=True)
    parser.add_argument("--human-b", required=True)
    parser.add_argument("--adjudication")
    args = parser.parse_args()
    print(json.dumps(audit_validation_report(args.sample, args.judge, args.human_a, args.human_b,
                                            args.adjudication), indent=2))


if __name__ == "__main__":
    main()
