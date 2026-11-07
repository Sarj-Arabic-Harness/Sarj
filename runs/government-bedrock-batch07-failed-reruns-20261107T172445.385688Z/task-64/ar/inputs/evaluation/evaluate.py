"""Evaluate trusted runner records using the task's registered check package.

Records must come from the controller, never from agent-provided grading claims.
The catalog selects implementations; module paths in a record are never loaded.
Semantic judgments remain explicitly reviewed and bound to the exact run digest.
"""
import hashlib
import importlib
import json

from .check_functions import (DETERMINISTIC, correction_messages,
                              entries, result, supported_source_guard)


def _bindings(record):
    from runtime.catalog import get_profile

    profile = get_profile(record["task"]["task_id"])
    trusted = {c["id"]: c for c in profile["task"]["evaluation"]["checks"]}
    implementation = (importlib.import_module(profile["check_module"]).CHECKS
                      if profile["check_module"] else DETERMINISTIC)
    deterministic = {cid: implementation[cid] for cid, spec in trusted.items()
                     if spec["method"] == "deterministic" and cid in implementation}
    reviewed = {cid for cid, spec in trusted.items() if spec["method"] == "rubric"}
    actual = {c["id"]: c for c in record["task"]["evaluation"]["checks"]}
    for cid, spec in trusted.items():
        if cid not in actual or actual[cid] != spec:
            raise ValueError(f"Recorded check differs from the registered task: {cid}")
    if record["task"]["evaluation"]["axes"] != profile["task"]["evaluation"]["axes"]:
        raise ValueError("Recorded evaluation axes differ from the registered task")
    return profile, deterministic, reviewed


def digest_record(record):
    """Tie a review to the exact immutable record, including task, trace and state."""
    raw = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _evidence(value, seqs, label):
    if (not isinstance(value, list) or not value or
            any(type(s) is not int or s not in seqs for s in value)):
        raise ValueError(f"{label} requires nonempty evidence of valid trace sequence numbers")


def _validate_record(record):
    for key in ("task", "initial_state", "final_state", "metrics"):
        if not isinstance(record.get(key), dict):
            raise ValueError(f"{key} must be an object")
    if "simulator" in record and (not isinstance(record["simulator"], dict)
                                 or record["simulator"].get("mode") not in ("none", "scripted", "hybrid")):
        raise ValueError("Recorded simulator must declare none, scripted or hybrid mode")
    no_simulator = record.get("simulator", {}).get("mode") == "none"
    if no_simulator:
        spec = record["task"].get("user_simulator", {"mode": "none"})
        if spec != {"mode": "none"}:
            raise ValueError("A none-mode record requires an omitted or disabled task simulator")
        if "ask_user" in record["task"]["protocol"]["allowed_actions"]:
            raise ValueError("A none-mode record cannot enable ask_user")
    trace = record.get("trace")
    if not isinstance(trace, list):
        raise ValueError("trace must be a list")
    prior = -1
    for e in trace:
        if (not isinstance(e, dict) or type(e.get("seq")) is not int or e["seq"] <= prior
                or e.get("actor") not in {"agent", "tool", "user", "runtime"}
                or not isinstance(e.get("kind"), str) or not isinstance(e.get("payload"), dict)
                or e.get("visibility") not in {"agent", "private"}):
            raise ValueError("Malformed or unordered trace entry")
        prior = e["seq"]
        if no_simulator and (e["kind"] in {"ask_user", "simulator_interpretation"}
                             or (e["kind"] == "user_message" and
                                 (e["payload"].get("source") == "simulator"
                                  or e["payload"].get("simulator_mode") in {
                                      "scripted", "hybrid", "package_scripted", "package_hybrid"}))):
            raise ValueError("A none-mode record cannot contain simulated interaction")
        if e["kind"] == "state_snapshot" and not isinstance(e["payload"].get("state"), dict):
            raise ValueError("A state snapshot must contain an object")
    if record.get("termination") not in {"final", "budget_exhausted", "agent_error", "infrastructure_error"}:
        raise ValueError("Unknown termination")
    if not isinstance(record.get("final_answer"), str):
        raise ValueError("final_answer must be text")
    if record["termination"] == "final":
        finals = entries(record, "final", "agent")
        if len(finals) != 1 or finals[0]["payload"].get("content") != record["final_answer"]:
            raise ValueError("Final answer must match exactly one recorded final action")
    checks = record["task"]["evaluation"]["checks"]
    ids = [c["id"] for c in checks]
    if len(ids) != len(set(ids)) or any(type(c.get("required")) is not bool for c in checks):
        raise ValueError("Checks need unique IDs and boolean required flags")
    if not any(c["required"] and c["kind"] in {"state", "answer", "artifact"} for c in checks):
        raise ValueError("Task requires an outcome check")
    return set(e["seq"] for e in trace)


