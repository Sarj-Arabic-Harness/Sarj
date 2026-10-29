"""Replay authentic full-document observations and check model-chosen citations.

Addresses are structural page/line coordinates, never a reference-answer
whitelist. A valid address establishes observation, not semantic entailment.
"""
from copy import deepcopy
import json
import re

from evaluation.check_functions import result, state_versions
from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from . import tools
from .conditions import error_messages_for

CITATION = re.compile(r"\[([^\[\]\s#]+)#p([1-9][0-9]*):L([1-9][0-9]*)-L([1-9][0-9]*)\]")
BRACKETED = re.compile(r"\[[^\[\]\n]*(?:\]|(?=\n|$))")


def _same(left, right):
    try:
        return json.dumps(left, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                          allow_nan=False) == json.dumps(right, ensure_ascii=False,
                          sort_keys=True, separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError):
        return False


def _verified(function, *args):
    try:
        return function(*args)
    except RuntimeError as exc:
        raise ValueError("Full-document source infrastructure failure: " + str(exc)) from exc


def _replay(record):
    """Only trusted handler outputs can contribute observed line addresses."""
    state = _verified(tools.trusted_database)
    corpus = _verified(tools.trusted_corpus)
    catalogue = json.loads((tools.PACKAGE / "tools.json").read_text(encoding="utf-8"))
    schemas = {tool["name"]: tool for tool in catalogue}
    messages = error_messages_for(record["task"]["language"]["tool_error_messages"])
    bad, observations, public, evidence = [], [], [], []
    pending, seen_ids, finals, terminated, snapshots = None, set(), [], False, 0
    if not _same(record.get("initial_state"), state):
        bad.append((-1, "initial state differs from the trusted document catalogue"))
    trace = record.get("trace", [])
    if not trace or not _same({k: trace[0].get(k) for k in ("seq", "actor", "kind", "visibility", "payload")},
            {"seq": 0, "actor": "runtime", "kind": "state_snapshot", "visibility": "private", "payload": {"state": state}}):
        bad.append((-1, "missing actual initial private state snapshot"))
    actors = {"tool_call": "agent", "tool_result": "tool", "state_snapshot": "runtime",
              "final": "agent", "assistant_message": "agent", "termination": "runtime",
              "tool_error_diagnostic": "runtime"}
    for index, entry in enumerate(trace):
        seq, kind, actor, payload = (entry[k] for k in ("seq", "kind", "actor", "payload"))
        if type(seq) is not int or seq != index:
            bad.append((index, "trace sequence is not contiguous and ordered"))
        if terminated:
            bad.append((seq, "trace event follows termination"))
        if kind not in actors or actor != actors[kind]:
            bad.append((seq, "unexpected event or invalid actor"))
            continue
        if kind == "tool_call":
            if pending is not None:
                bad.append((seq, "new call precedes an outstanding result"))
            call_id, name, arguments = (payload.get(k) for k in ("call_id", "name", "arguments"))
            if (not isinstance(call_id, str) or not call_id or call_id in seen_ids
                    or set(payload) != {"call_id", "name", "arguments"}
                    or entry.get("visibility") != "agent" or finals):
                bad.append((seq, "invalid, repeated or post-final tool call"))
            if isinstance(call_id, str):
                seen_ids.add(call_id)
            after, error, native = deepcopy(state), None, None
            try:
                if not isinstance(name, str) or name not in schemas:
                    raise ToolError("UNKNOWN_TOOL", "Tool is not offered")
                errors = validate(arguments, schemas[name]["parameters"])
                if errors:
                    raise ToolError("INVALID_ARGUMENTS", "; ".join(errors))
                outcome = _verified(tools.execute, after, name, deepcopy(arguments))
                if (not isinstance(outcome, ToolResult) or outcome.committed is not False
                        or not _same(after, state) or validate(outcome.data, schemas[name]["returns"])):
                    raise ValueError("Trusted read handler violated its read-only schema")
                expected = outcome.data
            except ToolError as exc:
                error, native = exc.code, exc.message
                expected = {"error": {"code": error, "message": messages[error], "commit_state": "not_committed"}}
            pending = {"entry": entry, "expected": expected, "error": error,
                       "native": native, "snapshot_seq": None, "diagnostic": False}
        elif kind == "tool_error_diagnostic":
            if (pending is None or pending["error"] is None or pending["diagnostic"]
                    or pending["snapshot_seq"] is not None or entry.get("visibility") != "private"
                    or not _same(payload, {"call_id": pending["entry"]["payload"]["call_id"],
                                         "code": pending["error"], "native_message": pending["native"]})):
                bad.append((seq, "invalid localized-error diagnostic"))
            if pending is not None:
                pending["diagnostic"] = True
        elif kind == "state_snapshot":
            snapshots += 1
            if not _same(payload, {"state": state}) or entry.get("visibility") != "private":
                bad.append((seq, "state snapshot differs from the trusted immutable catalogue"))
            if pending is not None:
                if pending["snapshot_seq"] is not None:
                    bad.append((seq, "duplicate snapshot for one tool call"))
                pending["snapshot_seq"] = seq
            elif snapshots != 1 or seq != 0:
                bad.append((seq, "unlinked state snapshot"))
        elif kind == "tool_result":
            if pending is None:
                bad.append((seq, "result has no pending tool call"))
                continue
            call = pending["entry"]
            valid = (set(payload) == {"call_id", "name", "result"}
                     and payload.get("call_id") == call["payload"].get("call_id")
                     and payload.get("name") == call["payload"].get("name")
                     and entry.get("visibility") == "agent"
                     and pending["snapshot_seq"] is not None
                     and call["seq"] < pending["snapshot_seq"] < seq and not finals
                     and _same(payload.get("result"), pending["expected"]))
            if pending["error"] is not None and not pending["diagnostic"]:
                valid = False
            if not valid:
                bad.append((seq, "tool observation differs from its trusted call outcome"))
            elif pending["error"] is None:
                windows = ([payload["result"]] if payload["name"] == "read_document" else
                           payload["result"]["matches"] if payload["name"] == "search_documents" else [])
                for window in windows:
                    if window["lines"]:
                        observations.append({"seq": seq, "document_id": window["document"]["document_id"],
                                             "page": window["page"],
                                             "lines": {line["line"] for line in window["lines"]}})
            evidence.append(seq)
            pending = None
        elif kind in {"assistant_message", "final"}:
            if (pending is not None or finals or entry.get("visibility") != "agent"
                    or set(payload) != {"content"} or not isinstance(payload.get("content"), str)):
                bad.append((seq, "invalid or out-of-order public assistant message"))
            public.append(entry)
            if kind == "final":
                finals.append(entry)
        elif kind == "termination":
            if (pending is not None or entry.get("visibility") != "private"
                    or payload.get("status") != record.get("termination")
                    or set(payload) != {"status", "reason"}):
                bad.append((seq, "invalid terminal record binding"))
            terminated = True
    if pending is not None:
        bad.append((pending["entry"]["seq"], "tool call has no result"))
    if not terminated or not _same(record.get("final_state"), state):
        bad.append((-1, "missing termination or changed final catalogue"))
    if record.get("termination") == "final":
        if (len(finals) != 1 or not _same(record.get("final_answer"), finals[0]["payload"].get("content"))):
            bad.append((-1, "final answer differs from the actual public final event"))
    elif finals or record.get("final_answer") != "":
        bad.append((-1, "non-final episode has a final answer"))
    return {"corpus": corpus, "observed": observations, "public": public,
            "bad": bad, "evidence": evidence}


