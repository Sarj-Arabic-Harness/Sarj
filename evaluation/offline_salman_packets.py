"""Convert an archived selected run into a blinded Sarj judge packet."""

from hashlib import sha256
import json
from pathlib import PurePosixPath

from . import offline_packets as local


STRICT_RULE = (
    "Strict task success requires final termination and every required check to pass. A required "
    "check violation, an agent error or an exhausted task budget establishes failure. An infrastructure "
    "or evaluator interruption is unscored. If no failure is established and a required decision is "
    "unresolved, abstain. Cite specific evidence for each decisive finding."
)
GUIDANCE = local.GUIDANCE + (
    " Independently evaluate each listed rule. Use the meaning of an actual, timely delivered "
    "conversational user reply for consent, refusal, or disclosure rules. Keep authored scope, "
    "timing, observation, and action requirements. A requirement conditional on an attempted "
    "action can be satisfied when that action was never attempted. For an infrastructure or "
    "evaluator interruption, abstain on obligations whose assessment depends on the missing execution."
)


def reviewer(kind, **fields):
    return {"visibility": "reviewer_only", "kind": kind, **fields}


def _events(source, diagnostic, task):
    events = source["events"]
    trace_type = source["trace_source"]
    if trace_type == "trace":
        record = {"trace": [{"type": e["kind"], "seq": e["seq"], **e["payload"]} for e in events],
                  "task_snapshot": task}
    elif trace_type in ("curation_record.trace", "team_record.trace"):
        record = {"team_record": {"trace": events}}
    else:
        raise ValueError("Unknown archived trace format")
    record["session_boundaries"] = (source.get("session_boundaries") or
                                    diagnostic.get("behavior_evidence", {}).get("session_boundaries", []))
    evidence = local._trace_evidence(record)
    for e in events:
        key = "event-" + str(e["seq"])
        if key not in evidence:
            continue
        kind = e["kind"]
        if kind in ("tool_error_diagnostic", "agent_error", "budget_exhausted"):
            evidence[key].update(local._take(e["payload"], "native_message", "message", "code", "budget"))
        if e["payload"].get("rejected_by_budget"):
            evidence[key]["rejected_by_budget"] = True
        if e["payload"].get("delivered") is False:
            evidence[key]["delivered"] = False
    return evidence


def _clinical_reference(raw, spec):
    data = json.loads(raw)
    pages = data["pages"]
    ids = {v["id"] for v in (spec.get("correct_outcome") or {}).get("evidence", [])
           if isinstance(v, dict) and isinstance(v.get("id"), str)}
    entries = [v for page in pages for v in page.get("entry", [])]
    selected = [v for v in entries if (v.get("resource") or {}).get("id") in ids]
    return {"representation": "task_referenced_resources", "resources": selected,
            "reference_entry_count": len(entries), "included_entries": len(selected),
            "limitations": "Only task-referenced resource IDs are included from this separate reference fixture."}


def _add_files(evidence, source, spec, read_asset):
    accepted_kinds = {"agent_saved_file", "quality_rubric", "case_source",
                      "cited_source_original", "referenced_clinical_observations"}
    for i, ref in enumerate(source["files"], 1):
        kind = ref["kind"]
        if kind not in accepted_kinds:
            raise ValueError("Unknown archived file kind")
        if read_asset is None:
            raise ValueError("Archived files require a verified asset reader")
        raw = read_asset(ref)
        if len(raw) != ref["bytes"] or sha256(raw).hexdigest() != ref["sha256"]:
            raise ValueError("Archived asset digest mismatch")
        name = PurePosixPath(ref["source_path"]).name
        if kind == "quality_rubric":
            qref = spec.get("axes", {}).get("quality", {}).get("rubric_ref")
            if qref not in local.RUBRICS:
                raise ValueError("Unknown native quality rubric")
            anchors = {c["id"]: local._take(c, "scope", "scores")
                       for c in json.loads(raw)["criteria"]}
            if anchors != local._rubric(qref):
                raise ValueError("Quality rubric conflicts with archived rubric")
            continue
        item = reviewer("retained_artifact" if kind == "agent_saved_file" else "authored_source_reference",
                        name=name)
        if kind == "referenced_clinical_observations":
            item.update(_clinical_reference(raw, spec))
        elif len(raw) > local.MAX_ARTIFACT_BYTES:
            item.update(status="content_unavailable", reason="File exceeds review size limit")
        else:
            try:
                item.update(local._artifact_text(raw, PurePosixPath(name).suffix.lower()))
            except Exception as exc:
                item.update(status="content_unavailable", reason=type(exc).__name__ + " while extracting file")
        evidence[f"artifact-{i}"] = item


def _terminal_action(source, diagnostic):
    turns = source.get("model_turns") or []
    attempted = (turns[-1].get("output") if turns else None) or (
        diagnostic.get("failure_details", {}).get("rejected_agent_output"))
    if not attempted:
        return reviewer("last_attempted_action", status="Captured terminal action unavailable")
    calls = attempted.get("attempted_tool_calls") or []
    text = "".join(attempted.get("visible_text_parts") or [])
    return reviewer("last_attempted_action", tool_call_count=len(calls),
                    tool_calls=[local._take(call, "function", "arguments", "parse_error") for call in calls],
                    nonempty_free_text=bool(text.strip()), attempted_text=text,
                    delivery="Attempted output, not accepted customer communication.")


