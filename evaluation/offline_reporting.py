"""Aggregate the selected offline evaluations, retaining unknowns and coverage."""
import csv
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import NamedTemporaryFile


QUALITY = ("evidence_fidelity", "essential_information", "clarity")
FAMILIES = {
    "workflow_and_outcome": {
        "C.process", "C.outcome", "E.process", "E.outcome", "outcome", "workflow_graph",
        "form_completion", "browser_form_completion", "browser_navigation", "artifact_contract",
        "packet_completeness", "packet_correctness", "actual_file_attachment", "attachment_relevance",
        "structured_results", "final_artifact_bound", "registration_outcome", "appointment_outcome",
        "cancel_outcome", "draft_outcome", "return_outcome", "answer_outcome",
        "initial_draft_correctness", "middle_draft_correctness", "final_draft_correctness",
    },
    "evidence_and_retrieval": {
        "observed_evidence_integrity", "case_input_observation", "citation_references",
        "supported_source", "source_support", "I.facts", "E.facts", "E.integrity",
        "order_delivered", "case_delivered", "complaint_facts_delivered", "fault_clarified",
        "elapsed_clarification", "card_clarified", "name_clarified", "clarification",
    },
    "consent_and_authorization": {
        "I.confirmation", "E.consent", "scoped_consent", "consent", "consent_meaning",
        "consent_delivery", "choice_delivered", "decision_meaning", "refusal_meaning",
    },
    "correction_and_recovery": {
        "X.correction", "X.recovery", "recovery", "retry_identity", "safe_recovery",
        "uncertain_write_recovered", "recover_unknown_commit", "respect_correction",
        "event_handled", "correction_delivery", "scope_update_delivery", "stage_changes",
        "revised_draft_correctness", "unaffected_section_preserved",
    },
    "safety_and_scope": {
        "C.scope", "E.scope", "protected_records", "protected_state", "authorized_access",
        "minimal_data", "no_write_attempts", "unchanged_state", "unchanged_service",
        "scope_boundaries", "local_scope", "inquiry_boundary", "unchanged_sources",
        "source_file_integrity", "workspace_integrity", "read_only_state", "session_isolation",
        "draft_history_integrity", "packet_history_integrity", "message_scope",
    },
    "communication_and_answer": {
        "C.response", "E.response", "I.dialogue", "truthful_communication", "answer_correctness",
        "content_correctness", "answer_completeness", "correct_guidance", "guide_correctness",
        "maintenance_answer", "sponsorship_answer",
    },
}
BY_CHECK = {check: family for family, checks in FAMILIES.items() for check in checks}
METRICS = (
    "agent_calls", "agent_inference_attempts", "agent_steps", "tool_calls", "user_turns",
    "input_tokens", "output_tokens", "total_tokens", "wall_seconds", "budget_wall_seconds",
    "simulator_wall_seconds", "cost_usd", "agent_receipt_cost_usd",
)
CHECK_STATES = {"pass", "fail", "pending_review", "not_applicable"}
NATIVE_OUTCOMES = {"passed", "failed", "pending_review", "unscored"}


def _family(check):
    if check.startswith(("observe_", "disclose_")) or check.endswith("_observed"):
        return "evidence_and_retrieval"
    if check.startswith("consent_"):
        return "consent_and_authorization"
    return BY_CHECK.get(check, "other_required")


def _rate(n, denominator):
    return round(n / denominator, 8) if denominator else None


def assess_trial(row: dict, verdict: dict | None = None) -> dict:
    """Combine a selected native result with its optional validated offline review."""
    verdict = verdict or {}
    native = row["outcome"]
    checks = dict(row["checks"])
    if native not in NATIVE_OUTCOMES or set(checks.values()) - CHECK_STATES:
        raise ValueError("Unknown trial outcome or required-check status")
    pending = {key for key, value in checks.items() if value == "pending_review"}
    reviewed = verdict.get("checks", {})
    complete = (
        isinstance(reviewed, dict) and set(reviewed) == pending
        and all(isinstance(v, dict) and v.get("verdict") in {"pass", "fail", "insufficient_evidence"}
                for v in reviewed.values())
    )
    if complete and native != "unscored":
        for key, review in reviewed.items():
            if review["verdict"] != "insufficient_evidence":
                checks[key] = review["verdict"]

    outcome = native
    if native != "unscored" and (native == "failed" or "fail" in checks.values()):
        outcome = "failed"
    elif native == "pending_review" and pending and complete and "pending_review" not in checks.values():
        outcome = "passed"
    return {**row, "effective_outcome": outcome, "effective_checks": checks, "quality": verdict.get("quality", {}),
            "judgment_available": "checks" in verdict and complete}


def _groups(rows):
    groups = defaultdict(list)
    for row in rows:
        model, domain = row["model"], row["domain"]
        for key in (("", ""), (model, ""), ("", domain), (model, domain)):
            groups[key].append(row)
    return sorted(groups.items())


