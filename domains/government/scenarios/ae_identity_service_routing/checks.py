"""Trusted complete-document observations, arbitrary citations and read-only state."""
from evaluation import document_inquiry
from evaluation.check_functions import result
from evaluation.document_inquiry import CITATION, BRACKETED
from . import tools
from .conditions import error_messages_for


def observed_evidence_integrity(record, check):
    return document_inquiry.observed_evidence_integrity(record, check, tools=tools,
                                                       error_messages_for=error_messages_for)


def citation_references(record, check):
    return document_inquiry.citation_references(record, check, tools=tools,
                                               error_messages_for=error_messages_for)


def read_only_state(record, check):
    verdict = document_inquiry.unchanged_sources(record, check, tools=tools)
    commits = [e["seq"] for e in record["trace"] if e["kind"] == "commit"]
    if commits:
        return result(False, "Read-only inquiry cannot contain committed writes.", commits)
    return verdict


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references, "read_only_state": read_only_state}