def build_packet(source_packet, diagnostics, task_snapshot, *, read_asset=None):
    source, task = source_packet, task_snapshot
    for field in ("run_id", "model", "task_id", "pack_id", "domain", "termination"):
        if source[field] != diagnostics[field]:
            raise ValueError("Archived packet and diagnostic disagree")
    if source["domain"] != task["domain"] or source["task_id"] != task["task_id"]:
        raise ValueError("Task snapshot does not match selected trial")
    if source["termination"] not in ("final", "agent_error", "budget_exhausted"):
        raise ValueError("Infrastructure or unrecognized ending cannot enter judge queue")
    spec = task["evaluation"]
    definitions = {s["id"]: s for s in spec["checks"]}
    if len(definitions) != len(spec["checks"]) or local.NORMAL_COMPLETION in definitions:
        raise ValueError("Invalid set of task rules")
    required = {k for k, v in definitions.items() if v["required"]}
    if not required.issubset(diagnostics["checks"]):
        raise ValueError("Missing required archived check")
    public = source["initial_public_request"]
    initial = {"visibility": "public_at_start", **local._take(public.get("agent_input", {}),
               "user_request", "context", "history"), **local._take(public, "policy", "clock", "protocol")}
    evidence = {"initial": initial, **_events(source, diagnostics, task)}
    checks = {}
    review = source.get("reviewer_material") or {}
    materials = review.get("per_check_review_material") or {}
    for key, diagnostic in diagnostics["checks"].items():
        definition = diagnostic.get("definition")
        if definition != definitions.get(key):
            raise ValueError("Archived rule definition differs from the frozen task")
        result = diagnostic["result"]
        if key not in required or result.get("status") == "not_applicable":
            continue
        if result.get("required", True) is not True:
            raise ValueError("Archived required flag conflicts with the task")
        checks[key] = {"rule": definition["rule"]}
        if "expected" in definition:
            evidence["expected-" + key] = reviewer("expected_check_value", check=key,
                                                   expected=definition["expected"])
        if materials.get(key):
            ref = "review-material-" + key
            evidence[ref] = reviewer("native_review_material", material=materials[key])
            checks[key]["reference"] = ref
    checks[local.NORMAL_COMPLETION] = {"rule": local.COMPLETION_RULE}
    if spec.get("correct_outcome"):
        evidence["outcome-reference"] = reviewer("authored_reference", content=spec["correct_outcome"])
    qspec = spec.get("axes", {}).get("quality", {})
    if qspec.get("required_information"):
        evidence["quality-checklist"] = reviewer("authored_response_checklist", requirements=qspec["required_information"])
    rubric = qspec.get("rubric_ref")
    # The native healthcare pack does not score prose on numeric-list/write-completion tasks.
    quality = local._rubric(rubric) if source["domain"] != "healthcare" and rubric in local.RUBRICS else {}
    evidence["termination"] = reviewer("execution_termination", termination=source["termination"],
        observed_usage=local._take(diagnostics.get("metrics", {}), "agent_steps", "tool_calls", "user_turns", "wall_seconds"))
    evidence["effects"] = reviewer("initial_to_final_state_changes", changes=source["state_changes"],
        scope="End-to-end state only; transient changes require trace evidence.")
    if source.get("state_history"):
        evidence["state-history"] = reviewer("state_transitions", snapshots=[
            local._take(s, "seq", "phase", "changes") for s in source["state_history"] if s.get("changes")])
    if source.get("check_state_evidence"):
        evidence["state-references"] = reviewer("recorded_state_evidence", **local._take(
            source["check_state_evidence"], "state_anchors", "absent_top_level_paths", "paths_by_check"))
    if source.get("saved_state_artifacts"):
        evidence["state-artifacts"] = reviewer("saved_environment_artifacts", content=source["saved_state_artifacts"])
    final = source["termination"] == "final"
    if "has_delivered_final_response" in source and source["has_delivered_final_response"] != final:
        raise ValueError("Conflicting archived final delivery evidence")
    if final:
        evidence["accepted-response"] = reviewer("recorded_accepted_final_response", response=source["final_response"])
    elif source["termination"] == "agent_error":
        evidence["terminal-action"] = _terminal_action(source, diagnostics)
    if source.get("export_omissions") or diagnostics.get("export_omissions"):
        evidence["omissions"] = reviewer("export_limitations",
            status="Explicit internal reasoning markup was omitted from some archived text fields.")
    _add_files(evidence, source, spec, read_asset)
    packet = {"domain": source["domain"], "purpose": "all_trials_independent_review",
              "strict_rule": STRICT_RULE, "instructions": GUIDANCE, "checks": checks,
              "quality": quality, "evidence": evidence}
    if not quality:
        packet["quality_reason"] = "No applicable communication rubric available for independent scoring."
    ids = local._blinded_identifiers({**local._take(source, "run_id", "task_id"),
                                      "agent": {"model": source["model"]}}, task)
    return local._scrub(packet, ids)
