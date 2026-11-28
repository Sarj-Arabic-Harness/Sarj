"""Stratified sampling and independent human comparison for offline Sarj judgments.

The sample manifest stays with the analyst. Reviewers receive a blank answer
form and the separately prepared evidence packets. Files here are sidecars:
none of these functions submit a review to a Sarj trial.
"""

import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.offline_reporting import QUALITY


DEFAULT_SEED = 20261126
STRICT = "strict_success"
CHOICES = {"pass", "fail", "abstain"}
DECISIVE = {"pass", "fail"}
MANIFEST_FIELDS = ("sample_id", "check_id", "model", "domain", "split", "population_n", "sample_n", "weight")
ANSWER_FIELDS = ("sample_id", "check_id", "reviewer_id", "verdict", "notes")
QUALITY_MANIFEST_FIELDS = ("sample_id", "criterion_id", "model", "domain")
QUALITY_ANSWER_FIELDS = ("sample_id", "criterion_id", "reviewer_id", "score", "notes")
RATINGS = {"0", "1", "2"}


def _grade(row):
    return row["grade"] if "grade" in row else row["outcome"]


def _order(seed, purpose, identity):
    return hashlib.sha256(f"{seed}\0{purpose}\0{identity}".encode()).digest()


def split_trials(rows, seed=DEFAULT_SEED):
    """Return disjoint run-level labels, invariant to row order.

    Draw at most eight pending trials per model/domain before allocating any
    pilot trials. Pilot and failure-audit allocations rotate through the cells
    and prefer a different task for each slot. Never expose a validation task
    to pilot tuning through a second model's trial.
    """
    rows = list(rows)
    labels = {r["run_id"]: "main" for r in rows}
    if len(labels) != len(rows) or not all(labels):
        raise ValueError("run_id must be nonempty and unique")
    model_tasks = {(r["model"], r["task_id"]) for r in rows}
    if len(model_tasks) != len(rows):
        raise ValueError("duplicate model/task trial")
    pending = defaultdict(list)
    failed = defaultdict(list)
    for r in rows:
        cell = r["model"], r["domain"]
        if _grade(r) == "pending_review":
            pending[cell].append(r)
        elif _grade(r) == "failed":
            failed[cell].append(r)
    validation_tasks = set()
    for cell_rows in pending.values():
        chosen = sorted(cell_rows, key=lambda r: _order(seed, "validation", r["run_id"]))[:8]
        for r in chosen:
            labels[r["run_id"]] = "validation"
            validation_tasks.add(r["task_id"])

    def draw_balanced(cells, label, excluded_tasks):
        used_tasks = set(excluded_tasks)
        queues = {cell: sorted(values, key=lambda r: _order(seed, label, r["run_id"]), reverse=True)
                  for cell, values in cells.items()}
        order = sorted(queues, key=lambda c: _order(seed, label + "_cell", repr(c)))
        count = 0
        while count < 35:
            start = count
            for cell in order:
                while queues[cell]:
                    r = queues[cell].pop()
                    if r["task_id"] in used_tasks or labels[r["run_id"]] != "main":
                        continue
                    labels[r["run_id"]] = label
                    used_tasks.add(r["task_id"])
                    count += 1
                    break
                if count == 35:
                    break
            if start == count:
                break

    draw_balanced(pending, "pilot", validation_tasks)
    draw_balanced(failed, "failure_audit", set())
    return labels


def validation_weights(rows, splits):
    """Population N / sample n within each pending-trial model/domain cell."""
    rows = list(rows)
    population = Counter((r["model"], r["domain"]) for r in rows if _grade(r) == "pending_review")
    selected = [r for r in rows if splits[r["run_id"]] == "validation"]
    sizes = Counter((r["model"], r["domain"]) for r in selected)
    return {r["run_id"]: population[r["model"], r["domain"]] / sizes[r["model"], r["domain"]]
            for r in selected}


def _read_rows(path, required):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not set(required).issubset(reader.fieldnames):
            raise ValueError(f"{path}: missing required CSV columns {required}")
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"{path}: duplicate CSV header")
        rows = list(reader)
    if any(None in r or any(r[k] is None for k in required) for r in rows):
        raise ValueError(f"{path}: malformed CSV row")
    return rows


def _key(r, item_field="check_id"):
    return r["sample_id"], r[item_field]


def _write_once(path, fields, data, answer=False, item_field="check_id"):
    if path.exists():
        existing = _read_rows(path, fields)
        if answer:
            agrees = Counter(_key(r, item_field) for r in existing) == Counter(_key(r, item_field) for r in data)
        else:
            agrees = existing == [{k: str(r[k]) for k in fields} for r in data]
        if not agrees:
            raise ValueError(f"{path}: existing file belongs to a different sample; use a separate directory")
        return
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(data)