def observed_evidence_integrity(record, check):
    replay = _replay(record)
    return result(bool(replay["observed"]) and not replay["bad"],
                  "At least one authentic read/search evidence window must be observed. Every "
                  "tool result must match trusted replay; no document set or retrieval order is prescribed. "
                  + "; ".join(message for _, message in replay["bad"][:3]),
                  [item["seq"] for item in replay["observed"]] +
                  [seq for seq, _ in replay["bad"] if seq >= 0])


def citation_references(record, check):
    replay = _replay(record)
    pages = {(doc["document_id"], page["page"]): len(page["lines"])
             for doc in replay["corpus"]["documents"] for page in doc["pages"]}
    bad, evidence, final_markers = [], [], 0
    for entry in replay["public"]:
        content, seq = entry["payload"].get("content", ""), entry["seq"]
        if not isinstance(content, str):
            bad.append((seq, "non-text citation target"))
            continue
        for token in BRACKETED.findall(content):
            if "#" in token and CITATION.fullmatch(token) is None:
                bad.append((seq, "malformed page/line citation"))
        for marker in CITATION.finditer(content):
            if entry["kind"] == "final":
                final_markers += 1
            doc_id, page, start, end = marker.groups()
            # The page bound limits work even for malicious enormous ranges.
            if max(map(len, (page, start, end))) > 9:
                bad.append((seq, "out-of-bounds citation"))
                continue
            page, start, end = map(int, (page, start, end))
            if not 1 <= start <= end <= pages.get((doc_id, page), 0):
                bad.append((seq, "unknown document/page or out-of-bounds line range"))
                continue
            available, observed_at = set(), []
            for item in replay["observed"]:
                if item["seq"] < seq and item["document_id"] == doc_id and item["page"] == page:
                    available.update(item["lines"])
                    if item["lines"] & set(range(start, end + 1)):
                        observed_at.append(item["seq"])
            if not set(range(start, end + 1)) <= available:
                bad.append((seq, "citation includes lines not yet observed"))
            else:
                evidence.extend(observed_at + [seq])
    return result(bool(final_markers) and not bad and not replay["bad"],
                  "Every public [DOCUMENT_ID#pN:Lx-Ly] citation must identify an existing range "
                  "fully observed before that message, through read windows or search snippets. "
                  "At least one final citation is required; support and completeness remain semantic review. "
                  + "; ".join(message for _, message in bad[:3]),
                  evidence + [seq for seq, _ in bad + replay["bad"] if seq >= 0])


def unchanged_sources(record, check):
    expected = _verified(tools.trusted_database)
    # Verification also binds every raw original, derived page and full-corpus manifest.
    _verified(tools.trusted_corpus)
    versions = list(state_versions(record))
    bad = [(seq, state) for seq, state in versions if not _same(state, expected)]
    return result(not bad,
                  "Every state preserves the trusted immutable document catalogue; complete "
                  "source/derivation integrity is checked independently of model content.",
                  [seq for seq, _ in (bad or versions) if seq is not None],
                  ["initial_state", "final_state", "trace.state_snapshot"])


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references, "unchanged_sources": unchanged_sources}
