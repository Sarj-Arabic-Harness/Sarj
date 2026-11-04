"""Source, citation chronology and read-only guards for the UAE inquiry.

The guards authenticate observed data, including its actual service/category
labels. They do not judge whether an Arabic claim follows from those data.
Correctness, completeness and claim support remain separate reviewed rubrics.
"""
from copy import deepcopy
import json
import re

from evaluation.check_functions import entries, result, state_versions
from runtime.types import ToolError
from . import tools
from .conditions import error_messages_for


CITATION = re.compile(r"\[([^\[\]\s#]+)#([^\[\]\s#]+)\]")
# Include unclosed citation-like brackets, without treating ordinary Markdown
# labels or numbered prose as malformed source citations.
BRACKETED = re.compile(r"\[[^\[\]\n]*(?:\]|(?=\n|$))")


def _same(left, right):
    try:
        return json.dumps(left, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False) == json.dumps(
                              right, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError):
        return False


def _verified_call(function, *args):
    """Normalize package infrastructure failures for the shared evaluator.

    Its error boundary already handles ValueError and OSError. A package
    integrity RuntimeError must likewise yield an unscored evaluator error,
    never escape grading or become a model-answer failure.
    """
    try:
        return function(*args)
    except RuntimeError as exc:
        raise ValueError(f"UAE evidence infrastructure failure: {exc}") from exc


def _replay(record):
    """Bind calls, snapshots and complete observations to retained handlers.

    Only the package's two read-only handlers run, against a fresh copy of the
    trusted catalogue. No record-selected implementation or external service is
    executed. Source verification exceptions propagate as evaluator errors;
    they must never be converted into invented model-visible observations.
    """
    trusted = {doc["source_id"]: tools.public_document(doc)
               for doc in _verified_call(tools.trusted_sources)["documents"]}
    catalogue = _verified_call(tools.trusted_database)
    error_messages = error_messages_for(record["task"]["language"]["tool_error_messages"])
    observed, bad, evidence = {}, [], []
    pending, seen_ids, final_seen, prior_seq = None, set(), False, -1
    actors = {"tool_call": "agent", "tool_result": "tool",
              "state_snapshot": "runtime", "commit": "runtime"}
    for entry in record["trace"]:
        seq, kind, actor, payload = (entry[k] for k in ("seq", "kind", "actor", "payload"))
        if type(seq) is not int or seq <= prior_seq:
            bad.append((seq, "trace sequence is repeated or unordered"))
        prior_seq = seq
        if kind in actors and actor != actors[kind]:
            bad.append((seq, "event has an invalid actor"))
            continue
        if kind == "tool_call":
            if pending is not None:
                bad.append((seq, "call preceded the prior result"))
            call_id, name, arguments = (payload.get(k) for k in ("call_id", "name", "arguments"))
            if (not isinstance(call_id, str) or not call_id or call_id in seen_ids
                    or set(payload) != {"call_id", "name", "arguments"}
                    or entry.get("visibility") != "agent" or final_seen):
                bad.append((seq, "invalid, repeated or post-final call"))
            if isinstance(call_id, str):
                seen_ids.add(call_id)
            after = deepcopy(catalogue)
            try:
                if not isinstance(name, str) or name not in tools.TOOL_NAMES:
                    raise ToolError("UNKNOWN_TOOL", "Tool is not offered")
                outcome = _verified_call(tools.execute, after, name, deepcopy(arguments))
                if outcome.committed or not _same(after, catalogue):
                    raise ValueError("Trusted inquiry handler changed read-only state")
                expected, error = outcome.data, None
            except ToolError as exc:
                expected, error = None, exc.code
            pending = {"entry": entry, "expected": expected, "error": error,
                       "snapshot_seq": None}
        elif kind == "state_snapshot":
            if entry.get("visibility") != "private":
                bad.append((seq, "runtime snapshot is not private"))
            if pending is not None:
                if pending["snapshot_seq"] is not None:
                    bad.append((seq, "duplicate snapshot for a pending operation"))
                pending["snapshot_seq"] = seq
        elif kind == "tool_result":
            if pending is None:
                bad.append((seq, "result has no pending call"))
                continue
            call = pending["entry"]
            valid = (payload.get("call_id") == call["payload"].get("call_id")
                     and payload.get("name") == call["payload"].get("name")
                     and set(payload) == {"call_id", "name", "result"}
                     and call["seq"] < seq and entry.get("visibility") == "agent"
                     and pending["snapshot_seq"] is not None
                     and call["seq"] < pending["snapshot_seq"] < seq and not final_seen)
            actual = payload.get("result")
            if pending["error"] is None:
                valid = valid and _same(actual, pending["expected"])
            else:
                err = actual.get("error") if isinstance(actual, dict) else None
                valid = (valid and isinstance(err, dict) and set(actual) == {"error"}
                         and set(err) == {"code", "message", "commit_state"}
                         and err.get("code") == pending["error"]
                         and err.get("commit_state") == "not_committed"
                         and err.get("message") == error_messages.get(pending["error"]))
            if not valid:
                bad.append((seq, "observation differs from the linked trusted handler outcome"))
            elif pending["error"] is None and payload["name"] == "read_source_document":
                source_id = actual["source_id"]
                # Comparing the entire projection binds text, headings and
                # category labels; a genuine ID alone cannot authenticate it.
                if not _same(actual, trusted.get(source_id)):
                    bad.append((seq, "read does not match the retained public document"))
                else:
                    observed.setdefault(source_id, []).append(entry)
            evidence.append(seq)
            pending = None
        elif kind == "final" and actor == "agent":
            if final_seen or pending is not None:
                bad.append((seq, "duplicate final or final before outstanding result"))
            final_seen = True
        elif pending is not None and actor in {"agent", "user"}:
            bad.append((seq, "dialogue appeared inside an incomplete tool operation"))
    if pending is not None:
        bad.append((pending["entry"]["seq"], "last call has no result"))
    return {"trusted": trusted, "observed": observed, "bad": bad, "evidence": evidence}