def write_review_files(rows, splits, output_dir):
    """Write the two blind validation forms, analyst manifest, and independent failure audit files.

    Existing completed forms are preserved. Weights apply to validation trials
    only. The balanced, task-distinct failure audit is diagnostic.
    """
    rows = list(rows)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    weights = validation_weights(rows, splits)
    for label, prefix, review_forms, statuses in (
        ("validation", "validation", ("human-a", "human-b"), {"pending_review"}),
        ("failure_audit", "failure-audit", ("human",), {"pass", "fail", "pending_review"}),
    ):
        grade = "pending_review" if label == "validation" else "failed"
        population = Counter((r["model"], r["domain"]) for r in rows if _grade(r) == grade)
        selected = sorted((r for r in rows if splits[r["run_id"]] == label), key=lambda r: r["run_id"])
        counts = Counter((r["model"], r["domain"]) for r in selected)
        manifest = []
        for r in selected:
            checks = [k for k, v in r["checks"].items()
                      if (v["status"] if isinstance(v, dict) else v) in statuses]
            if STRICT in r["checks"]:
                raise ValueError(f"reserved check ID {STRICT}")
            cell = r["model"], r["domain"]
            n, size = counts[cell], population[cell]
            for check in [STRICT, *sorted(checks)]:
                manifest.append(dict(sample_id=r["run_id"], check_id=check, model=cell[0], domain=cell[1],
                                     split=label, population_n=size, sample_n=n,
                                     weight=weights.get(r["run_id"], "")))
        _write_once(output_dir / f"{prefix}-sample.csv", MANIFEST_FIELDS, manifest)
        blank = [dict(sample_id=r["sample_id"], check_id=r["check_id"], reviewer_id="", verdict="", notes="")
                 for r in manifest]
        for form in review_forms:
            _write_once(output_dir / f"{prefix}-{form}.csv", ANSWER_FIELDS, blank, answer=True)


    write_quality_review_files(rows, splits, output_dir)


def write_quality_review_files(rows, splits, output_dir):
    """Export independent 0–2 forms only for held-out trials with a native quality rubric."""
    eligible = sorted((r for r in rows if splits[r["run_id"]] == "validation" and r.get("quality_applicable")),
                      key=lambda r: r["run_id"])
    manifest = [
        dict(sample_id=r["run_id"], criterion_id=criterion, model=r["model"], domain=r["domain"])
        for r in eligible for criterion in QUALITY
    ]
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    _write_once(output_dir / "validation-quality-sample.csv", QUALITY_MANIFEST_FIELDS, manifest)
    blank = [dict(sample_id=r["sample_id"], criterion_id=r["criterion_id"], reviewer_id="", score="", notes="")
             for r in manifest]
    for name in ("human-a", "human-b"):
        _write_once(output_dir / f"validation-quality-{name}.csv", QUALITY_ANSWER_FIELDS, blank,
                    answer=True, item_field="criterion_id")


def _read_votes(path, expected, *, human, quality=False):
    item_field, value_field = ("criterion_id", "score") if quality else ("check_id", "verdict")
    choices = (RATINGS | {"abstain"}) if quality else CHOICES
    required = ("sample_id", item_field, value_field) + (("reviewer_id",) if human else ())
    votes, identities = {}, set()
    for r in _read_rows(path, required):
        key, verdict = _key(r, item_field), r[value_field].strip().lower()
        if key in votes or key not in expected:
            raise ValueError(f"{path}: duplicate or out-of-sample row {key}")
        if verdict and verdict not in choices:
            raise ValueError(f"{path}: invalid {value_field} {verdict!r}")
        if human and verdict:
            reviewer = r["reviewer_id"].strip().casefold()
            if not reviewer:
                raise ValueError(f"{path}: reviewer ID must accompany each verdict")
            identities.add(reviewer)
        votes[key] = verdict or None
    if human and len(identities) > 1:
        raise ValueError(f"{path}: use one independent reviewer ID per file")
    return votes, identities


def _ratio(a, b):
    return a / b if b else None


def _agreement(pairs):
    """Comparable pass/fail pairs only; never count abstentions as agreement."""
    table = {a: {b: 0 for b in ("pass", "fail")} for a in ("pass", "fail")}
    for a, b in pairs:
        if a in DECISIVE and b in DECISIVE:
            table[a][b] += 1
    tp, fn = table["pass"]["pass"], table["pass"]["fail"]
    fp, tn = table["fail"]["pass"], table["fail"]["fail"]
    n = tp + fn + fp + tn
    observed = _ratio(tp + tn, n)
    expected = _ratio((tp + fn) * (tp + fp) + (tn + fp) * (tn + fn), n * n)
    kappa = _ratio(observed - expected, 1 - expected) if n else None
    return {"n_comparable": n, "agreement": observed, "cohens_kappa": kappa,
            "confusion_row_reference_column_prediction": table,
            "pass_precision": _ratio(tp, tp + fp), "pass_recall": _ratio(tp, tp + fn),
            "fail_recall": _ratio(tn, tn + fp)}