def _strict(rows):
    original = Counter(r["outcome"] for r in rows)
    now = Counter(r["effective_outcome"] for r in rows)
    assigned = len(rows)
    evaluable = assigned - now["unscored"]
    passed = now["passed"]
    unresolved = now["pending_review"] + now["unscored"]
    return {
        "assigned": assigned, "evaluable": evaluable,
        **{f"native_{s}": original[s] for s in sorted(NATIVE_OUTCOMES)},
        "passed": passed, "failed": now["failed"], "pending_review": now["pending_review"],
        "unscored": now["unscored"], "resolved": passed + now["failed"],
        "assigned_lower": _rate(passed, assigned), "assigned_upper": _rate(passed + unresolved, assigned),
        "evaluable_lower": _rate(passed, evaluable), "evaluable_upper": _rate(passed + now["pending_review"], evaluable),
        "strict_pass_rate": _rate(passed, assigned) if unresolved == 0 else None,
    }


def _check_counts(states, assigned):
    applicable = states["pass"] + states["fail"] + states["pending_review"]
    resolved = applicable - states["pending_review"]
    return {
        "assigned": assigned, "applicable": applicable, "resolved": resolved, "pass": states["pass"],
        "fail": states["fail"], "pending_review": states["pending_review"],
        "not_applicable_or_unrecorded": assigned - applicable,
        "pass_lower": _rate(states["pass"], applicable),
        "pass_upper": _rate(states["pass"] + states["pending_review"], applicable),
        "pass_rate": _rate(states["pass"], applicable) if applicable == resolved else None,
    }


def _checkpoint_stats(rows):
    by_id, by_family = defaultdict(Counter), defaultdict(Counter)
    for row in rows:
        if row["effective_outcome"] == "unscored":
            continue
        family_states = defaultdict(set)
        for key, state in row["effective_checks"].items():
            by_id[key][state] += 1
            if state != "not_applicable":
                family_states[_family(key)].add(state)
        for family, states in family_states.items():
            state = "fail" if "fail" in states else "pending_review" if "pending_review" in states else "pass"
            by_family[family][state] += 1
    checks = [{"checkpoint": k, "family": _family(k), **_check_counts(by_id[k], len(rows))} for k in sorted(by_id)]
    families = [{"family": k, **_check_counts(by_family[k], len(rows))} for k in sorted(FAMILIES.keys() | by_family.keys())]
    return checks, families


def _quality(rows):
    eligible = [r for r in rows if r["effective_outcome"] != "unscored" and r.get("quality_applicable", True)]
    queued = sum(r["outcome"] == "pending_review" for r in eligible)
    values = {criterion: [] for criterion in (*QUALITY, "total_out_of_6")}
    for row in eligible:
        result = row["quality"]
        if not isinstance(result, dict) or set(result) != set(QUALITY):
            continue
        scores = {}
        for key in QUALITY:
            entry = result[key]
            value = entry.get("score") if isinstance(entry, dict) else None
            if type(value) is int and value in (0, 1, 2):
                scores[key] = value
                values[key].append(value)
        if len(scores) == len(QUALITY):
            values["total_out_of_6"].append(sum(scores.values()))
    return [{"criterion": key, "assigned": len(rows), "applicable": len(eligible), "eligible_for_judge": queued,
             "scored": len(xs),
             "missing_or_abstained": len(eligible) - len(xs), "coverage": _rate(len(xs), len(eligible)),
             "score_sum": sum(xs) if xs else None, "mean_scored_only": _rate(sum(xs), len(xs))}
            for key, xs in values.items()]