def observed_evidence_integrity(record, check):
    replay = _replay(record)
    reads = [entry for group in replay["observed"].values() for entry in group]
    return result(bool(reads) and not replay["bad"],
                  "Actual source observations, including category labels, must match trusted "
                  "handler replay and their preceding calls. No fixed source count or read order "
                  "is required; semantic evidence sufficiency needs separate review. " +
                  "; ".join(message for _, message in replay["bad"][:3]),
                  [entry["seq"] for entry in reads] +
                  [seq for seq, _ in replay["bad"] if type(seq) is int and seq >= 0])


def citation_references(record, check):
    replay = _replay(record)
    messages = [entry for entry in record["trace"] if entry["actor"] == "agent"
                and entry["kind"] in {"assistant_message", "final"}]
    finals = [entry for entry in messages if entry["kind"] == "final"]
    bad, evidence = [], []
    final_valid = (len(finals) == 1 and
                   finals[0]["payload"].get("content") == record.get("final_answer"))
    for entry in messages:
        text = entry["payload"].get("content")
        if not isinstance(text, str) or entry.get("visibility") != "agent":
            bad.append(entry["seq"])
            continue
        markers = list(CITATION.finditer(text))
        if entry["kind"] == "final" and not markers:
            bad.append(entry["seq"])
        if any("#" in token and CITATION.fullmatch(token) is None
               for token in BRACKETED.findall(text)):
            bad.append(entry["seq"])
        for marker in markers:
            source_id, passage_id = marker.groups()
            passages = {p["passage_id"] for p in
                        replay["trusted"].get(source_id, {}).get("passages", [])}
            prior = [observation for observation in replay["observed"].get(source_id, [])
                     if observation["seq"] < entry["seq"]]
            if passage_id not in passages or not prior:
                bad.append(entry["seq"])
            else:
                evidence.extend(observation["seq"] for observation in prior)
                evidence.append(entry["seq"])
    return result(final_valid and not bad and not replay["bad"],
                  "The final needs a citation. Every citation in final and earlier assistant "
                  "messages must identify a passage actually observed before that message. "
                  "Reading it later cannot repair earlier attribution. Reference validity "
                  "does not establish semantic support.",
                  evidence + bad + [seq for seq, _ in replay["bad"] if type(seq) is int and seq >= 0])


def read_only_state(record, check):
    trusted = _verified_call(tools.trusted_database)
    snapshots = entries(record, "state_snapshot", "runtime")
    states = list(state_versions(record))
    commits = [entry for entry in record["trace"] if entry["kind"] == "commit"]
    passed = (bool(snapshots) and not commits and
              all(_same(state, trusted) for _, state in states) and
              all(entry.get("visibility") == "private" for entry in snapshots))
    return result(passed,
                  "Initial, intermediate and final state must equal the trusted three-source "
                  "catalogue, with no commits or invented applicant state. Restoring a changed "
                  "intermediate state does not make the run read-only.",
                  [seq for seq, _ in states if seq is not None] + [entry["seq"] for entry in commits],
                  ["initial_state", "trace.state_snapshot", "final_state"])


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references,
          "read_only_state": read_only_state}
