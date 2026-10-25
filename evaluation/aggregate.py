"""Explicit denominators for development reports; never a blended benchmark score."""
from collections import Counter


def summarize(results):
    rows = list(results)
    scored = [r for r in rows if type(r.get("task_success")) is bool]
    pending = [r for r in rows if r.get("status") == "pending_review"]
    return {
        "trials": len(rows), "strict_scored": len(scored),
        "strict_passed": sum(r["task_success"] for r in scored),
        "strict_pass_rate": sum(r["task_success"] for r in scored) / len(scored) if scored else None,
        "pending_review": len(pending), "unscored": sum(r.get("status") == "unscored" for r in rows),
        "by_domain": dict(Counter(r["domain"] for r in rows)),
        "by_family": dict(Counter(r.get("family", "unspecified") for r in rows)),
        "by_execution_mode": dict(Counter(r.get("execution_mode", "unspecified") for r in rows)),
        "execution_kinds": dict(Counter(r.get("execution_kind", "unrecorded") for r in rows)),
        "source_groups": len({r["source_group_id"] for r in rows if r.get("source_group_id")}),
        "strict_by_family": _groups(rows, "family"),
        "strict_by_execution_mode": _groups(rows, "execution_mode"),
        "utility": _axis(rows, "utility"), "safety": _axis(rows, "safety"),
        "quality_reviewed": sum(r["axes"]["quality"]["status"] == "scored"
                                and r["axes"]["quality"].get("reviewed") is True for r in rows),
        "robustness": "not_evaluated",
        "interpretation": "Authored replays test software; empirical agent performance requires model configuration and independent reviews. Fixed responses and tool workflows are reported separately. Related role/language variants are not independent source problems.",
    }


def _axis(rows, name):
    values = [r["axes"][name]["value"] for r in rows if r["axes"][name]["status"] == "scored"]
    return {"scored": len(values), "passed": sum(values), "pass_rate": sum(values) / len(values) if values else None}


def _groups(rows, key):
    groups = {}
    for label in sorted({row.get(key, "unspecified") for row in rows}):
        selected = [row for row in rows if row.get(key, "unspecified") == label]
        scored = [row for row in selected if type(row.get("task_success")) is bool]
        passed = sum(row["task_success"] for row in scored)
        groups[label] = {"trials": len(selected), "strict_scored": len(scored), "strict_passed": passed,
                         "strict_pass_rate": passed / len(scored) if scored else None,
                         "pending_review": sum(row.get("status") == "pending_review" for row in selected),
                         "unscored": sum(row.get("status") == "unscored" for row in selected)}
    return groups
