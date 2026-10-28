"""Evidence-integrity guards; source entailment remains a separate human rubric.

A citation marker proves a reference to observed evidence, not that the evidence
supports the surrounding sentence. Expected content comes from this package,
never from model-provided source claims or an altered recorded initial state.
"""
import json
import re

from evaluation.check_functions import calls, entries, result, successful_results, state_versions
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
    final_seq = finals[0]["seq"] if finals else float("inf")
    observed, rejected = {}, []
    for entry in successful_results(record, "read_source_document"):
        payload = entry["payload"]
        value = payload["result"]
        call = read_calls[payload["call_id"]]
        arguments = call["payload"].get("arguments")
        source_id = value.get("source_id")
        if (entry["seq"] >= final_seq or not isinstance(arguments, dict) or
                arguments != {"source_id": source_id} or source_id not in trusted or
                _canonical(value) != _canonical(trusted[source_id])):
            rejected.append(entry["seq"])
            continue
        observed.setdefault(source_id, []).append(entry)
    return trusted, observed, rejected


def required_source_observations(record, check):
    trusted, observed, rejected = _observations(record)
    missing, evidence = [], []
    for requirement in check["expected"]["sources"]:
        source_id = requirement["source_id"]
        if source_id not in trusted:
            raise ValueError("Required government source is not in the trusted package")
        available = {passage["passage_id"] for passage in trusted[source_id]["passages"]}
        if not set(requirement["passage_ids"]) <= available:
            raise ValueError("Required government passage is not in the trusted package")
        if source_id not in observed:
            missing.append(source_id)
        else:
            evidence.extend(entry["seq"] for entry in observed[source_id])
    return result(not missing and not rejected,
                  "Required source passages must be observed intact before the final answer; "
                  f"missing sources: {', '.join(missing) or 'none'}; rejected observations: {len(rejected)}.",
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
    "required_source_observations": required_source_observations,
    "citation_references": citation_references,
    "unchanged_sources": unchanged_sources,
}
