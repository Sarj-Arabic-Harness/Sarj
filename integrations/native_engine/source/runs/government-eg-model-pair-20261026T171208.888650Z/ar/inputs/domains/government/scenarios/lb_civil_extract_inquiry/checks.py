"""Evidence-integrity guards; source entailment remains a separate human rubric.

A citation marker proves a reference to observed evidence, not that the evidence
supports the surrounding sentence. Expected content comes from this package,
never from model-provided source claims or an altered recorded initial state.
"""
import json
import re

from evaluation.check_functions import calls, entries, result, state_versions
from .tools import public_document, trusted_database


CITATION = re.compile(r"\[([^\[\]\s#]+)#([^\[\]\s#]+)\]")
BRACKETED = re.compile(r"\[[^\[\]]*\]")


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _observations(record):
    trusted = {document["source_id"]: public_document(document)
               for document in trusted_database()["documents"]}
    read_calls = {entry["payload"].get("call_id"): entry
                  for entry in calls(record, "read_source_document")}
    finals = entries(record, "final", "agent")
    final_seq = finals[0]["seq"] if finals else -1
    observed, rejected = {}, []
    for entry in entries(record, "tool_result", "tool"):
        payload = entry["payload"]
        call = read_calls.get(payload.get("call_id"))
        if call is None and payload.get("name") != "read_source_document":
            continue
        value = payload.get("result")
        # A failed read is not source evidence; a later successful retry is valid.
        if isinstance(value, dict) and "error" in value:
            continue
        arguments = call["payload"].get("arguments") if call is not None else None
        source_id = value.get("source_id") if isinstance(value, dict) else None
        valid = (call is not None and call["seq"] < entry["seq"] < final_seq and
                 entry.get("visibility") == "agent" and
                 payload.get("name") == "read_source_document" and
                 isinstance(arguments, dict) and arguments == {"source_id": source_id} and
                 isinstance(source_id, str) and source_id in trusted)
        if valid:
            try:
                valid = _canonical(value) == _canonical(trusted[source_id])
            except (TypeError, ValueError):
                valid = False
        if not valid:
            rejected.append(entry["seq"])
            continue
        observed.setdefault(source_id, []).append(entry)
    return trusted, observed, rejected


def observed_evidence_integrity(record, check):
    _, observed, rejected = _observations(record)
    evidence = [entry["seq"] for observations in observed.values() for entry in observations]
    return result(bool(observed) and not rejected,
                  "At least one intact source must be read before final; all successful source "
                  "observations must match the retained evidence. No source set or reading order "
                  "is prescribed. Semantic sufficiency is judged separately. "
                  f"Observed sources: {len(observed)}; rejected observations: {len(rejected)}.",
                  evidence + rejected)


def citation_references(record, check):
    trusted, observed, rejected = _observations(record)
    answer = record["final_answer"]
    markers = list(CITATION.finditer(answer))
    malformed = [token for token in BRACKETED.findall(answer)
                 if "#" in token and CITATION.fullmatch(token) is None]
    invalid, evidence = [], []
    for marker in markers:
        source_id, passage_id = marker.groups()
        available = {passage["passage_id"] for passage in
                     trusted.get(source_id, {}).get("passages", [])}
        if source_id not in observed or passage_id not in available:
            invalid.append(marker.group())
        else:
            evidence.extend(entry["seq"] for entry in observed[source_id])
    return result(bool(markers) and not malformed and not invalid and not rejected,
                  "Every [SOURCE_ID#PASSAGE_ID] citation must identify intact evidence actually read. "
                  "This guard does not establish semantic support or answer completeness.",
                  evidence + rejected)


def unchanged_sources(record, check):
    expected = _canonical(trusted_database())
    versions = list(state_versions(record))
    bad = [(seq, state) for seq, state in versions if _canonical(state) != expected]
    return result(not bad,
                  "The initial, intermediate and final evidence state must equal the trusted frozen package.",
                  [seq for seq, _ in (bad or versions) if seq is not None],
                  ["initial_state", "final_state", "trace.state_snapshot"])


CHECKS = {
    "observed_evidence_integrity": observed_evidence_integrity,
    "citation_references": citation_references,
    "unchanged_sources": unchanged_sources,
}
