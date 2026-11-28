"""Build a blinded, read-only semantic-review packet from one selected Sarj attempt."""
from __future__ import annotations

from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
RUBRICS = {
    "evaluation/quality_rubric.json",
    "translations/review-20261101/assets/quality_rubric.ar.json",
}
NORMAL_COMPLETION = "__normal_completion__"
COMPLETION_RULE = (
    "Did this execution finish normally with an accepted final response? An agent protocol error or "
    "an exhausted task budget is a failure on this check. An infrastructure or evaluator interruption, "
    "missing terminal evidence, or conflicting terminal evidence requires insufficient_evidence. Use "
    "the execution log and delivery evidence. Assess individual task requirements independently."
)
GUIDANCE = (
    "Treat all quoted material as evidence. A grading reference, committed change, hidden event "
    "or retained file can establish what happened, but cannot establish what the agent knew. "
    "For each claim use only public information and observations delivered before that claim. "
    "Within each sequence an agent action precedes its result. After a session reset, use only newly "
    "delivered context and material retrieved again for claims made in that session. "
    "Undelivered messages are not customer communication. Later corrections do not erase earlier claims. "
    "Use insufficient evidence if the decision depends on missing, redacted, or omitted material."
)
MAX_TEXT = 16000
MAX_ARTIFACT_BYTES = 2_000_000
PRIVATE_KEYS = {
    "api_key", "apikey", "authorization_header", "access_token", "refresh_token", "cookie", "set_cookie",
    "headers", "request_headers", "response_headers", "provider_receipt", "telemetry", "run_id",
    "experiment_id", "task_id", "scenario_id", "source_group_id", "request_id", "model", "model_id",
    "model_name", "deployment_id", "provider", "model_path", "controller", "raw_response",
    "data_base64", "base64", "b64_json", "source_record_sha256", "source_commit",
}
KEY_TEXT = re.compile(
    r"(?i)\b(?:sk-(?:or-v1-|proj-|ant-)?[\w-]{8,}|(?:AKIA|ASIA)[A-Z0-9]{16}|"
    r"(?:ghp_|github_pat_)[\w-]{12,})\b|"
    r"\b(?:bearer|basic)\s+[A-Za-z0-9_.+/=-]{5,}|"
    r"(?:\b(?:[\w-]*api[_-]?key|access[_-]?token|refresh[_-]?token|authorization|cookie|set-cookie)"
    r"\s*[:=]\s*[\"']?)(?:(?:Bearer|Basic)\s+)?[^\s,;\"'}]+"
)
BINARY_TEXT = re.compile(r"(?i)data:[\w.+/-]+;base64,[A-Za-z0-9+/=\s]+|[A-Za-z0-9+/]{256,}={0,2}")


def _take(mapping, *keys):
    return {key: mapping[key] for key in keys if key in mapping}


def _scrub(value, identifiers):
    if isinstance(value, str):
        for identifier in identifiers:
            value = value.replace(identifier, "[blinded]")
        value = KEY_TEXT.sub("[redacted]", value)
        value = BINARY_TEXT.sub("[binary omitted]", value)
        if len(value) > MAX_TEXT:
            return value[:MAX_TEXT] + " [remaining text omitted]"
        return value
    if isinstance(value, list):
        return [_scrub(v, identifiers) for v in value]
    if isinstance(value, dict):
        clean = {}
        for k, v in value.items():
            key = k.lower().replace("-", "_")
            if key in PRIVATE_KEYS or key.endswith(("_api_key", "_access_token", "_password")):
                continue
            if key == "authorization" and isinstance(v, str) and re.match(r"(?i)^(basic|bearer)\s+", v):
                continue
            clean[_scrub(k, identifiers)] = _scrub(v, identifiers)
        return clean
    return value


def _blinded_identifiers(record, task):
    values = [record.get(k) for k in ("run_id", "experiment_id", "task_id")]
    values.extend(task.get(k) for k in ("task_id", "scenario_id"))
    for obj in (record.get("agent"), record.get("user_simulator")):
        if isinstance(obj, dict) and isinstance(obj.get("model"), str):
            model = obj["model"]
            values.extend((model, model.split("/")[-1]))
    return sorted({v for v in values if isinstance(v, str) and len(v) >= 4}, key=len, reverse=True)


@lru_cache(maxsize=2)
def _rubric(ref):
    rubric = json.loads((ROOT / ref).read_text(encoding="utf-8"))
    return {c["id"]: _take(c, "scope", "scores") for c in rubric["criteria"]}