def _coverage(keys, votes):
    c = Counter(votes.get(k) or "missing" for k in keys)
    return {**{v: c[v] for v in ("pass", "fail", "abstain", "missing")},
            "decisive_fraction": _ratio(c["pass"] + c["fail"], len(keys))}


def _verify_sample(sample):
    if not sample or len({_key(r) for r in sample}) != len(sample):
        raise ValueError("empty sample or duplicate manifest keys")
    strict = {r["sample_id"]: r for r in sample if r["check_id"] == STRICT}
    counts = Counter((r["model"], r["domain"]) for r in strict.values())
    sizes = {}
    for r in sample:
        identity, check = _key(r)
        if not identity or not check or identity not in strict or r["split"] != "validation":
            raise ValueError("expected a validation manifest with strict_success for every sample ID")
        if any(r[k] != strict[identity][k] for k in MANIFEST_FIELDS if k != "check_id"):
            raise ValueError("inconsistent stratum for a sample ID")
        cell = r["model"], r["domain"]
        size, n = int(r["population_n"]), int(r["sample_n"])
        if size != sizes.setdefault(cell, size) or n != counts[cell] or not (0 < n <= size):
            raise ValueError("invalid stratum counts")
        if not math.isclose(float(r["weight"]), size / n, rel_tol=1e-9):
            raise ValueError("invalid stratum weight")
    return {_key(r): int(r["population_n"]) / int(r["sample_n"]) for r in sample}


def _human_reference(keys, human_a, human_b, adjudication, quality=False):
    first_votes, first_ids = _read_votes(human_a, keys, human=True, quality=quality)
    second_votes, second_ids = _read_votes(human_b, keys, human=True, quality=quality)
    if Path(human_a).resolve() == Path(human_b).resolve() or first_ids & second_ids:
        raise ValueError("validation requires two different reviewers and submissions")
    adjudicated, third_ids = _read_votes(adjudication, keys, human=True, quality=quality) if adjudication else ({}, set())
    if third_ids & (first_ids | second_ids):
        raise ValueError("adjudication requires an independent third reviewer")

    decisive = RATINGS if quality else DECISIVE
    consensus = {}
    for key in keys:
        first, second = first_votes.get(key), second_votes.get(key)
        final = adjudicated.get(key)
        if first in decisive and first == second:
            if final:
                raise ValueError("adjudication supplied for a human consensus")
            consensus[key] = first
        elif first is not None and second is not None:
            consensus[key] = final or "abstain"
        elif final:
            raise ValueError("both reviewers must submit before adjudication")

    return first_votes, second_votes, consensus, adjudicated


def validation_report(sample, judge, human_a, human_b, adjudication=None):
    """Compare independent human reviews with the judge; return JSON-compatible counts."""
    manifest = _read_rows(sample, MANIFEST_FIELDS)
    weights = _verify_sample(manifest)
    keys = set(weights)
    predicted, _ = _read_votes(judge, keys, human=False)
    first_votes, second_votes, consensus, adjudicated = _human_reference(keys, human_a, human_b, adjudication)

    def summarize(subset):
        comparison = _agreement((consensus.get(k), predicted.get(k)) for k in subset)
        disagreements = sum(
            first_votes.get(k) in DECISIVE and second_votes.get(k) in DECISIVE and first_votes[k] != second_votes[k]
            for k in subset
        )
        return {
            "n_expected": len(subset),
            "human_a": _coverage(subset, first_votes),
            "human_b": _coverage(subset, second_votes),
            "human_agreement": _agreement((first_votes.get(k), second_votes.get(k)) for k in subset),
            "n_human_disagreements": disagreements,
            "n_adjudicated": sum(adjudicated.get(k) in DECISIVE for k in subset),
            "reference": _coverage(subset, consensus),
            "judge": _coverage(subset, predicted),
            "reference_vs_judge": comparison,
            "paired_coverage": _ratio(comparison["n_comparable"], len(subset)),
        }

    strict = sorted(k for k in keys if k[1] == STRICT)
    checks = sorted(keys - set(strict))
    by_check = defaultdict(list)
    for key in checks:
        by_check[key[1]].append(key)
    report = {
        "trials": summarize(strict),
        "checks": summarize(checks),
        "by_check": {check: summarize(subset) for check, subset in sorted(by_check.items())},
    }
    population = math.fsum(weights[k] for k in strict)
    weighted = {"pending_population": round(population)}
    for name, labels in (("human_reference", consensus), ("judge", predicted)):
        passed = math.fsum(weights[k] for k in strict if labels.get(k) == "pass")
        covered = math.fsum(weights[k] for k in strict if labels.get(k) in DECISIVE)
        weighted[name] = {
            "decisive_fraction": covered / population,
            "pass_fraction_among_decisive": _ratio(passed, covered),
            "pass_fraction_bounds_for_missing_or_abstained":
                [passed / population, (passed + population - covered) / population],
        }
    paired = [k for k in strict if consensus.get(k) in DECISIVE and predicted.get(k) in DECISIVE]
    table = {ref: {pred: math.fsum(weights[k] for k in paired if consensus[k] == ref and predicted[k] == pred)
                   for pred in ("pass", "fail")} for ref in ("pass", "fail")}
    correct = table["pass"]["pass"] + table["fail"]["fail"]
    comparable = math.fsum(weights[k] for k in paired)
    weighted["reference_vs_judge"] = {
        "paired_coverage": comparable / population,
        "agreement_among_comparable": _ratio(correct, comparable),
        "confusion_row_reference_column_prediction": table,
        "agreement_bounds_for_missing_or_abstained":
            [correct / population, (correct + population - comparable) / population],
    }
    report["weighted_pending_trial_estimates"] = weighted
    return report