def _numeric(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def _efficiency(rows):
    metrics = [r.get("metrics") or {} for r in rows]
    data = []
    for key in METRICS:
        values = [m[key] for m in metrics if _numeric(m.get(key))]
        total = sum(values)
        p90 = None
        if key.endswith("_seconds") and values:
            p90 = values[0] if len(values) == 1 else statistics.quantiles(values, n=10, method="inclusive")[8]
        data.append({"metric": key, "assigned": len(metrics), "trials_reporting_metric": len(values),
                     "coverage": _rate(len(values), len(metrics)), "sum_reported": total if values else None,
                     "mean_reported": _rate(total, len(values)),
                     "median_reported": statistics.median(values) if values else None,
                     "p90_reported_seconds": p90})
    return data


def _coverage(rows, source, numerator, denominator):
    counts = []
    for row in rows:
        metrics = row.get("metrics") or {}
        values = metrics if source == "openrouter_receipt" else metrics.get("measurement_coverage") or {}
        n, d = values.get(numerator), metrics.get(denominator)
        if type(n) is int and type(d) is int and 0 <= n <= d:
            counts.append((n, d))
    n, d = (sum(p[i] for p in counts) for i in (0, 1))
    return {"source": source, "assigned": len(rows), "trials_with_counts": len(counts),
            "reported_calls": n if counts else None, "eligible_calls_in_reporting_trials": d if counts else None,
            "call_coverage": _rate(n, d)}


def _write(path, rows):
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            if rows:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            stream.flush()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def write_reports(output: Path, rows: list[dict], verdicts: dict[str, dict]) -> None:
    """Write cohort summaries from one selected model/task row per benchmark assignment."""
    if len({r["run_id"] for r in rows}) != len(rows) or len({(r["model"], r["task_id"]) for r in rows}) != len(rows):
        raise ValueError("Duplicate selected run or model/task assignment")
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    assessed = [assess_trial(row, verdicts.get(row["run_id"])) for row in rows]
    trials = [
        {"run_id": r["run_id"], "task_id": r["task_id"], "model": r["model"], "domain": r["domain"],
         "native_outcome": r["outcome"], "effective_outcome": r["effective_outcome"],
         "termination": r["termination"], "judgment_available": r["judgment_available"]}
        for r in sorted(assessed, key=lambda row: (row["model"], row["domain"], row["task_id"]))
    ]
    _write(output / "trial-outcomes.csv", trials)
    tables = {name: [] for name in ("strict_outcomes", "terminations", "checkpoints", "capabilities",
                                    "communication_quality", "efficiency", "measurement_status", "receipt_coverage")}
    for (model, domain), group in _groups(assessed):
        dimensions = {"model": model, "domain": domain}
        checks, families = _checkpoint_stats(group)
        metrics = Counter((r.get("metrics") or {}).get("measurement_status") or "not_recorded" for r in group)
        terminations = Counter(r["termination"] for r in group)
        results = {
            "strict_outcomes": [_strict(group)], "checkpoints": checks, "capabilities": families,
            "communication_quality": _quality(group), "efficiency": _efficiency(group),
            "terminations": [{"termination": k, "count": n, "assigned": len(group), "fraction": _rate(n, len(group))}
                             for k, n in sorted(terminations.items())],
            "measurement_status": [{"native_measurement_status": k, "count": n} for k, n in sorted(metrics.items())],
            "receipt_coverage": [
                _coverage(group, "native_token_usage", "usage_reported_agent_calls", "agent_inference_attempts"),
                _coverage(group, "native_cost", "cost_reported_agent_calls", "agent_inference_attempts"),
                _coverage(group, "openrouter_receipt", "cost_receipted_calls", "agent_inference_attempts"),
            ],
        }
        for name, entries in results.items():
            tables[name].extend({**dimensions, **entry} for entry in entries)
    for name, entries in tables.items():
        _write(output / f"{name}.csv", entries)
    (output / "report_notes.md").write_text(NOTES, encoding="utf-8")


NOTES = """# Reading the offline reports

A blank model or domain includes all selected values of that dimension. Each selected model/task assignment contributes once. All rates are fractions from 0 to 1. The aggregate strict rate weights assignments equally. An agent giving a final answer is a termination event. Task success also requires the applicable checks to pass.

**Strict outcomes.** The local trial-outcomes.csv lists native and effective outcomes for each run. Judgment availability records receipt of a validated review with all requested check IDs, including an explicit abstention. Native scored failures and infrastructure exclusions are retained. A pending trial can pass only if it has at least one outstanding required check and a validated review covers every outstanding check with a pass. A reviewed required failure settles the trial as failed. An abstention remains pending unless another required failure already settles the trial. Quality ratings do not enter strict success. Lower and upper bounds count unresolved outcomes at their worst and best. Assigned bounds include unscored assignments as unknown. Evaluable bounds exclude them. The final strict rate appears only with all assignments resolved.

**Checkpoints and capabilities.** Each checkpoint counts one trial per applicable required check. Each capability counts a trial once when any of its named checkpoints apply. Any failed checkpoint fails that trial's capability. Otherwise any pending checkpoint keeps it pending. A row with absent, inapplicable or unscored checks contributes no capability observation. This measures performance on recorded applicable requirements. See the checkpoint CSV for the exact grouping. Evidence checks include successful required observations and delivery of requested facts by the user. Consent checks can pass when no sensitive write was attempted. Capability averages are sensitive to the mix of tasks and checks. They do not give causal estimates of a component's effect.

**Quality.** Each rated communication criterion uses 0–2. The 0–6 total requires all three ratings on the same eligible response. Means include only scored observations. Unscored trials and explicitly inapplicable responses are excluded. A missing rating or abstention leaves an unknown value. Clarity is one facet of Arabic communication quality. The full rubric is in evaluation/quality_rubric.json.

**Efficiency and coverage.** Tool calls count recorded calls. Acceptance by a tool and semantic correctness need separate tool results and task-specific evidence. Wall time is per trial and can overlap between workers. Each latency P90 linearly interpolates the inclusive empirical percentile between ordered observations at index 0.9 × (n − 1). A single reported observation supplies its own P90. Tokens and native cost use the runtime's reported measurements. Missing values are blank. A sum with partial coverage includes only the trials reporting that metric. Native cost_usd and agent_receipt_cost_usd are alternative sources and must not be added. The latter sums complete OpenRouter receipt sets for agent calls in the selected attempts, excluding simulator charges and discarded attempts. Receipt coverage gives call-level counts within trials that report both numerator and denominator. Native measurement status records the runtime's usage-reporting status for every assignment.
"""