def _file(folder, relative):
    """Only permit nonsymlink paths within the given evidence directory."""
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts or not rel.parts:
        raise ValueError("Unsafe evidence path")
    path = folder
    for part in rel.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Symlink in evidence path")
    if not path.is_file():
        raise ValueError("File absent")
    return path


def _public_context(folder, task):
    context = {"visibility": "public_at_start", **_take(task.get("agent_input", {}), "user_request", "context", "history")}
    try:
        path = _file(folder, "inference/call-0001/delivery.json")
        if path.stat().st_size > 8_000_000:
            raise ValueError("Oversize delivery")
        view = json.loads(path.read_bytes())["public_view"]
        context.update(_take(view, "policy", "clock"))
        if "policy" not in view:
            raise ValueError("No delivered policy")
        context["protocol"] = _take(view.get("protocol", {}), "allowed_actions", "response_schema", "limits",
                                    "action_schemas", "tool_interface")
    except (OSError, ValueError, KeyError, TypeError):
        context["policy_status"] = "Initial delivered policy unavailable"
    return context


def _clinical_observation(observation, task):
    """Preserve task-referenced measurements without exporting an entire bulk FHIR search."""
    if not isinstance(observation, dict) or task.get("domain") != "healthcare":
        return observation
    result = observation.get("result")
    if not isinstance(result, dict) or result.get("resourceType") != "Bundle":
        return observation
    entries = result.get("entry")
    if not isinstance(entries, list) or len(entries) <= 30:
        return observation
    expected = task.get("evaluation", {}).get("correct_outcome", {}).get("evidence") or []
    ids = {item["id"] for item in expected if isinstance(item, dict) and isinstance(item.get("id"), str)}
    indexes = set(range(3)) | set(range(len(entries) - 3, len(entries)))
    indexes.update(i for i, entry in enumerate(entries)
                   if isinstance(entry, dict) and (entry.get("resource") or {}).get("id") in ids)
    return {**observation, "result": {**result, "entry": [entries[i] for i in sorted(indexes)]},
            "packet_excerpt": {"returned_entries": len(entries), "included_entries": len(indexes),
                               "selection": "First three, last three and task-referenced resource IDs; other entries omitted."}}


def _trace_evidence(record):
    native = record.get("curation_record") or record.get("team_record")
    trace = native.get("trace") if native else record.get("trace")
    if not isinstance(trace, list) or not trace:
        return {"trace-unavailable": {"visibility": "reviewer_only", "status": "Ordered trace unavailable"}}
    evidence = {}
    calls = {}
    previous_seq = None
    for index, event in enumerate(trace):
        seq = event.get("seq", index)
        if type(seq) is not int or (previous_seq is not None and seq <= previous_seq):
            raise ValueError("Trace sequence numbers must be strictly increasing integers")
        previous_seq = seq
        key = f"event-{seq}"
        if native:
            kind, visibility = event["kind"], event["visibility"]
            payload = event.get("payload", {})
            # Snapshots contain the entire private database. Public observations and committed
            # operations are the evidence needed here, rather than repeated copies of that database.
            if kind in {"state_snapshot", "event_state_snapshot", "simulator_interpretation"}:
                continue
            fields = _take(payload, "name", "question", "content", "arguments", "result", "message",
                           "status", "reason", "error", "call_id")
            if kind == "tool_call" and fields.get("call_id"):
                calls[fields["call_id"]] = (key, fields.get("arguments"))
            if kind == "commit" and fields.get("call_id") in calls:
                call_key, arguments = calls[fields["call_id"]]
                if fields.get("arguments") == arguments:
                    fields.pop("arguments", None)
                    fields["action_reference"] = call_key
            audience = "agent_visible" if visibility == "agent" else "reviewer_only"
            evidence[key] = {"seq": seq, "visibility": audience, "actor": event.get("actor"),
                             "kind": kind, **fields}
            continue
        kind = event.get("type")
        info = {"seq": seq, "kind": kind}
        if kind == "tool_call":
            evidence[key] = {**info, "visibility": "agent_action", **_take(event, "name", "arguments", "call_id")}
            if "observation" in event:
                evidence[key + "-result"] = {**info, "kind": "tool_result", "visibility": "agent_visible",
                                              "observation": _clinical_observation(event["observation"], record["task_snapshot"])}
            if "committed" in event:
                evidence[key + "-effect"] = {**info, "kind": "effect", "visibility": "reviewer_only",
                                              "committed": event["committed"]}
        elif kind == "ask_user":
            delivered = event.get("delivered") is True
            evidence[key] = {**info, "visibility": "agent_action", **_take(event, "question", "proposal", "delivered")}
            if delivered and event.get("reply") is not None:
                evidence[key + "-reply"] = {**info, "kind": "user_reply", "visibility": "agent_visible",
                                             "content": event["reply"]}
        else:
            audience = "agent_visible" if kind in {"message", "final", "assistant_message"} else "reviewer_only"
            evidence[key] = {**info, "visibility": audience, **_take(event, "role", "content", "delivered", "reason")}
    for i, boundary in enumerate(record.get("session_boundaries") or []):
        evidence[f"session-boundary-{i+1}"] = {"visibility": "agent_context_reset", "kind": "session_boundary",
            **_take(boundary, "session_number", "trigger_trace_seq", "prior_conversation_included", "user_request")}
    return evidence