def quality_validation_report(sample, human_a, human_b, judge=None, adjudication=None):
    """Unweighted agreement within each eligible validation criterion on its 0–2 scale."""
    manifest = _read_rows(sample, QUALITY_MANIFEST_FIELDS)
    by_sample = defaultdict(set)
    for row in manifest:
        identity, criterion = _key(row, "criterion_id")
        if not identity or criterion not in QUALITY or criterion in by_sample[identity]:
            raise ValueError("invalid or duplicate quality manifest key")
        by_sample[identity].add(criterion)
    if any(criteria != set(QUALITY) for criteria in by_sample.values()):
        raise ValueError("each eligible sample must include the three native quality criteria")
    keys = {_key(row, "criterion_id") for row in manifest}
    first, second, reference, _ = _human_reference(keys, human_a, human_b, adjudication, quality=True)
    predicted = _read_votes(judge, keys, human=False, quality=True)[0] if judge else None

    def coverage(votes, subset):
        counts = Counter(votes.get(key) or "missing" for key in subset)
        scored = sum(counts[value] for value in RATINGS)
        return {"n_scored": scored, "n_abstained": counts["abstain"], "n_missing": counts["missing"],
                "fraction_scored": _ratio(scored, len(subset))}

    def compare(left, right, subset):
        errors = [abs(int(left[k]) - int(right[k])) for k in subset
                  if left.get(k) in RATINGS and right.get(k) in RATINGS]
        n = len(errors)
        return {"n_comparable": n, "paired_coverage": _ratio(n, len(subset)),
                "exact_agreement": _ratio(errors.count(0), n),
                "within_one_agreement": _ratio(sum(e <= 1 for e in errors), n),
                "mean_absolute_error": _ratio(sum(errors), n)}

    by_criterion = {}
    for criterion in QUALITY:
        subset = [key for key in keys if key[1] == criterion]
        summary = {"n_expected": len(subset), "human_a": coverage(first, subset),
                   "human_b": coverage(second, subset), "reference": coverage(reference, subset),
                   "human_a_vs_human_b": compare(first, second, subset)}
        if predicted is not None:
            summary.update(judge=coverage(predicted, subset),
                           human_a_vs_judge=compare(first, predicted, subset),
                           human_b_vs_judge=compare(second, predicted, subset),
                           reference_vs_judge=compare(reference, predicted, subset))
        by_criterion[criterion] = summary
    return {"n_eligible_validation_trials": len(by_sample), "by_criterion": by_criterion}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", required=True, help="Analyst's validation or quality sample manifest")
    parser.add_argument("--quality", action="store_true", help="Compare 0–2 quality scores")
    parser.add_argument("--judge", help="Judge CSV (optional for --quality)")
    parser.add_argument("--human-a", required=True)
    parser.add_argument("--human-b", required=True)
    parser.add_argument("--adjudication", help="Optional third-reviewer disagreement/abstention CSV")
    args = parser.parse_args()
    if args.quality:
        report = quality_validation_report(args.sample, args.human_a, args.human_b, args.judge, args.adjudication)
    else:
        if not args.judge:
            parser.error("--judge is required for the categorical validation report")
        report = validation_report(args.sample, args.judge, args.human_a, args.human_b, args.adjudication)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
