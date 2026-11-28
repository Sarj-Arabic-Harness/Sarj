"""Compare blinded all-trial judgments with the original Sarj decisions."""
import csv
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile

from evaluation.offline_judge import CHECK_VALUES
from evaluation.offline_reporting import CHECK_STATES, NATIVE_OUTCOMES, _groups, _quality


NORMAL_COMPLETION = "__normal_completion__"
IDENTITY = ("run_id", "task_id", "model", "domain")
TRIAL_FIELDS = (*IDENTITY, "termination", "native_outcome", "judge_outcome", "comparison",
                "native_failed_requirements", "upheld_failed_requirements", "disputed_failed_requirements",
                "inconclusive_failed_requirements", "unreviewed_failed_requirements",
                "judge_failed_native_passes", "judge_failed_native_pending", "gate_comparison",
                "human_review_requested", "human_review_reason")
CHECK_FIELDS = (*IDENTITY, "check_type", "check_id", "native_decision", "judge_decision", "comparison",
                "evidence_ids")
TRIAL_COMPARISONS = {
    ("failed", "passed"): "possible_false_failure",
    ("passed", "failed"): "possible_false_pass",
    ("failed", "failed"): "both_failed",
    ("passed", "passed"): "both_passed",
}


def _compare_check(native, judge):
    if judge == "not_reviewed":
        return "awaiting_judge"
    if judge == "insufficient_evidence":
        return "inconclusive"
    if native == "fail":
        return "upheld_failure" if judge == "fail" else "disputed_failure"
    if native == "pass":
        return "new_failure_on_native_pass" if judge == "fail" else "agreed_pass"
    if native == "pending_review":
        return "failure_on_pending" if judge == "fail" else "pass_on_pending"
    return "native_unscored"