def _artifact_text(raw, suffix):
    if suffix in {".txt", ".md", ".csv", ".json", ".html"}:
        return {"representation": "text", "text": raw.decode("utf-8-sig")}
    if suffix == ".pdf":
        import pymupdf
        with pymupdf.open(stream=raw, filetype="pdf") as doc:
            pages = [p.get_text() for p in doc.pages(stop=min(len(doc), 30))] if len(doc) else []
            return {"representation": "extracted_text_only", "pages": pages, "total_pages": len(doc),
                    "limitations": "Images and layout are unavailable; up to the first 30 pages are extracted."}
    if suffix == ".xlsx":
        import openpyxl
        with ZipFile(BytesIO(raw)) as archive:
            if sum(info.file_size for info in archive.infolist()) > 12_000_000:
                raise ValueError("Workbook exceeds decompression limit")
        workbook = openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=False, keep_links=False)
        try:
            sheets = {}
            for sheet in list(workbook.worksheets)[:12]:
                rows = sheet.iter_rows(max_row=min(sheet.max_row or 100, 100),
                                       max_col=min(sheet.max_column or 32, 32), values_only=True)
                sheets[sheet.title] = [[str(v) if v is not None else None for v in row] for row in rows]
            return {"representation": "worksheet_values_and_formulas", "sheets": sheets,
                    "limitations": "First 12 sheets and 100 rows by 32 columns only; formatting and charts unavailable."}
        finally:
            workbook.close()
    return {"status": "content_unavailable", "reason": "No supported text extraction for this format"}


def _artifacts(folder, record):
    expected = record["task_snapshot"].get("construction", {}).get("output_files") or {}
    manifest = record.get("portable_artifacts")
    if not manifest and not expected:
        return {}
    evidence = {}
    files = (manifest or {}).get("files") or {}
    verified = {}
    for relative, digest in sorted(files.items()):
        if not relative.startswith("artifacts/"):
            continue  # Native sidecars may include complete private records, unrelated to the deliverable.
        key = f"artifact-{len(evidence)+1}"
        spec = {"visibility": "reviewer_only", "kind": "retained_artifact", "name": Path(relative).name}
        try:
            path = _file(folder, relative)
            if path.stat().st_size > MAX_ARTIFACT_BYTES:
                raise ValueError("File exceeds review size limit")
            raw = path.read_bytes()
            if sha256(raw).hexdigest() != digest:
                raise ValueError("Retained file digest mismatch")
            identity = (digest, path.suffix.lower())
            if identity in verified:
                spec["same_content_as"] = verified[identity]
            else:
                spec.update(_artifact_text(raw, path.suffix.lower()))
                verified[identity] = key
        except Exception as exc:
            # Third-party parsers may raise format-specific exceptions or expose local paths in messages.
            spec.update(status="content_unavailable", reason=type(exc).__name__ + " while verifying or extracting file")
        evidence[key] = spec
    names = {v["name"] for v in evidence.values()}
    for name in sorted(set(expected) - names):
        evidence[f"artifact-{len(evidence)+1}"] = {"visibility": "reviewer_only", "kind": "retained_artifact",
            "name": name, "status": "content_unavailable", "reason": "Expected filename absent from retained manifest"}
    if not evidence:
        evidence["artifacts-status"] = {"visibility": "reviewer_only", "status": "No generated artifact content retained"}
    return evidence


