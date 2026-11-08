#!/usr/bin/env python3
"""Render retained OpenAI/Bedrock exchanges without inference or reconstruction."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote


class EvidenceError(ValueError):
    """Retained evidence is missing, malformed, or internally inconsistent."""


def _read(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise EvidenceError(f"Duplicate JSON field in {path.name}: {key}")
            result[key] = value
        return result

    def nonfinite(value):
        raise EvidenceError(f"Non-finite JSON in {path.name}")

    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique,
                          parse_constant=nonfinite)
    except (OSError, ValueError) as exc:
        raise EvidenceError(f"Cannot read valid evidence: {path.name}") from exc


def _json(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)


def _block(value, language="json"):
    text = _json(value) if language == "json" else value
    # Tool/source text may itself contain Markdown fences. Keep its contents data.
    fence = "`" * max(3, max((len(x) + 1 for x in re.findall(r"`+", text)), default=3))
    return f"{fence}{language}\n{text}\n{fence}\n"


def _item(item):
    if not isinstance(item, dict):
        raise EvidenceError("Conversation/output item must be an object")
    if item.get("type") == "reasoning":
        return ("Opaque reasoning/continuation item retained in the linked raw JSON; "
                "its encrypted content is not displayed or treated as an observable action.\n")
    if item.get("type") == "function_call_output":
        if not isinstance(item.get("call_id"), str) or not isinstance(item.get("output"), str):
            raise EvidenceError("Malformed function_call_output")
        # Display the exact string, not a regenerated result from the task state.
        return (f"**Tool result delivered to the model** — call ID `{item['call_id']}`. "
                "The block is the exact `output` string from this request.\n\n" +
                _block(item["output"], "text"))
    if item.get("type") == "function_call":
        return "**Model function request:**\n\n" + _block(item)
    if item.get("role") in {"developer", "user", "assistant"}:
        label = {"developer": "Developer message", "user": "User message",
                 "assistant": "Model message"}[item["role"]]
        return f"**{label}:**\n\n" + _block(item)
    return "**Other retained item** (not interpreted by this exporter):\n\n" + _block(item)


def _validate_items(items):
    if not isinstance(items, list) or any(not isinstance(x, dict) for x in items):
        raise EvidenceError("Expected an array of conversation/output objects")


def _artifact_links(run_dir, record):
    """Link actual retained packet bytes, never regenerate a claimed file."""
    manifest = record.get("artifacts")
    if manifest is None:
        return []
    if (not isinstance(manifest, dict) or manifest.get("root") != "artifacts"
            or not isinstance(manifest.get("sha256"), dict)
            or not isinstance(manifest.get("bytes"), dict)
            or set(manifest["sha256"]) != set(manifest["bytes"])):
        raise EvidenceError("Malformed retained artifact manifest")
    root = run_dir / "artifacts"
    if not root.is_dir() or root.is_symlink():
        raise EvidenceError("Missing retained artifact directory")
    found = {path.relative_to(root).as_posix() for path in root.rglob("*")
             if path.is_file() or path.is_symlink()}
    if found != set(manifest["sha256"]):
        raise EvidenceError("Retained artifact file set differs from the run record")
    lines = ["## Actual saved workspace artifacts\n",
             "These links point to the original exported files. Their byte counts and hashes "
             "match the run-bound manifest; this establishes preservation, not factual correctness.\n"]
    for relative, digest in sorted(manifest["sha256"].items()):
        path = PurePosixPath(relative)
        target = root / relative
        if (not path.parts or path.is_absolute() or ".." in path.parts
                or path.as_posix() != relative or target.is_symlink()
                or not target.resolve().is_relative_to(root.resolve())
                or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)):
            raise EvidenceError("Unsafe retained artifact reference")
        data = target.read_bytes()
        size = manifest["bytes"][relative]
        if type(size) is not int or size != len(data) or hashlib.sha256(data).hexdigest() != digest:
            raise EvidenceError("Retained artifact bytes differ from the run record")
        label = relative.replace("[", "\\[").replace("]", "\\]")
        lines.append(f"- [{label}](artifacts/{quote(relative)}) — {size} bytes; SHA-256 `{digest}`.\n")
    if not manifest["sha256"]:
        lines.append("No workspace files were created in this episode.\n")
    return lines


def export(run_dir, output=None):
    """Write a walkthrough using only logs; never read gold/task source files."""
    run_dir = Path(run_dir).resolve()
    destination = run_dir / "api_walkthrough.md" if output is None else Path(output).resolve()
    if destination.parent != run_dir:
        raise EvidenceError("Walkthrough must be written in its run directory for valid relative links")
    attempts = _read(run_dir / "attempts.json")
    record = _read(run_dir / "record.json")
    settings = _read(run_dir / "settings.json")
    if (not isinstance(attempts, list) or not attempts or
            not isinstance(record, dict) or not isinstance(settings, dict)):
        raise EvidenceError("Expected completed attempt metadata, record and settings objects")
    if settings.get("provider") == "bedrock":
        return _export_bedrock(run_dir, destination, attempts, record, settings)
    request_files = sorted((run_dir / "api_calls").glob("*.request.json"))
    expected_names = [f"{n:03d}.request.json" for n in range(1, len(attempts) + 1)]
    if [p.name for p in request_files] != expected_names:
        raise EvidenceError("Request logs must correspond to contiguous numbered attempts")
    task = record.get("task", {})
    if not isinstance(task, dict) or not isinstance(task.get("task_id"), str):
        raise EvidenceError("Record must identify its task")
    condition = record.get("condition", {}).get("id", "unlabelled")
    revision = f"Task revision: `{task['task_version']}`. " if "task_version" in task else ""
    lines = [f"# Exact API walkthrough — {task['task_id']} — {condition}\n",
             "Generated from retained request/response files; no inference or task execution was rerun. "
             "This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.\n",
             revision + f"Requested model: `{settings.get('requested_model', 'unrecorded')}`. "
             f"Retained API attempts: **{len(attempts)}**. "
             f"Run classification: `{record.get('run_type', 'unrecorded')}`.\n",
             "The raw request links contain the complete submitted JSON. Instructions and tool definitions "
             "are shown once when unchanged; every call lists request settings and ordered new history items. "
             "Earlier history is retained verbatim within each session. Tool results shown as inputs "
             "were supplied to that call; a model function request alone does not establish execution.\n"]
    previous_request = None
    previous_response = None
    starts = _session_starts(record, settings)
    first_request = _read(request_files[0])
    for number, path in enumerate(request_files, 1):
        attempt = attempts[number - 1]
        if not isinstance(attempt, dict) or attempt.get("number") != number:
            raise EvidenceError("Attempt numbers do not match request files")
        request = _read(path)
        if not isinstance(request, dict):
            raise EvidenceError("Request must be an object")
        history = request.get("input")
        _validate_items(history)
        if not isinstance(request.get("instructions"), str) or not isinstance(request.get("tools"), list):
            raise EvidenceError("Request needs explicit instructions and tool definitions")
        retained_prefix = 0
        if number in starts:
            if (history != [first_request['input'][0], {'role':'user','content':starts[number]}]
                    or request['instructions']!=first_request['instructions'] or request['tools']!=first_request['tools']
                    or 'previous_response_id' in request):
                raise EvidenceError('Fresh Responses session contains undeclared input or changed tools/instructions')
            previous_request = previous_response = None
            lines += ['## Session 2 — fresh conversation\n',
                      'No earlier conversation is included. Only declared source tools and actual local workspace files persist.\n']
        if previous_request is not None:
            retained_prefix = len(previous_request["input"])
            if history[:retained_prefix] != previous_request["input"]:
                raise EvidenceError("Later request rewrites or removes earlier retained history")
            # This runner resumes with the preceding provider output, then actual
            # tool results/events. Validate correspondence instead of inventing it.
            prior_output = previous_response.get("output", []) if previous_response else []
            if not previous_response or history[retained_prefix:retained_prefix + len(prior_output)] != prior_output:
                raise EvidenceError("Later history does not retain the preceding provider output")
        response_path = run_dir / "api_calls" / f"{number:03d}.response.json"
        response = _read(response_path) if response_path.is_file() else None
        if response is not None:
            if not isinstance(response, dict):
                raise EvidenceError("Response must be an object")
            _validate_items(response.get("output", []))
        elif attempt.get("status") not in {"started", "infrastructure_error"}:
            raise EvidenceError("A received/processed attempt is missing its retained response")
        lines += [f"## API call {number}\n",
                  f"[Full submitted request](api_calls/{path.name})" +
                  (f" · [Retained provider response](api_calls/{response_path.name})\n"
                   if response is not None else " · **No provider response file retained.**\n"),
                  "### Request settings\n", _block({key: value for key, value in request.items()
                                                       if key not in {"instructions", "input", "tools"}})]
        if previous_request is None or request["instructions"] != previous_request["instructions"]:
            lines += ["### Exact shared instruction\n", _block(request["instructions"], "text")]
        else:
            lines += ["Shared instruction: unchanged from the preceding request.\n"]
        if previous_request is None or request["tools"] != previous_request["tools"]:
            lines += ["### Exact offered tool definitions\n", _block(request["tools"])]
        else:
            lines += ["Tool definitions: unchanged from the preceding request.\n"]
        lines += ["### Model input history\n",
                  f"Total items: {len(history)}; unchanged prefix from the preceding request: {retained_prefix}. "
                  "The following newly appended items are shown in their exact input order "
                  "(including the preceding model output carried forward for continuity).\n"]
        for index, item in enumerate(history[retained_prefix:], retained_prefix + 1):
            lines += [f"#### Input item {index}\n", _item(item)]
        lines += ["### Retained API attempt outcome\n", _block(attempt)]
        if response is not None:
            lines += ["### Provider response metadata and usage\n",
                      _block({key: value for key, value in response.items() if key != "output"}),
                      "### Model output\n"]
            for index, item in enumerate(response.get("output", []), 1):
                lines += [f"#### Output item {index}\n", _item(item)]
        else:
            lines += ["No model output can be reconstructed from this attempt. "
                      "The retained sanitized status/error above is the available evidence.\n"]
        previous_request, previous_response = request, response
    lines += ["## Recorded episode outcome\n", _block({
        "termination": record.get("termination"),
        "usage": record.get("metrics"),
        "input_files_unchanged_during_run": record.get("input_files_unchanged_during_run"),
    }), "The private run record may contain tool results generated after the last API request. "
          "They are not shown here as model-observed unless they appear in a retained request. "
          "Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.\n"]
    lines += _artifact_links(run_dir, record)
    destination.write_text("\n".join(lines), encoding="utf-8")
    return destination


def _without_cache(messages):
    return [{**message, "content": [part for part in message["content"] if "cachePoint" not in part]}
            for message in messages]


def _session_starts(record, settings):
    boundaries = record.get('session_boundaries', [])
    if not boundaries:
        return {}
    if settings.get('session_protocol') != 'fresh_conversation_shared_files_v1' or len(boundaries) != 1:
        raise EvidenceError('Undeclared or unsupported conversation reset')
    boundary = boundaries[0]
    updates = [r for r in record['trace'] if r['kind']=='user_message'
               and r['payload'].get('event_id')=='next-session']
    calls = [r for r in record['trace'] if r['kind']=='tool_call'
             and r['payload']['name']=='finish_session']
    if (len(updates)!=1 or len(calls)!=1 or calls[0]['seq']>=updates[0]['seq']
            or boundary.get('session_number')!=2 or boundary.get('prior_conversation_included') is not False
            or boundary.get('user_request')!=updates[0]['payload']['content']
            or type(boundary.get('first_request')) is not int or boundary['first_request']<2
            or boundary.get('after_request')!=boundary['first_request']-1):
        raise EvidenceError('Conversation boundary differs from the actual handoff event')
    return {boundary['first_request']: boundary['user_request']}


def _export_bedrock(run_dir, destination, attempts, record, settings):
    """Show actual Converse bodies, never label normalized actions as API input."""
    requests = sorted((run_dir / "api_calls").glob("*.request.json"))
    if [p.name for p in requests] != [f"{n:03d}.request.json" for n in range(1, len(attempts) + 1)]:
        raise EvidenceError("Request logs must correspond to contiguous numbered attempts")
    lines = [f"# Exact Bedrock Converse walkthrough — {record['task']['task_id']}\n",
             "Generated only from retained native request/response JSON. Normalized action files are "
             "an internal dispatcher representation, not the API payload. No inference was rerun.\n",
             "## Recorded settings\n", _block(settings),
             "Converse does not report a served model ID. The requested model/profile is recorded; "
             "it is not presented as a returned identifier. Earlier messages are resubmitted within each session. "
             "Cache markers affect storage, not task instructions. No human correctness grade is supplied.\n"]
    previous = previous_response = None
    starts = _session_starts(record, settings)
    first_request = _read(requests[0])
    for number, path in enumerate(requests, 1):
        request, attempt = _read(path), attempts[number - 1]
        if not isinstance(attempt, dict) or attempt.get("number") != number:
            raise EvidenceError("Attempt numbers do not match request files")
        messages = request.get("messages")
        if (not isinstance(messages, list) or not messages or
                any(not isinstance(m, dict) or not isinstance(m.get("content"), list) or
                    m.get("role") not in {"user", "assistant"} or
                    any(not isinstance(p, dict) for p in m["content"]) for m in messages) or
                not isinstance(request.get("system"), list) or not isinstance(request.get("toolConfig"), dict)):
            raise EvidenceError("Malformed native Converse request")
        prefix = 0
        if number in starts:
            if (_without_cache(messages) != [{'role':'user','content':[{'text': starts[number]}]}]
                    or request['system']!=first_request['system'] or request['toolConfig']!=first_request['toolConfig']):
                raise EvidenceError('Fresh Bedrock session contains undeclared input or changed tools/instructions')
            previous = previous_response = None
            lines += ['## Session 2 — fresh conversation\n',
                      'No earlier conversation is included. Only declared source tools and actual local workspace files persist.\n']
        if previous is not None:
            prefix = len(previous["messages"])
            if _without_cache(messages[:prefix]) != _without_cache(previous["messages"]):
                raise EvidenceError("Later Bedrock request rewrites earlier conversation")
            prior_message = (previous_response or {}).get("output", {}).get("message")
            if not prior_message or messages[prefix:prefix + 1] != [prior_message]:
                raise EvidenceError("Bedrock history does not retain preceding provider output")
        response_path = path.with_name(f"{number:03d}.response.json")
        response = _read(response_path) if response_path.is_file() else None
        if response is None and attempt.get("status") not in {"started", "infrastructure_error"}:
            raise EvidenceError("A received attempt is missing its native response")
        lines += [f"## API call {number}\n", f"[Full submitted request](api_calls/{path.name})" +
                  (f" · [Native provider response](api_calls/{response_path.name})\n" if response is not None
                   else " · No provider response retained.\n"),
                  "### Request configuration\n", _block({k: v for k, v in request.items()
                       if k not in {"system", "toolConfig", "messages"}})]
        for key, title in (("system", "Exact system instructions"), ("toolConfig", "Exact offered tools")):
            if previous is None or request[key] != previous[key]:
                lines += [f"### {title}\n", _block(request[key])]
        lines += ["### New input messages\n",
                  f"{prefix} earlier messages retained; only cache markers may move. "
                  "The full request link includes every message and every cache marker.\n",
                  _block(messages[prefix:]), "### Attempt outcome\n", _block(attempt)]
        if response is not None:
            lines += ["### Native model response and token usage\n", _block(response)]
            message = response.get("output", {}).get("message", {})
            texts = [b["text"] for b in message.get("content", []) if isinstance(b.get("text"), str)]
            if texts:
                lines += ["### Model text, verbatim\n", "\n\n".join(texts)]
        previous, previous_response = request, response
    lines += ["## Recorded episode outcome\n", _block({"termination": record.get("termination"),
               "usage": record.get("metrics"), "input_files_unchanged_during_run":
               record.get("input_files_unchanged_during_run")}),
               "Tool results are model-observed only if present in a submitted request. "
               "Automatic checks do not replace semantic human review.\n"]
    lines += _artifact_links(run_dir, record)
    destination.write_text("\n".join(lines), encoding="utf-8")
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        path = export(args.run_dir)
    except EvidenceError as exc:
        parser.error(str(exc))
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
