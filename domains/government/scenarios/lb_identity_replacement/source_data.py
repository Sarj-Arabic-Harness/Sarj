"""Verified complete-document access and importable original-file bindings.

All source lines are searchable/readable; no question-specific passages are
public. Source/file corruption is infrastructure failure, never replacement text.
"""
from copy import deepcopy
import json
from pathlib import Path

from runtime import document_tools
from runtime.types import ToolError, ToolResult
from . import full_corpus

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
SOURCES_PATH = PACKAGE / "full_sources.json"
DATABASE_PATH = PACKAGE / "db.json"
CATALOG_PATH = PACKAGE / "document_catalog.json"
TOOLS_PATH = PACKAGE / "tools.json"
FILE_CATALOG_PATH = PACKAGE / "file_catalog.json"
TOOL_NAMES = document_tools.TOOL_NAMES | {"import_source_file", "read_packet", "save_packet"}
FILE_BINDINGS = {
    "LB-FILE-DGCS-IDENTIFICATION": "LB-SRC-DGCS-IDENTIFICATION-FORM",
    "LB-FILE-DGCS-COLLECTION": "LB-SRC-DGCS-COLLECTION-FORM",
    "LB-FILE-DGCS-FINGERPRINT-INABILITY": "LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM",
    "LB-FILE-DGCS-FINGERPRINT-VERIFICATION": "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM",
}


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def trusted_corpus():
    return full_corpus.load_verified_corpus()


def file_catalog(corpus=None):
    corpus = trusted_corpus() if corpus is None else corpus
    documents = {document["document_id"]: document for document in corpus["documents"]}
    expected = []
    for file_id, document_id in FILE_BINDINGS.items():
        document = documents[document_id]
        expected.append({"file_id": file_id, "source_id": document_id,
                         "title": document["title"], "url": document["url"],
                         "media_type": document["media_type"],
                         "bytes": document["original"]["bytes"],
                         "sha256": document["original"]["sha256"],
                         "captured_at_utc": document["captured_at_utc"]})
    if _read(FILE_CATALOG_PATH) != {"files": expected}:
        raise RuntimeError("Original PDF file catalogue differs from the complete verified corpus")
    return expected


def trusted_database():
    corpus = trusted_corpus()
    expected = {"document_ids": [document["document_id"] for document in corpus["documents"]],
                "workspace": {"attachments": [], "packet_revisions": [], "current_revision": 0}}
    if (_read(DATABASE_PATH) != expected or _read(CATALOG_PATH) != {"document_ids": expected["document_ids"]}):
        raise RuntimeError("Initial DGCS preparation workspace differs from this task")
    file_catalog(corpus)
    return deepcopy(expected)


def read_documents(state, name, arguments):
    """Use identical generic search/read, with discoverable original-file IDs."""
    projection = {"document_ids": deepcopy(state["document_ids"])}
    result = document_tools.execute(projection, name, arguments,
                                    corpus_loader=trusted_corpus, db_path=CATALOG_PATH,
                                    tools_path=TOOLS_PATH)
    by_document = {document_id: file_id for file_id, document_id in FILE_BINDINGS.items()}
    def add_file_id(metadata):
        metadata["file_id"] = by_document.get(metadata["document_id"])
    if name == "list_documents":
        for document in result.data["documents"]:
            add_file_id(document)
    elif name == "read_document":
        add_file_id(result.data["document"])
    else:
        for window in result.data["matches"]:
            add_file_id(window["document"])
    return result


def source_file(file_id):
    """Return verified immutable file metadata and its actual original path."""
    corpus = trusted_corpus()
    documents = {document["document_id"]: document for document in corpus["documents"]}
    for file in file_catalog(corpus):
        if file["file_id"] == file_id:
            return deepcopy(file), ROOT / documents[file["source_id"]]["original"]["path"]
    raise ToolError("NOT_FOUND", "No retained file has that identifier; no state change.")