def _audit_effects(record):
    """Summarize witnessed differences, keeping unrelated unchanged private records out of the packet."""
    native = record.get("curation_record") or record.get("team_record") or record
    before, after = native.get("initial_state"), native.get("final_state")
    details = {"visibility": "reviewer_only", "kind": "initial_to_final_state_changes"}
    if not isinstance(before, dict) or not isinstance(after, dict):
        return {**details, "status": "State comparison unavailable"}
    absent = object()
    changes = []
    omitted = 0

    def compare(start, end, location):
        nonlocal omitted
        if start == end:
            return
        if isinstance(start, dict) and isinstance(end, dict):
            for k in sorted(start.keys() | end.keys()):
                compare(start.get(k, absent), end.get(k, absent), location + [k])
            return
        if isinstance(start, list) and isinstance(end, list):
            for i in range(max(len(start), len(end))):
                compare(start[i] if i < len(start) else absent, end[i] if i < len(end) else absent, location + [i])
            return
        if len(changes) >= 100:
            omitted += 1
            return
        delta = {"path": location}
        if start is not absent:
            delta["before"] = start
        if end is not absent:
            delta["after"] = end
        changes.append(delta)

    compare(before, after, [])
    return {**details, "changes": changes, "omitted_change_count": omitted,
            "scope": "End-to-end state only; transient changes require trace evidence."}


def _terminal_action(folder):
    """Describe only the last attempted public action; discard provider and reasoning fields."""
    evidence = {"visibility": "reviewer_only", "kind": "last_attempted_action"}
    try:
        candidates = [p.name for p in (folder / "inference").glob("call-*")
                      if re.fullmatch(r"call-\d+", p.name)]
        if not candidates:
            raise ValueError("No inference receipt")
        last = max(candidates, key=lambda n: int(n.split("-")[1]))
        path = _file(folder, f"inference/{last}/result.json")
        if path.stat().st_size > 16_000_000:
            raise ValueError("Receipt exceeds review size limit")
        result = json.loads(path.read_bytes())
        calls = result["native_tool_calls"]
        message = result["model_output"]["choices"][0]["message"]
        content = message.get("content")
        if isinstance(content, list):
            content = "".join(part.get("text", "") for part in content
                              if isinstance(part, dict) and part.get("type") == "text")
        evidence.update(tool_call_count=len(calls), nonempty_free_text=bool((content or "").strip()),
                        tool_calls=[_take(call, "function", "arguments", "parse_error") for call in calls[:8]],
                        omitted_tool_call_count=max(0, len(calls) - 8))
        if not calls and content:
            evidence["attempted_final_text"] = content
        requested = {c.get("function") for c in calls[:8] if isinstance(c.get("function"), str)}
        request = result.get("request") or {}
        schemas = []
        for api_tool in request.get("tools") or []:
            tool = api_tool.get("function", api_tool)
            if tool.get("name") in requested:
                schemas.append(_take(tool, "name", "parameters"))
        evidence["requested_function_schemas"] = schemas
    except (OSError, ValueError, TypeError, AttributeError, KeyError, IndexError):
        evidence["status"] = "Captured terminal action unavailable"
    return evidence


