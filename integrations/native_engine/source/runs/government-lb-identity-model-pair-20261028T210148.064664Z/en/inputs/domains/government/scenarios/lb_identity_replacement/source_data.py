"""Verified, neutral projections of the frozen DGCS source collection.

Only actual retained originals and explicitly pending selected PDF quotations
are exposed. Missing or corrupt evidence is infrastructure failure, never an
ordinary NOT_FOUND result or a generated substitute.
"""
from copy import deepcopy
import json
from pathlib import Path

from runtime.types import ToolError
from . import verify_sources

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
SOURCES_PATH = PACKAGE / "sources.json"
DATABASE_PATH = PACKAGE / "db.json"
TOOLS_PATH = PACKAGE / "tools.json"
TOOL_NAMES = {"list_source_documents", "read_source_document", "import_source_file",
              "read_packet", "save_packet"}
DOCUMENT_FIELDS = ("source_id", "title", "url", "authority", "language", "media_type",
                   "captured_at_utc", "effective_date", "file_id")
PASSAGE_FIELDS = ("passage_id", "heading", "text", "page", "table", "source_links",
                  "linked_files", "extraction_method")
FILE_FIELDS = ("file_id", "source_id", "title", "url", "media_type", "bytes", "sha256")
SOURCE_IDS = tuple(verify_sources.CAPTURES)
FILE_IDS = ("LB-FILE-DGCS-IDENTIFICATION", "LB-FILE-DGCS-COLLECTION",
            "LB-FILE-DGCS-FINGERPRINT-INABILITY", "LB-FILE-DGCS-FINGERPRINT-VERIFICATION")


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def trusted_sources():
    """Validate original bytes and all mapped quotes before exposing this map."""
    data = _read(SOURCES_PATH)
    result = verify_sources.verify(SOURCES_PATH, root=ROOT, source_map=data)
    if (result["documents_verified"], result["html_passages_structurally_verified"],
            result["pdf_passages_frozen_not_semantically_verified"], result["official_files_verified"]) != (6, 9, 12, 4):
        raise RuntimeError("Retained DGCS collection differs from this task revision")
    # HTML has no importable original file in this PDF-only workspace contract.
    # This field is not part of the HTML quotation and needs its own binding.
    for document in data["documents"][:2]:
        if document.get("file_id") is not None:
            raise RuntimeError("HTML metadata must not invent an importable file")
    return data


def trusted_database():
    expected = {"source_ids": list(SOURCE_IDS), "workspace": {
        "attachments": [], "packet_revisions": [], "current_revision": 0}}
    if _read(DATABASE_PATH) != expected:
        raise RuntimeError("Initial DGCS preparation workspace differs from this task revision")
    return deepcopy(expected)


def public_metadata(document):
    return {field: deepcopy(document.get(field)) for field in DOCUMENT_FIELDS}


def public_document(document, files=None):
    """Allowlist original content, preserving hrefs separate from file IDs."""
    if files is None:
        files = trusted_sources()["files"]
    result = public_metadata(document)
    by_url = {file["url"]: file for file in files}
    result["passages"] = []
    for passage in document["passages"]:
        table = passage.get("table")
        original_links = passage.get("source_links", [])
        method = passage["extraction_method"]
        if method == "AI_visual_transcription":
            if passage["human_review"] != "pending":
                raise RuntimeError("Unexpected PDF transcription review status")
            method = "AI_visual_transcription_selected_passages_human_review_pending"
        result["passages"].append({
            "passage_id": passage["passage_id"], "heading": passage["heading"],
            "text": passage["text"], "page": passage.get("page"),
            "table": None if table is None else {
                "headers": deepcopy(table["columns"]), "rows": deepcopy(table["rows"])},
            "source_links": [{"label": link["label"], "url": link["url"]}
                             for link in original_links],
            "linked_files": [{key: deepcopy(by_url[link["url"]][key]) for key in FILE_FIELDS}
                             for link in original_links if link["url"] in by_url],
            "extraction_method": method,
        })
    return result


def source_catalog():
    data = trusted_sources()
    return {"documents": [public_metadata(document) for document in data["documents"]]}


def read_source_document(source_id):
    data = trusted_sources()
    for document in data["documents"]:
        if document["source_id"] == source_id:
            return public_document(document, data["files"])
    raise ToolError("NOT_FOUND", "No retained source has that identifier; no state change.")


def source_file(file_id):
    """Return verified immutable file metadata and its actual original path."""
    data = trusted_sources()
    documents = {document["source_id"]: document for document in data["documents"]}
    for file in data["files"]:
        if file["file_id"] == file_id:
            path = ROOT / documents[file["source_id"]]["evidence"]["path"]
            return deepcopy(file), path
    raise ToolError("NOT_FOUND", "No retained file has that identifier; no state change.")
