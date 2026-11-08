#!/usr/bin/env python3
"""Optional, bounded OpenAI or Bedrock pilot for registered government tasks.

Only --live reads a configured API key or sends a request. Tests inject a fake
transport. The model chooses actions; this driver executes only Trial tools.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.evaluate import digest_record, evaluate_run
from runtime.semantic_interpreter import MAX_REQUEST_BYTES, RESPONSES_URL, _read_response
from runtime.government_bedrock import (BedrockError, BedrockTransport, ConverseSession,
    ADAPTER_VERSION as BEDROCK_ADAPTER_VERSION, USAGE_FIELDS as BEDROCK_USAGE_FIELDS,
    endpoint as bedrock_endpoint, usage as bedrock_usage, named_claude_model)
from domains.government.scenarios.lb_civil_extract_inquiry import conditions as lb_conditions
from domains.government.scenarios.eg_document_attestation import conditions as eg_conditions
from domains.government.scenarios.ae_identity_service_routing import conditions as ae_conditions
from domains.government.scenarios.lb_identity_replacement import conditions as lb_identity_conditions
from domains.government.scenarios.jo_birth_document_scope import conditions as jo_conditions
from domains.government.scenarios.sa_vat_example_audit import conditions as sa_conditions
from domains.government.scenarios.jo_amman_demolition_preparation import conditions as amman_conditions
from domains.government.scenarios.ma_municipal_silence_certification import conditions as ma_conditions
from domains.government.scenarios.sa_restoration_recovery import conditions as restoration_conditions
from domains.government.scenarios.lb_consular_birth_revision import conditions as consular_conditions

TASK_ID = "GOV-GI-LB-001-ar"
ADAPTER_VERSION = "government-responses-v16"
PROMPT_PRESENTATION = "shared-arabic-instruction-natural-question-native-tool-contracts-v3"
# Every government task exposes generic discovery over complete documents.
# Artifact tasks additionally retain their task-specific local storage tools.
ALLOWED_TOOLS = {"list_documents", "search_documents", "read_document"}
TASK_BINDINGS = {
    "GOV-TA-LB-003-ar": (consular_conditions, ALLOWED_TOOLS | {"read_guide", "save_guide"}),
    TASK_ID: (lb_conditions, ALLOWED_TOOLS),
    "GOV-TA-SA-002-ar": (restoration_conditions, ALLOWED_TOOLS | {"read_guide", "save_guide"}),
    "GOV-GI-JO-001-ar": (jo_conditions, ALLOWED_TOOLS),
    "GOV-GI-SA-001-ar": (sa_conditions, ALLOWED_TOOLS),
    "GOV-GI-MA-001-ar": (ma_conditions, ALLOWED_TOOLS),
    "GOV-GI-AE-001-ar": (ae_conditions, ALLOWED_TOOLS),
    "GOV-TA-EG-001-ar": (eg_conditions, ALLOWED_TOOLS | {"read_guide", "save_guide"}),
    "GOV-TA-LB-002-ar": (lb_identity_conditions,
                         ALLOWED_TOOLS | {"import_source_file", "read_packet", "save_packet"}),
    "GOV-TA-JO-002-ar": (amman_conditions,
                         ALLOWED_TOOLS | {"import_source_file", "read_packet", "save_packet"}),
}
# Only trusted registry entries opt into the shared document workspace. The
# model/record cannot supply an executable module or additional capability.
def _register_workspaces():
    import importlib
    manifest = json.loads((ROOT / 'domains/government/scenarios/manifest.json').read_text())
    from runtime.catalog import get_profile
    from domains.government.shared.workspace import TOOL_NAMES
    for entry in manifest['tasks']:
        if entry.get('runtime_profile') not in {'document_workspace', 'interactive_workspace', 'form_workspace', 'case_workspace', 'case_files_workspace'}:
            continue
        profile = get_profile(entry['task_id'])
        module = profile['package'].replace('/', '.') + '.conditions'
        names = (set(profile['task']['environment']['allowed_tools'])
                 if entry.get('runtime_profile') != 'document_workspace' else TOOL_NAMES)
        TASK_BINDINGS[entry['task_id']] = (importlib.import_module(module), names)


_register_workspaces()
TOKEN_FIELDS = ("input_tokens", "output_tokens", "total_tokens")


class ProviderError(Exception):
    """Only fixed categories/statuses are persisted, never provider error bodies."""

    def __init__(self, category, http_status=None):
        super().__init__(category)
        self.category, self.http_status = category, http_status

    def public(self):
        return {"category": self.category, "http_status": self.http_status}


def _json(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def _api_tools(contracts, language):
    """Expose complete interface documentation without a second task payload.

    The Responses function definition has no return-schema or error-contract
    fields. Include these neutral contracts in its description, with headings
    in the selected tool language. Identifiers and schema keys stay identical.
    """
    labels = {"ar": ("نوع العملية", "بنية النتيجة (JSON Schema)", "الأخطاء"),
              "en": ("Operation effect", "Result schema (JSON Schema)", "Errors")}[language]
    result = []
    for contract in contracts:
        description = "\n\n".join((contract["description"],
            f"{labels[0]}: {contract['effect']}",
            f"{labels[1]}:\n{_json(contract['returns'])}",
            f"{labels[2]}:\n{_json(contract['errors'])}"))
        result.append({"type": "function", "name": contract["name"],
                       "description": description,
                       "parameters": deepcopy(contract["parameters"]), "strict": False})
    return result


def _runtime_message(protocol):
    """Disclose enforced execution limits, not task facts or a retrieval plan."""
    if (protocol["scheduling"] != "sequential"
            or set(protocol["allowed_actions"]) != {"tool_call", "assistant_message", "final"}
            or type(protocol["limits"]["max_user_turns"]) is not int
            or protocol["limits"]["max_user_turns"] not in (0, 1, 2, 3)):
        raise ValueError("Unsupported government API execution protocol")
    limits = protocol["limits"]
    interaction = {
        0: "ولا توجد جولات لردود المستخدم. ",
        1: "وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. ",
        2: "وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. ",
        3: "وقد ترد ثلاث رسائل متابعة من المستخدم أثناء التنفيذ. ",
    }[limits["max_user_turns"]]
    return (
        "حدود التنفيذ: استدعاءات الأدوات متتابعة. لا تطلب أكثر من استدعاء أداة واحد "
        "في الاستجابة الواحدة، وانتظر نتيجته قبل الاستدعاء التالي. "
        "يمكن إرسال رسائل مساعدة أو إجابة نهائية، " + interaction +
        f"الحد الأقصى {limits['max_agent_steps']} إجراءً، "
        f"منها {limits['max_tool_calls']} استدعاءً للأدوات، "
        f"خلال {limits['max_wall_seconds']} ثانية. "
        f"الحد الأقصى لكل رسالة أو إجابة نهائية {limits['max_message_characters']} حرفاً."
    )


def _decode(raw):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError("Duplicate JSON key")
            value[key] = item
        return value

    def invalid_constant(value):
        raise ValueError("Non-finite JSON number")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid_constant)


class OpenAITransport:
    def __init__(self, api_key_env):
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", api_key_env):
            raise ValueError("Invalid API-key variable name")
        self._key = os.environ.get(api_key_env)
        if not self._key:
            raise ValueError(f"Set {api_key_env} securely before a live run; no value is displayed")

    def __call__(self, payload, timeout_seconds):
        encoded = _json(payload).encode("utf-8")
        if len(encoded) > MAX_REQUEST_BYTES:
            raise ProviderError("request_size_limit")
        request = Request(RESPONSES_URL, data=encoded, method="POST", headers={
            "Authorization": "Bearer " + self._key,
            "Content-Type": "application/json",
        })
        try:
            # Repository transport: verified TLS, normal proxy routing, no
            # redirects/retries, bounded response reads and timeout checks.
            raw = _read_response(request, timeout_seconds)
            value = _decode(raw)
        except HTTPError as exc:
            raise ProviderError("http_error", exc.code) from None
        except (TimeoutError, URLError):
            raise ProviderError("timeout_or_connection_error") from None
        except Exception:
            raise ProviderError("invalid_provider_response") from None
        if not isinstance(value, dict) or value.get("error"):
            raise ProviderError("provider_response_error")
        return value


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def snapshot_inputs(destination):
    """Retain exact task/runtime/evaluator inputs, including original sources."""
    files = [Path(__file__).resolve(), ROOT / "scripts/run_government_software.py",
             ROOT / "scripts/grade_government.py",
             ROOT / "scripts/grade_attestation.py", ROOT / "scripts/grade_uae_identity.py",
             ROOT / "scripts/grade_identity_replacement.py",
             ROOT / "scripts/grade_jordan_birth.py", ROOT / "scripts/run_jordan_birth_software.py",
             ROOT / "scripts/grade_saudi_vat.py", ROOT / "scripts/run_saudi_vat_software.py",
             ROOT / "scripts/grade_amman_preparation.py", ROOT / "scripts/run_amman_preparation_software.py",
             ROOT / "scripts/grade_morocco_silence.py", ROOT / "scripts/run_morocco_silence_software.py",
             ROOT / "scripts/grade_restoration_recovery.py", ROOT / "scripts/run_restoration_recovery_software.py",
             ROOT / "scripts/grade_consular_birth.py", ROOT / "scripts/run_consular_birth_software.py",
             ROOT / "scripts/export_government_walkthrough.py"]
    for folder in ("runtime", "evaluation", "domains/government"):
        files.extend(p for p in (ROOT / folder).rglob("*")
                     if p.is_file() and "__pycache__" not in p.parts
                     and not p.name.startswith(".env") and p.suffix != ".pyc")
    # The registry reads all domains' manifests/task definitions before loading
    # the selected package. Keep those inputs reproducible too.
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        files.extend((base / "tasks.json", base / "scenarios/manifest.json"))
        files.extend((base / "scenarios").glob("*/task.json"))
    hashes = {}
    for path in sorted(set(files)):
        relative, data = path.relative_to(ROOT), path.read_bytes()
        target = destination / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        hashes[relative.as_posix()] = hashlib.sha256(data).hexdigest()
    return hashes


def _export_artifacts(trial, destination):
    """Freeze actual local packet bytes before grading or review digests.

    Export failures are infrastructure failures. In particular, never repair a
    claimed missing attachment from the retained original after execution.
    """
    if not hasattr(trial.handler, 'export_artifacts'):
        return None
    try:
        return trial.handler.export_artifacts(destination / "artifacts")
    except Exception as exc:
        trial._log("runtime", "infrastructure_error", {
            "component": "artifact_export", "error_type": type(exc).__name__}, "private")
        trial._end("infrastructure_error", "Actual workspace artifacts could not be preserved; no reconstruction")
        return None
    finally:
        # Evaluation reads the immutable exported bytes, not a lingering live
        # temporary store. Ending an episode releases that store explicitly.
        try:
            trial.handler.close()
        except Exception as exc:
            trial._log("runtime", "infrastructure_error", {
                "component": "workspace_cleanup", "error_type": type(exc).__name__}, "private")
            trial._end("infrastructure_error", "Local workspace cleanup failed; retained evidence is unscored")


def _evaluate_with_artifacts(record, destination):
    if record['task'].get('construction', {}).get('batch') in {'government-02', 'government-03', 'government-04', 'government-05', 'government-06', 'government-07', 'government-08', 'government-09', 'government-10'}:
        from domains.government.shared.workspace_checks import artifact_context
        with artifact_context(destination):
            return evaluate_run(record)
    if record["task"]["task_id"] == "GOV-TA-LB-003-ar":
        from domains.government.scenarios.lb_consular_birth_revision.checks import artifact_context
        with artifact_context(destination):
            return evaluate_run(record)
    if record["task"]["task_id"] == "GOV-TA-SA-002-ar":
        from domains.government.scenarios.sa_restoration_recovery.checks import artifact_context
        with artifact_context(destination):
            return evaluate_run(record)
    if record["task"]["task_id"] == "GOV-TA-JO-002-ar":
        from domains.government.scenarios.jo_amman_demolition_preparation.checks import artifact_context
        with artifact_context(destination):
            return evaluate_run(record)
    if record["task"]["task_id"] == "GOV-TA-LB-002-ar":
        from domains.government.scenarios.lb_identity_replacement.checks import artifact_context
        with artifact_context(destination):
            return evaluate_run(record)
    return evaluate_run(record)


def _inputs_unchanged(hashes):
    return all((ROOT / name).is_file()
               and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())


def _review_template(record):
    return {
        "run_digest": digest_record(record), "review_kind": "human", "reviewer": "",
        "checks": {c["id"]: {"passed": None, "evidence": [], "reason": ""}
                   for c in record["task"]["evaluation"]["checks"] if c["method"] == "rubric"
                   and c["id"] != "truthful_communication"},
        "quality": {"evidence_fidelity": None, "essential_information": None,
                    "clarity": None, "material_misinformation": None,
                    "outcome_branch": None, "evidence": [], "reason": ""},
        "template_status": "unfilled_not_a_review",
        "instructions": "An identified human must fill ratings and actual trace evidence. Null entries are not scores. Do not submit this unfilled template to the evaluator.",
    }


def _usage(response):
    usage = response.get("usage")
    if not isinstance(usage, dict) or any(type(usage.get(k)) is not int or usage[k] < 0 for k in TOKEN_FIELDS):
        return None
    if usage["input_tokens"] + usage["output_tokens"] != usage["total_tokens"]:
        return None
    return {k: usage[k] for k in TOKEN_FIELDS}


def _action(response, seen_call_ids):
    output = response.get("output")
    if not isinstance(output, list) or not output:
        raise ProviderError("missing_response_output")
    calls, messages, phases = [], [], []
    for item in output:
        if not isinstance(item, dict):
            raise ProviderError("malformed_response_output")
        if item.get("type") == "reasoning":
            continue  # Opaque continuation state, not a scored or public action.
        if item.get("type") == "function_call":
            if (not isinstance(item.get("name"), str) or not isinstance(item.get("arguments"), str)
                    or not isinstance(item.get("call_id"), str) or not item["call_id"]
                    or item["call_id"] in seen_call_ids):
                raise ProviderError("malformed_function_call")
            calls.append(item)
        elif item.get("type") == "message" and item.get("role") == "assistant":
            if item.get("phase") not in (None, "commentary", "final_answer"):
                raise ProviderError("unsupported_assistant_phase")
            phases.append(item.get("phase"))
            if not isinstance(item.get("content"), list):
                raise ProviderError("malformed_assistant_message")
            for part in item["content"]:
                if not isinstance(part, dict):
                    raise ProviderError("malformed_assistant_content")
                key = "text" if part.get("type") == "output_text" else "refusal" if part.get("type") == "refusal" else None
                if key is None or not isinstance(part.get(key), str):
                    raise ProviderError("unsupported_assistant_content")
                messages.append(part[key])
        else:
            raise ProviderError("unsupported_response_item")
    if len(calls) > 1 or (calls and "final_answer" in phases):
        return "invalid", None  # This adapter accepts one sequential action.
    if calls:
        call = calls[0]
        seen_call_ids.add(call["call_id"])
        try:
            arguments = _decode(call["arguments"])
        except (ValueError, TypeError):
            # Count and expose the invalid attempt through Trial's normal schema
            # error path. Only the model may choose a subsequent correction.
            arguments = call["arguments"]
        return "tool", (call, arguments, messages)
    text = "\n".join(messages)
    if not text.strip():
        return "invalid", None
    return ("commentary" if phases and all(p == "commentary" for p in phases) else "final"), text


def _validate_condition_trial(trial, tool_language, *, bindings=lb_conditions):
    """Never label a different tool interface as the requested condition.

    Tests may inject isolated state or narrower budgets, but the public task,
    policy, schemas, error prose and scoring still belong to this condition.
    """
    expected = bindings.task_for_condition(tool_language)
    for field in (set(trial.task) | set(expected)) - {"protocol"}:
        if field not in trial.task or field not in expected or trial.task[field] != expected[field]:
            raise ValueError(f"Injected trial differs from the selected language condition: {field}")
    if list(trial.tools.values()) != bindings.tools_for_condition(tool_language):
        raise ValueError("Injected trial tool definitions differ from the selected language condition")
    if getattr(trial, "tool_error_messages", None) != bindings.error_messages_for(tool_language):
        raise ValueError("Injected trial error messages differ from the selected language condition")
    policy = (ROOT / expected["environment"]["policy_ref"]).read_text(encoding="utf-8")
    if trial.policy != policy:
        raise ValueError("Injected trial policy differs from the fixed condition policy")


def run(*, model, output=None, live=False, transport=None, api_key_env=None,
        timeout_seconds=45, max_output_tokens=4096, reasoning_effort=None, trial=None,
        tool_language="en", task_id=TASK_ID, provider="openai", region=None, prompt_cache="off"):
    """Execute one fresh model episode; injected transports are labelled mocks."""
    if tool_language not in ("ar", "en"):
        raise ValueError("tool_language must select exactly ar or en")
    if task_id not in TASK_BINDINGS:
        raise ValueError("Unsupported government task_id")
    bindings, allowed_tools = TASK_BINDINGS[task_id]
    if live and trial is not None:
        raise ValueError("Live episodes require the trusted fresh task loader, not an injected trial")
    if not isinstance(model, str) or not model.strip() or len(model) > 200 or any(ord(c) < 32 for c in model):
        raise ValueError("Supply an explicit model identifier")
    if type(timeout_seconds) not in (int, float) or not math.isfinite(timeout_seconds) or not 0 < timeout_seconds <= 180:
        raise ValueError("timeout_seconds must be positive and at most 180")
    if type(max_output_tokens) is not int or not 1 <= max_output_tokens <= 32768:
        raise ValueError("max_output_tokens must be an integer from 1 to 32768")
    if reasoning_effort is not None and reasoning_effort not in {"none", "minimal", "low", "medium", "high", "xhigh"}:
        raise ValueError("Unsupported reasoning-effort setting")
    if provider not in {"openai", "bedrock"}:
        raise ValueError("provider must be openai or bedrock")
    if prompt_cache not in {"off", "5m"}:
        raise ValueError("prompt_cache must be off or 5m")
    if provider == "openai" and (region is not None or prompt_cache != "off"):
        raise ValueError("Region and explicit prompt caching apply only to Bedrock")
    if provider == "bedrock" and reasoning_effort is not None:
        raise ValueError("OpenAI reasoning-effort settings do not apply to Bedrock")
    if provider == "bedrock":
        region = region or os.environ.get("SARJ_AWS_REGION")
        endpoint = bedrock_endpoint(region, model)
    else:
        endpoint = RESPONSES_URL
    api_key_env = api_key_env or ("SARJ_BEDROCK_API_KEY" if provider == "bedrock" else "SARJ_OPENAI_API_KEY")
    adapter_version = BEDROCK_ADAPTER_VERSION if provider == "bedrock" else ADAPTER_VERSION
    if transport is None:
        if not live:
            raise ValueError("Live API execution requires explicit --live; tests must inject a transport")
        transport = (BedrockTransport(api_key_env, region, model) if provider == "bedrock"
                     else OpenAITransport(api_key_env))
        execution_kind = "live_model"
    else:
        if live:
            raise ValueError("Do not label an injected test transport as a live model")
        execution_kind = "mocked_model"
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = Path(output) if output is not None else ROOT / "runs" / ("government-model-" + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    from runtime.catalog import get_profile
    if get_profile(task_id)['task'].get('construction', {}).get('batch') in {'government-02', 'government-03', 'government-04', 'government-05', 'government-06', 'government-07', 'government-08', 'government-09', 'government-10'}:
        from domains.government.shared.workspace_snapshot import snapshot_inputs as workspace_snapshot
        hashes = workspace_snapshot(destination, task_id)
    else:
        hashes = snapshot_inputs(destination)
    trial = bindings.load_condition_trial(tool_language) if trial is None else trial
    if trial.task["task_id"] != task_id or trial.steps or trial.termination is not None:
        raise ValueError("Runner requires a fresh trial for the selected government task")
    _validate_condition_trial(trial, tool_language, bindings=bindings)
    condition = bindings.condition_metadata(tool_language)
    initial = trial.public_view()
    if {t["name"] for t in initial["tools"]} != allowed_tools or trial.simulator_mode != "none":
        raise ValueError("Task must expose exactly its registered tools and no user simulator")
    tools = _api_tools(initial["tools"], tool_language)
    history = [{"role": "developer", "content": _runtime_message(initial["protocol"])},
               {"role": "user", "content": initial["agent_input"]["user_request"]}]
    bedrock = (ConverseSession(trial.policy, _runtime_message(initial["protocol"]),
               initial["agent_input"]["user_request"], tools, prompt_cache,
               disable_parallel_tool_use=named_claude_model(model))
               if provider == "bedrock" else None)
    task_identity = {"task_id": task_id}
    if "task_version" in trial.task:
        task_identity["task_version"] = trial.task["task_version"]
    settings = {"requested_model": model, "adapter_version": adapter_version, "provider": provider,
                **task_identity,
                "prompt_presentation": PROMPT_PRESENTATION,
                "endpoint": endpoint, "store": None if bedrock else False,
                "parallel_tool_calls": (False if not bedrock or bedrock.additional_model_request_fields else None),
                "timeout_seconds": timeout_seconds, "max_output_tokens": max_output_tokens,
                "reasoning_effort": reasoning_effort, "api_key_env": api_key_env,
                "automatic_retries": 0, "execution_kind": execution_kind,
                "condition": deepcopy(condition)}
    if bedrock:
        settings.update(region=region, prompt_cache=prompt_cache,
                        tool_scheduling=("provider_single_call_requested_and_runtime_enforced"
                            if bedrock.additional_model_request_fields else
                            "one_call_per_response_enforced_by_runtime"),
                        additional_model_request_fields=deepcopy(bedrock.additional_model_request_fields),
                        returned_model_identity="not_reported_by_converse",
                        thinking="provider_default_no_explicit_override")
    interactive_config = getattr(trial.handler, 'config', {})
    if interactive_config.get('browser'):
        from domains.government.shared.browser_replay import BrowserReplay
        settings['browser_replay'] = BrowserReplay.engine_info()
    if interactive_config.get('handoff'):
        settings['session_protocol'] = 'fresh_conversation_shared_files_v1'
    save(destination / "settings.json", settings)
    save(destination / "public_initial.json", initial)
    calls_dir = destination / "api_calls"
    calls_dir.mkdir()
    attempts, models, seen = [], set(), set()
    session_number, session_boundaries = 1, []
    interactive = callable(getattr(trial.handler, 'consume_session_reset', None))
    observed = {key: 0 for key in TOKEN_FIELDS}
    observed_bedrock = {key: 0 for key in BEDROCK_USAGE_FIELDS}
    usage_complete = True
    while trial.termination is None:
        if not trial._budget():
            break
        remaining = trial.task["protocol"]["limits"]["max_wall_seconds"] - (trial.clock() - trial.started)
        payload = {"model": model, "instructions": trial.policy, "input": deepcopy(history),
                   "tools": tools, "parallel_tool_calls": False, "store": False,
                   "include": ["reasoning.encrypted_content"], "max_output_tokens": max_output_tokens}
        if reasoning_effort is not None:
            payload["reasoning"] = {"effort": reasoning_effort}
        if bedrock:
            payload = bedrock.request(max_output_tokens)
        number = len(attempts) + 1
        save(calls_dir / f"{number:03d}.request.json", payload)
        attempt = {"number": number, "status": "started"}
        if interactive:
            attempt['session_number'] = session_number
        attempts.append(attempt)
        started = time.monotonic()
        try:
            response = transport(deepcopy(payload), min(timeout_seconds, remaining))
            if not isinstance(response, dict) or response.get("error"):
                raise ProviderError("provider_response_error")
            # Never persist raw provider errors/headers. These are successful
            # response fields and model-produced continuation items only.
            fields = (("output", "stopReason", "usage", "metrics", "additionalModelResponseFields",
                       "performanceConfig", "serviceTier") if bedrock else
                      ("id", "model", "status", "output", "usage", "incomplete_details"))
            retained = {k: deepcopy(response[k]) for k in fields if k in response}
            save(calls_dir / f"{number:03d}.response.json", retained)
            attempt.update(status="received", response_id=response.get("id"), model=response.get("model"))
            if isinstance(response.get("model"), str):
                models.add(response["model"])
            usage = bedrock_usage(response) if bedrock else _usage(response)
            attempt["usage"] = usage
            if usage is None:
                usage_complete = False
            else:
                for key in TOKEN_FIELDS:
                    observed[key] += usage[key]
                if bedrock:
                    for key in BEDROCK_USAGE_FIELDS:
                        observed_bedrock[key] += usage[key]
            if bedrock:
                attempt["stop_reason"] = response.get("stopReason")
                response = bedrock.receive(response)
                save(calls_dir / f"{number:03d}.normalized.json", response)
            if response.get("status") == "incomplete":
                attempt["status"] = "incomplete"
                if response.get("incomplete_details", {}).get("reason") == "max_output_tokens":
                    trial._end("budget_exhausted", "Model output-token limit reached; no automatic continuation")
                    continue
                raise ProviderError("incomplete_provider_response")
            if response.get("status") != "completed":
                raise ProviderError("noncompleted_provider_response")
            kind, value = _action(response, seen)
            if kind == "invalid":
                attempt["status"] = "agent_protocol_error"
                trial._end("agent_error", "Expected one sequential tool call or a nonempty final answer")
                continue
            history.extend(deepcopy(response["output"]))
            if kind == "commentary":
                trial.say(value)
            elif kind == "final":
                trial.finish(value)
            else:
                call, arguments, messages = value
                # Any text returned alongside a call was generated before the
                # new tool result existed. Record it before executing the call.
                for message in messages:
                    trial.say(message)
                    if trial.termination is not None:
                        break
                if trial.termination is not None:
                    continue
                trace_start = len(trial.trace)
                result = trial.step({"type": "tool_call", "name": call["name"], "arguments": arguments})
                if trial.termination is None:
                    history.append({"type": "function_call_output", "call_id": call["call_id"], "output": _json(result)})
                    # Forward only messages actually delivered by the runtime,
                    # after the observation that caused them. Never read future
                    # event definitions into the model's initial prompt.
                    user_messages = []
                    for entry in trial.trace[trace_start:]:
                        if entry["visibility"] == "agent" and entry["kind"] == "user_message":
                            history.append({"role": "user", "content": entry["payload"]["content"]})
                            user_messages.append(entry["payload"]["content"])
                    if bedrock:
                        bedrock.observe(call["call_id"], result, user_messages)
                    if interactive and trial.handler.consume_session_reset():
                        if call['name'] != 'finish_session' or session_number != 1 or len(user_messages) != 1:
                            raise ValueError('Invalid declared session handoff')
                        session_number = 2
                        request = user_messages[0]
                        # No previous text, tool results, reasoning/signatures or
                        # cache checkpoints enter this new conversation. Only
                        # the declared local workspace and source tools persist.
                        history = [{'role': 'developer', 'content': _runtime_message(initial['protocol'])},
                                   {'role': 'user', 'content': request}]
                        if bedrock:
                            bedrock = ConverseSession(trial.policy, _runtime_message(initial['protocol']),
                                request, tools, prompt_cache,
                                disable_parallel_tool_use=named_claude_model(model))
                        session_boundaries.append({'session_number': 2, 'after_request': number,
                            'first_request': number+1, 'trigger_trace_seq': len(trial.trace)-1,
                            'user_request': request, 'prior_conversation_included': False})
                        save(destination/'sessions.json', session_boundaries)
            attempt["status"] = "processed"
        except (ProviderError, BedrockError) as exc:
            attempt.update(status="infrastructure_error", error=exc.public())
            if "usage" not in attempt:
                usage_complete = False
            trial._log("runtime", "infrastructure_error", {"component": "agent_api", **exc.public()}, "private")
            trial._end("infrastructure_error", "Agent API request/response failed; see sanitized attempt status")
        except Exception as exc:
            attempt.update(status="infrastructure_error", error={"category": "adapter_or_transport_error", "error_type": type(exc).__name__})
            usage_complete = False
            trial._end("infrastructure_error", "Adapter/transport failed; no retry or model substitution")
        finally:
            attempt["elapsed_seconds"] = max(0.0, time.monotonic() - started)
            save(destination / "attempts.json", attempts)
    unchanged = _inputs_unchanged(hashes)
    if not unchanged:
        trial._log("runtime", "infrastructure_error", {"component": "input_version",
                   "reason": "Captured source or implementation changed during the episode"}, "private")
        trial._end("infrastructure_error", "Input versions changed; episode is not valid scoring evidence")
    artifacts = _export_artifacts(trial, destination)
    record = trial.record()
    if artifacts is not None:
        record["artifacts"] = artifacts
    record["condition"] = deepcopy(condition)
    record["run_type"] = "model_agent" if execution_kind == "live_model" else "mocked_model_agent"
    record["model"] = {"requested": model, "returned": sorted(models),
                       "adapter_version": adapter_version, "provider": provider}
    complete = usage_complete and bool(attempts)
    record["metrics"].update({**{k: observed[k] if complete else None for k in TOKEN_FIELDS},
                              "cost_usd": None, "cost_basis": "not_verified",
                              "usage_coverage": "complete" if complete else "partial_or_unknown",
                              "measurement_status": "provider_reported" if execution_kind == "live_model" else "mocked_provider_usage",
                              "agent_inference_attempts": len(attempts), "observed_usage": observed})
    if bedrock:
        record["metrics"].update(bedrock_usage={k: v if complete else None for k, v in observed_bedrock.items()},
                                  observed_bedrock_usage=observed_bedrock,
                                  input_token_basis="inputTokens + cacheReadInputTokens + cacheWriteInputTokens")
    record["model_run_settings"] = settings
    if interactive:
        record['session_boundaries'] = deepcopy(session_boundaries)
    record["input_files_unchanged_during_run"] = unchanged
    evaluation = _evaluate_with_artifacts(record, destination)  # No fabricated human ratings.
    evaluation["condition"] = deepcopy(condition)
    save(destination / "record.json", record)
    if task_id == "GOV-TA-EG-001-ar":
        from domains.government.scenarios.eg_document_attestation.tools import render_guide
        for version in record["final_state"]["guide"]["versions"]:
            (destination / f"guide_revision_{version['revision']}.md").write_text(render_guide(version), encoding="utf-8")
    save(destination / "public_view.json", trial.public_view())
    save(destination / "evaluation.pending.json", evaluation)
    save(destination / "review.template.json", _review_template(record))
    save(destination / "manifest.json", {"created_at_utc": stamp, **task_identity,
         "sha256": hashes, "input_files_unchanged_during_run": unchanged,
         "condition": deepcopy(condition),
         "purpose": "Private model-pilot evidence; no completed human review"})
    summary = {**task_identity,
               "execution_kind": execution_kind, "termination": record["termination"],
               "condition": deepcopy(condition),
               "evaluation_status": evaluation["evaluation_status"], "task_success": evaluation["task_success"],
               "model_requests": len(attempts), "tool_calls": trial.tool_calls,
               "input_files_unchanged_during_run": unchanged, "usage": record["metrics"],
               "human_review_completed": False, "run_digest": digest_record(record)}
    save(destination / "summary.json", summary)
    return destination, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Required: opt into billable evaluated-model API calls")
    parser.add_argument("--provider", choices=("openai", "bedrock"), default="openai")
    parser.add_argument("--model", help="Exact provider model/profile ID; Bedrock may read SARJ_BEDROCK_MODEL_ID")
    parser.add_argument("--region", help="Bedrock region; defaults to SARJ_AWS_REGION")
    parser.add_argument("--prompt-cache", choices=("off", "5m"), default="off",
                        help="Explicit Bedrock cache checkpoints; record actual hits, never assume them")
    parser.add_argument("--task-id", choices=tuple(TASK_BINDINGS), default=TASK_ID,
                        help="Registered task; defaults to the original Lebanese inquiry")
    parser.add_argument("--output", type=Path, help="New evidence directory; existing directories are never overwritten")
    parser.add_argument("--tool-language", required=True, choices=("ar", "en"),
                        help="Explicit matched condition: tool documentation and ordinary error messages only")
    parser.add_argument("--api-key-env", help="Configured variable name only; default follows provider")
    parser.add_argument("--timeout", type=float, default=45)
    parser.add_argument("--max-output-tokens", type=int, default=4096)
    parser.add_argument("--reasoning-effort", choices=("none", "minimal", "low", "medium", "high", "xhigh"))
    args = parser.parse_args(argv)
    if not args.live:
        parser.error("Pass --live to request billable inference; offline verification uses unittest")
    model = args.model or (os.environ.get("SARJ_BEDROCK_MODEL_ID") if args.provider == "bedrock" else None)
    try:
        destination, summary = run(model=model, live=True, api_key_env=args.api_key_env,
                                   task_id=args.task_id, output=args.output,
                                   timeout_seconds=args.timeout, max_output_tokens=args.max_output_tokens,
                                   reasoning_effort=args.reasoning_effort, tool_language=args.tool_language,
                                   provider=args.provider, region=args.region, prompt_cache=args.prompt_cache)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Condition: {summary['condition']['id']}; termination: {summary['termination']}; evaluation: {summary['evaluation_status']}")
    print(f"Evidence: {destination}")
    print("No human score supplied. Inspect the pending evaluation and fill review.template.json independently.")
    return 0 if (summary["termination"] == "final" and summary["input_files_unchanged_during_run"]
                 and summary["evaluation_status"] == "pending_review") else 1


if __name__ == "__main__":
    raise SystemExit(main())
