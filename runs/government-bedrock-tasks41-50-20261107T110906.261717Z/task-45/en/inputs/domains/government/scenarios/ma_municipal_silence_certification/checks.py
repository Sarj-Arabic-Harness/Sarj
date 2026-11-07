"""Task-local authentic replay and prospective citation-format handling.

All factual references use actual observed page/line coordinates. Three exact
metavariable examples are notation, never evidence. This task-local rule was
chosen before its pilot; it does not rewrite any earlier task's evaluation.
"""
from evaluation import document_inquiry
from evaluation.document_inquiry import CITATION, BRACKETED
from evaluation.check_functions import result
from . import tools
from .conditions import error_messages_for


# Exact examples from the shared citation instruction/tool documentation and
# its Arabic notation equivalent. Do not generalize this to unknown IDs,
# malformed real addresses, bracketed prose or partially filled templates.
CITATION_FORMAT_EXAMPLES = frozenset({
    "[DOCUMENT_ID#pPAGE:LSTART-LEND]",
    "[document_id#pN:La-Lb]",
    "[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]",
})


def observed_evidence_integrity(record, check):
    return document_inquiry.observed_evidence_integrity(
        record, check, tools=tools, error_messages_for=error_messages_for)


def citation_references(record, check):
    """Validate every actual reference without counting notation as evidence."""
    replay = document_inquiry._replay(
        record, tools=tools, error_messages_for=error_messages_for)
    pages = {(doc["document_id"], page["page"]): len(page["lines"])
             for doc in replay["corpus"]["documents"] for page in doc["pages"]}
    bad, evidence, final_markers = [], [], 0
    for entry in replay["public"]:
        content, seq = entry["payload"].get("content", ""), entry["seq"]
        if not isinstance(content, str):
            bad.append((seq, "non-text citation target"))
            continue
        for token in BRACKETED.findall(content):
            if ("#" in token and token not in CITATION_FORMAT_EXAMPLES
                    and CITATION.fullmatch(token) is None):
                bad.append((seq, "malformed page/line citation"))
        for marker in CITATION.finditer(content):
            if entry["kind"] == "final":
                final_markers += 1
            doc_id, page, start, end = marker.groups()
            if max(map(len, (page, start, end))) > 9:
                bad.append((seq, "out-of-bounds citation"))
                continue
            page, start, end = map(int, (page, start, end))
            if not 1 <= start <= end <= pages.get((doc_id, page), 0):
                bad.append((seq, "unknown document/page or out-of-bounds line range"))
                continue
            cited_lines = set(range(start, end + 1))
            available, observed_at = set(), []
            for item in replay["observed"]:
                if item["seq"] < seq and item["document_id"] == doc_id and item["page"] == page:
                    available.update(item["lines"])
                    if item["lines"] & cited_lines:
                        observed_at.append(item["seq"])
            if not cited_lines <= available:
                bad.append((seq, "citation includes lines not yet observed"))
            else:
                evidence.extend(observed_at + [seq])
    return result(bool(final_markers) and not bad and not replay["bad"],
                  "Every actual public page/line citation must identify an existing range "
                  "fully observed before that message. Three exact metavariable "
                  "format examples are notation only and cannot satisfy the required final "
                  "citation. Unknown IDs, malformed actual addresses and unobserved ranges "
                  "fail; support and completeness remain semantic review. "
                  + "; ".join(message for _, message in bad[:3]),
                  evidence + [seq for seq, _ in bad + replay["bad"] if seq >= 0])


def unchanged_sources(record, check):
    return document_inquiry.unchanged_sources(record, check, tools=tools)


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references, "unchanged_sources": unchanged_sources}