def _csv(path, fields, rows):
    with NamedTemporaryFile(mode="w", newline="", encoding="utf-8", dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
    try:
        with tmp.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def audit_strict_vote(verdict):
    """Derive strict success from a validated full audit, including its execution gate."""
    if verdict is None:
        return "abstain"
    judged = verdict["checks"]
    votes = {v["verdict"] for v in judged.values()}
    if NORMAL_COMPLETION not in judged or votes.difference(CHECK_VALUES):
        raise ValueError("Expected a validated full audit with the execution gate")
    if "fail" in votes:
        return "fail"
    return "pass" if votes == {"pass"} else "abstain"


def _audit_row(row, verdict):
    native_outcome, checks = row["outcome"], row["checks"]
    if native_outcome not in NATIVE_OUTCOMES or set(checks.values()) - CHECK_STATES:
        raise ValueError("Unknown original outcome or check state")
    if NORMAL_COMPLETION in checks:
        raise ValueError("Reserved execution gate conflicts with a task check")
    native = {key: value for key, value in checks.items() if value != "not_applicable"}
    native[NORMAL_COMPLETION] = ("unscored" if native_outcome == "unscored"
                                 else "pass" if row["termination"] == "final" else "fail")
    judged = {} if verdict is None else verdict["checks"]
    if verdict is not None and (set(judged) != set(native) or
                                any(v["verdict"] not in CHECK_VALUES for v in judged.values())):
        raise ValueError("Judgment must cover exactly the applicable requirements and execution gate")
    identity = {k: row[k] for k in IDENTITY}
    decisions = []
    counts = Counter()
    excluded = verdict is None and native_outcome == "unscored" and row["termination"] == "infrastructure_error"
    for key, status in sorted(native.items()):
        result = judged.get(key, {})
        vote = result.get("verdict", "excluded_infrastructure" if excluded else "not_reviewed")
        comparison = "excluded_infrastructure" if excluded else _compare_check(status, vote)
        if key == NORMAL_COMPLETION:
            gate_comparison = comparison
            check_type = "normal_completion"
        else:
            counts[status, comparison] += 1
            check_type = "required_check"
        decisions.append(dict(**identity, check_type=check_type, check_id=key, native_decision=status,
                              judge_decision=vote, comparison=comparison,
                              evidence_ids="|".join(result.get("evidence_ids", []))))

    outcomes = {"pass": "passed", "fail": "failed", "abstain": "inconclusive"}
    outcome = "not_reviewed" if verdict is None else outcomes[audit_strict_vote(verdict)]
    if excluded:
        outcome = "excluded_infrastructure"

    if native_outcome == "unscored":
        trial_comparison = "native_unscored"
    elif outcome in {"not_reviewed", "inconclusive"}:
        trial_comparison = outcome
    else:
        trial_comparison = TRIAL_COMPARISONS.get((native_outcome, outcome), "judge_resolved_pending")
    review_reasons = set()
    if trial_comparison in {"possible_false_failure", "possible_false_pass"}:
        review_reasons.add(trial_comparison)
    for decision in decisions:
        comparison = decision["comparison"]
        if comparison in {"disputed_failure", "new_failure_on_native_pass"}:
            review_reasons.add(comparison)
        elif comparison == "inconclusive" and (decision["native_decision"] == "fail" or outcome == "inconclusive"):
            review_reasons.add("unresolved_evidence")
    trial = dict(**identity, termination=row["termination"], native_outcome=native_outcome,
                 judge_outcome=outcome, comparison=trial_comparison,
                 native_failed_requirements=sum(v == "fail" for v in checks.values()),
                 upheld_failed_requirements=counts["fail", "upheld_failure"],
                 disputed_failed_requirements=counts["fail", "disputed_failure"],
                 inconclusive_failed_requirements=counts["fail", "inconclusive"],
                 unreviewed_failed_requirements=counts["fail", "awaiting_judge"],
                 judge_failed_native_passes=counts["pass", "new_failure_on_native_pass"],
                 judge_failed_native_pending=counts["pending_review", "failure_on_pending"],
                 gate_comparison=gate_comparison,
                 human_review_requested=bool(review_reasons), human_review_reason="|".join(sorted(review_reasons)))
    return trial, decisions


def _cross_tab(records, dimensions):
    counts = Counter()
    for row in records:
        pattern = tuple(row[k] for k in dimensions)
        model, domain = row["model"], row["domain"]
        for group in [("", ""), (model, ""), ("", domain), (model, domain)]:
            counts[(*group, *pattern)] += 1
    fields = ("model", "domain", *dimensions)
    return [dict(zip(fields, key), count=count) for key, count in sorted(counts.items())]


def write_audit_reports(output, rows, verdicts):
    """Write independent trial/rule decisions and disagreements from validated verdicts.

    A judge-only outcome needs every applicable check and the execution gate to pass.
    A single failed check suffices for a judge-only failure. Abstention and the
    absence of a judgment have distinct status. Native grades are always carried through.
    """
    rows = list(rows)
    run_ids = {r["run_id"] for r in rows}
    assignments = {(r["model"], r["task_id"]) for r in rows}
    if len(run_ids) != len(rows) or len(assignments) != len(rows) or set(verdicts) - run_ids:
        raise ValueError("Duplicate trial assignment or unknown judgment")
    trials, decisions = [], []
    for row in sorted(rows, key=lambda r: (r["model"], r["domain"], r["task_id"])):
        trial, observations = _audit_row(row, verdicts.get(row["run_id"]))
        trials.append(trial)
        decisions.extend(observations)

    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    _csv(output / "audit-trials.csv", TRIAL_FIELDS, trials)
    _csv(output / "audit-checks.csv", CHECK_FIELDS, decisions)
    _csv(output / "audit-human-review-queue.csv", TRIAL_FIELDS, (t for t in trials if t["human_review_requested"]))
    quality_inputs = [{**r, "effective_outcome": r["outcome"], "quality": verdicts.get(r["run_id"], {}).get("quality", {})}
                      for r in rows]
    quality_rows = []
    for (model, domain), group in _groups(quality_inputs):
        for entry in _quality(group):
            quality_rows.append({"model": model, "domain": domain, **entry, "eligible_for_judge": entry["applicable"]})
    _csv(output / "audit-communication-quality.csv",
         ("model", "domain", "criterion", "assigned", "applicable", "eligible_for_judge", "scored",
          "missing_or_abstained", "coverage", "score_sum", "mean_scored_only"), quality_rows)
    for label, records, dims in [
        ("trials", trials, ("native_outcome", "judge_outcome", "comparison")),
        ("checks", decisions, ("check_type", "check_id", "native_decision", "judge_decision", "comparison")),
        ("check-totals", decisions, ("check_type", "native_decision", "judge_decision", "comparison")),
    ]:
        _csv(output / f"audit-{label}-cross-tab.csv", ("model", "domain", *dims, "count"), _cross_tab(records, dims))