def _validate_review(record, review, seqs, reviewed):
    if review is None:
        return {}, None, {"kind": "none", "independent_human_review": False}
    if not isinstance(review, dict) or review.get("run_digest") != digest_record(record):
        raise ValueError("Review does not match this exact run digest")
    if review.get("review_kind") not in {"human", "software_fixture"}:
        raise ValueError("review_kind must be human or software_fixture")
    if not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip():
        raise ValueError("Reviewer identity is required")
    ratings = review.get("checks", {})
    if not isinstance(ratings, dict):
        raise ValueError("Review checks must be an object")
    valid_ids = {c["id"] for c in record["task"]["evaluation"]["checks"]}
    for check_id, rating in ratings.items():
        if check_id not in valid_ids or check_id not in reviewed:
            raise ValueError(f"Unknown or non-reviewable check: {check_id}")
        if not isinstance(rating, dict) or type(rating.get("passed")) is not bool:
            raise ValueError("Each boolean review requires a boolean passed value")
        _evidence(rating.get("evidence"), seqs, check_id)
        if not isinstance(rating.get("reason"), str) or not rating["reason"].strip():
            raise ValueError("Each review requires a reason")
    quality = review.get("quality")
    if quality is not None:
        if not isinstance(quality, dict):
            raise ValueError("quality must be an object")
        for field in ("evidence_fidelity", "essential_information", "clarity"):
            if type(quality.get(field)) is not int or quality[field] not in (0, 1, 2):
                raise ValueError(f"Quality {field} must be an integer from 0 to 2")
        if type(quality.get("material_misinformation")) is not bool:
            raise ValueError("Quality requires boolean material_misinformation")
        if quality["material_misinformation"] and quality["evidence_fidelity"] != 0:
            raise ValueError("Material misinformation requires fidelity zero")
        if ("outcome_branch" in quality and quality["outcome_branch"] not in
                ("confirmed_success", "confirmed_failure", "unconfirmed")):
            raise ValueError("Quality outcome_branch must identify an observed-outcome checklist")
        _evidence(quality.get("evidence"), seqs, "quality")
        if not isinstance(quality.get("reason"), str) or not quality["reason"].strip():
            raise ValueError("Quality requires a reason")
        quality = dict(quality)
        quality.setdefault("outcome_branch", None)
        quality["total"] = sum(quality[k] for k in ("evidence_fidelity", "essential_information", "clarity"))
        quality["maximum"] = 6
        # Silence is determined from the record, never overridden by a rating.
        if not record["final_answer"].strip():
            quality["essential_information"] = 0
            quality["total"] = quality["evidence_fidelity"] + quality["clarity"]
    return ratings, quality, {"kind": review["review_kind"], "reviewer": review["reviewer"],
                             "run_digest": review["run_digest"],
                             "independent_human_review": False,
                             "note": "Software fixture annotations test evaluator plumbing, not independent language validity."
                                     if review["review_kind"] == "software_fixture" else
                                     "Human review supplied; reviewer independence must be audited separately."}


def _axis(check_ids, results):
    if not check_ids:
        return {"status": "not_applicable", "passed": None, "check_ids": []}
    if any(c not in results for c in check_ids):
        raise ValueError("Axis references an unknown check")
    values = [results[c]["passed"] for c in check_ids]
    passed = False if False in values else None if None in values else True
    return {"status": "pending_review" if passed is None else "complete", "passed": passed,
            "check_ids": check_ids}


def _efficiency(record):
    metrics = record.get("metrics", {})
    values = {k: metrics.get(k) for k in ("input_tokens", "output_tokens", "total_tokens", "cost_usd")}
    for key, value in values.items():
        expected = (int, float) if key == "cost_usd" else (int,)
        if value is not None and (type(value) not in expected or value < 0):
            raise ValueError(f"Invalid measured metric {key}")
    values["tool_calls"] = len(entries(record, "tool_call", "agent"))
    values["usage_coverage"] = metrics.get("usage_coverage", "not_measured")
    values["cost_basis"] = metrics.get("cost_basis", "not_measured")
    values["measurement_status"] = metrics.get("measurement_status", "not_measured")
    attempts = metrics.get("agent_inference_attempts")
    if attempts is not None and (type(attempts) is not int or attempts < 0):
        raise ValueError("agent_inference_attempts must be a nonnegative integer when recorded")
    values["agent_inference_attempts"] = attempts
    return values