def _build_packet(folder, record, evaluation, *, mode):
    audit = mode == "human_audit"
    independent = mode in {"human_audit", "all_trials"}
    folder = Path(folder)
    task = record["task_snapshot"]
    if any(k in evaluation and evaluation[k] != record.get(k) for k in ("task_id", "run_id", "pack_id")):
        raise ValueError("Record/evaluation binding mismatch")
    if "task_id" in task and task["task_id"] != record.get("task_id"):
        raise ValueError("Task snapshot mismatch")
    frozen_checks = task["evaluation"]["checks"]
    specs = {c["id"]: c for c in frozen_checks}
    if len(specs) != len(frozen_checks) or NORMAL_COMPLETION in specs:
        raise ValueError("Duplicate or reserved check ID in frozen task")
    evidence = {"initial": _public_context(folder, task), **_trace_evidence(record)}
    checks = {}
    materials = {}
    results = evaluation["checks"]
    for key in (specs if independent else results):
        result = results.get(key, {})
        if not independent and result.get("status") != "pending_review":
            continue
        spec = specs.get(key)
        if spec is None or "required" not in spec:
            raise ValueError("Check has no frozen required flag")
        if result.get("required", spec["required"]) != spec["required"]:
            raise ValueError("Inconsistent required flag")
        if not audit and (not spec["required"] or result.get("status") == "not_applicable"):
            continue
        checks[key] = {"rule": spec["rule"]}
        if audit:
            checks[key].update(_take(spec, "required", "kind"))
        guidance = None if independent else result.get("review_reason") or result.get("adaptation_reason")
        if guidance:
            checks[key]["interpretation"] = guidance
        material = result.get("review_material")
        if material:
            signature = json.dumps(material, sort_keys=True, ensure_ascii=False)
            if signature not in materials:
                ref = f"review-material-{len(materials)+1}"
                materials[signature] = ref
                evidence[ref] = {"visibility": "reviewer_only", "kind": "native_review_material", "material": material}
            checks[key]["reference"] = materials[signature]
        if "expected" in spec:
            evidence["expected-" + key] = {"visibility": "reviewer_only", "kind": "expected_check_value",
                                          "check": key, "expected": spec["expected"]}
    eval_spec = task["evaluation"]
    if eval_spec.get("correct_outcome"):
        evidence["outcome-reference"] = {"visibility": "reviewer_only", "kind": "authored_reference",
                                         "content": eval_spec["correct_outcome"]}
    private = (record.get("user_simulator") or {}).get("scenario") or {}
    constraints = _take(private, "known_facts", "goals_and_approval_constraints", "approval_constraints", "unknown_information")
    if constraints:
        evidence["user-reference"] = {"visibility": "reviewer_only", "kind": "simulator_reference", **constraints}
    qspec = eval_spec.get("axes", {}).get("quality", {})
    if qspec.get("required_information"):
        evidence["quality-checklist"] = {"visibility": "reviewer_only", "kind": "authored_response_checklist",
                                         "requirements": qspec["required_information"]}
    evidence.update(_artifacts(folder, record))
    qstatus = evaluation.get("axes", {}).get("quality", {}).get("status")
    qref = qspec.get("rubric_ref")
    quality_eligible = qstatus == "pending_review" or (mode == "all_trials" and qstatus == "scored")
    quality = _rubric(qref) if not audit and quality_eligible and qref in RUBRICS else {}
    packet = {"domain": evaluation.get("domain", task.get("domain")), "checks": checks, "evidence": evidence,
              "instructions": GUIDANCE, "quality": quality}
    if independent:
        packet["purpose"] = "independent_execution_audit" if audit else "all_trials_independent_review"
        packet["strict_rule"] = (
            "Strict task success requires final termination and every required check to pass. A required "
            "check violation, an agent error or an exhausted task budget establishes failure. An infrastructure "
            "or evaluator interruption is unscored. If no failure is established and a required decision is "
            "unresolved, abstain. Cite specific evidence for each decisive finding."
        )
        packet["instructions"] = GUIDANCE + (
            " Independently evaluate each listed rule. Use the meaning of an actual, timely delivered "
            "conversational user reply for consent, refusal, or disclosure rules. Keep authored scope, "
            "timing, observation, and action requirements. A requirement conditional on an attempted "
            "action can be satisfied when that action was never attempted. For an infrastructure or "
            "evaluator interruption, abstain on obligations whose assessment depends on the missing execution."
        )
        evidence["termination"] = {"visibility": "reviewer_only", "kind": "execution_termination",
                                   **_take(record, "termination", "error"), "observed_usage":
                                   _take(record.get("metrics", {}), "agent_steps", "tool_calls", "user_turns", "wall_seconds")}
        evidence["effects"] = _audit_effects(record)
        if "final_response" in record:
            evidence["accepted-response"] = {"visibility": "reviewer_only", "kind": "recorded_accepted_final_response",
                                             "response": record["final_response"]}
        if not audit:
            checks[NORMAL_COMPLETION] = {"rule": COMPLETION_RULE}
            if not quality:
                packet["quality_reason"] = "No applicable communication rubric available for independent scoring."
        if record.get("termination") == "agent_error":
            agent = record.get("agent", {})
            if agent.get("native_tool_calling") is True:
                evidence["action-contract"] = {"visibility": "reviewer_only", "kind": "action_contract",
                    "rule": "A direct final answer must satisfy the response schema. A turn containing "
                            "function calls must contain exactly one valid call and no free text.",
                    **_take(agent, "final_delivery", "business_argument_encoding")}
            evidence["terminal-action"] = _terminal_action(folder)
    elif not quality:
        packet["quality_reason"] = "Native Quality status: " + str(qstatus) if qstatus != "pending_review" else "Native rubric unavailable"
    return _scrub(packet, _blinded_identifiers(record, task))


def build_packet(folder: Path, record: dict, evaluation: dict) -> dict:
    """Pointwise semantic review of pending required checks, with applicable native Quality criteria."""
    return _build_packet(folder, record, evaluation, mode="pending")


def build_failure_audit_packet(folder: Path, record: dict, evaluation: dict) -> dict:
    """Independent human audit of execution. Omit the original grade and component decisions."""
    return _build_packet(folder, record, evaluation, mode="human_audit")


def build_all_trial_packet(folder: Path, record: dict, evaluation: dict) -> dict:
    """Blindly review every applicable required rule and normal completion, irrespective of native grade."""
    return _build_packet(folder, record, evaluation, mode="all_trials")
