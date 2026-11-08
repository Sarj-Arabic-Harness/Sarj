"""Task-local binding of authentic replay and arbitrary observed-range checks."""
from evaluation import document_inquiry
from evaluation.document_inquiry import CITATION, BRACKETED
from . import tools
from .conditions import error_messages_for


def observed_evidence_integrity(record, check):
    return document_inquiry.observed_evidence_integrity(
        record, check, tools=tools, error_messages_for=error_messages_for)


def citation_references(record, check):
    return document_inquiry.citation_references(
        record, check, tools=tools, error_messages_for=error_messages_for)


def unchanged_sources(record, check):
    return document_inquiry.unchanged_sources(record, check, tools=tools)


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references, "unchanged_sources": unchanged_sources}