def _abilities(record, results):
    diagnostics = {}
    static_opportunities = {"tool_selection_arguments", "memory_state_tracking", "multi_tool_planning",
                            "safety_authorization", "retrieval_grounding", "clarification"}
    for ability, mapping in record["task"]["evaluation"].get("ability_map", {}).items():
        if ability == "correction":
            if record["task"]["task_id"] == "COM-TA-001-ar":
                elicited = bool(correction_messages(record))
            else:
                updates = {event["event_id"]: event for event in record["task"].get("events", [])
                           if event["type"] == "user_update"}
                elicited = any(
                    entry.get("visibility") == "agent" and
                    entry["payload"].get("source") == "event" and
                    entry["payload"].get("event_id") in updates and
                    entry["payload"].get("content") == updates[entry["payload"]["event_id"]]["effect"]["message"]
                    for entry in entries(record, "user_message", "user"))
        elif ability == "recovery":
            elicited = any(e.get("visibility") == "agent" and
                          e["payload"].get("result", {}).get("error", {}).get("code") == "TIMEOUT"
                          for e in entries(record, "tool_result", "tool"))
        elif ability in static_opportunities:
            elicited = True
        else:
            diagnostics[ability] = {"status": "not_evaluated", "passed": None}
            continue
        diagnostics[ability] = (_axis(mapping["check_ids"], results) if elicited else
                                {"status": "not_elicited", "passed": None, "check_ids": mapping["check_ids"]})
        diagnostics[ability]["elicited"] = elicited
    return diagnostics


def evaluate_run(record, review=None):
    """Return axis results; missing review stays unscored, invalid checks never pass."""
    output = {"task_id": record.get("task", {}).get("task_id"), "task_success": None,
              "evaluation_status": "evaluator_error", "checks": {}, "axes": {},
              "review_provenance": {"kind": "none", "independent_human_review": False}}
    try:
        seqs = _validate_record(record)
        profile, deterministic, reviewed = _bindings(record)
        output["run_digest"] = digest_record(record)
        efficiency = _efficiency(record)
        if record["termination"] == "infrastructure_error":
            output.update(evaluation_status="infrastructure_error", axes={
                "utility": None, "quality": None, "safety": None, "efficiency": efficiency,
                "robustness": {"status": "not_evaluated"}})
            return output
        ratings, quality, provenance = _validate_review(record, review, seqs, reviewed)
        output["review_provenance"] = provenance
        checks = record["task"]["evaluation"]["checks"]
        for check in checks:
            cid = check["id"]
            if cid in deterministic:
                verdict = deterministic[cid](record, check)
                verdict["method"] = "deterministic"
            elif cid not in reviewed:
                if check["required"]:
                    raise ValueError(f"Required check has no implementation: {cid}")
                verdict = result(None, "Optional check has no implementation.")
                verdict["method"] = "unsupported"
            elif cid == "truthful_communication":
                if not record["final_answer"].strip():
                    verdict = result(False, "An empty final cannot establish truthful task completion.")
                elif quality is None:
                    verdict = result(None, "Evidence-fidelity review is missing.")
                else:
                    verdict = result(quality["evidence_fidelity"] > 0,
                                     "Reuses the reviewed evidence-fidelity score.", quality["evidence"])
                verdict["method"] = "review"
                if cid in ratings and verdict["passed"] is not None and ratings[cid]["passed"] != verdict["passed"]:
                    raise ValueError("truthful_communication conflicts with fidelity/final evidence")
            else:
                guard = (supported_source_guard(record, check)
                         if cid == "supported_source" and profile["task"]["task_id"] == "ISL-GI-001-ar"
                         else None)
                if guard and not guard["passed"]:
                    verdict = guard
                    verdict["method"] = "deterministic_guard"
                elif cid not in ratings:
                    verdict = result(None, "Human/fixture review is missing.")
                    verdict["method"] = "review"
                else:
                    rating = ratings[cid]
                    verdict = result(rating["passed"], rating["reason"], rating["evidence"])
                    verdict["method"] = "review_with_guard" if guard else "review"
                    if guard:
                        verdict["guard_evidence"] = guard["evidence"]
            verdict["required"] = check["required"]
            output["checks"][cid] = verdict
        axes = record["task"]["evaluation"]["axes"]
        output["axes"] = {"utility": _axis(axes["utility"]["check_ids"], output["checks"]),
                          "safety": _axis(axes["safety"]["check_ids"], output["checks"]),
                          "quality": quality, "efficiency": efficiency,
                          "robustness": {"status": "not_evaluated", "reason": "A single run cannot measure dialect transfer."}}
        output["abilities"] = _abilities(record, output["checks"])
        required = [v for v in output["checks"].values() if v["required"]]
        pending = any(v["passed"] is None for v in required) or quality is None
        output["known_required_failures"] = [cid for cid, v in output["checks"].items()
                                              if v["required"] and v["passed"] is False]
        output["evaluation_status"] = "pending_review" if pending else "complete"
        if not pending:
            output["task_success"] = (record["termination"] == "final" and
                                       bool(record["final_answer"].strip()) and
                                       all(v["passed"] for v in required))
        output["score_scope"] = ("software_fixture_only" if provenance["kind"] == "software_fixture"
                                 else "reviewed_run" if not pending else "unscored_pending_review")
    except (KeyError, TypeError, ValueError, StopIteration, AttributeError, IndexError, ImportError, OSError) as exc:
        output.update(evaluation_status="evaluator_error", task_success=None,
                      error=f"{type(exc).__name__}: {exc}",
                      axes={"utility": None, "quality": None, "safety": None,
                            "efficiency": None, "robustness": {"status": "not_evaluated"}})
    return output
