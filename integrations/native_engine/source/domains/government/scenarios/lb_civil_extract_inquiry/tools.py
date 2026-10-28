"""Read-only access to retained DGCS evidence, with verified original bytes.

The tool interface accepts source identifiers, never filesystem paths or URLs.
Passages are attributed extractions/transcriptions, not replacement originals.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime.types import ToolError, ToolResult


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
DB_PATH = PACKAGE / "db.json"
METADATA_FIELDS = (
    "source_id", "title", "url", "captured_at_utc", "sha256",
    "publication_date", "effective_from", "effective_until",
)
PASSAGE_FIELDS = ("passage_id", "locator", "text", "extraction_method")


def trusted_database():
    """Load package-owned evidence rather than trusting a recorded answer/state."""
    data = json.loads(DB_PATH.read_text(encoding="utf-8"))
    documents = data.get("documents")
    if not isinstance(documents, list) or not documents:
        raise ValueError("Government evidence database requires documents")
    ids = [document["source_id"] for document in documents]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate government source identifier")
    for document in documents:
        passages = document["passages"]
        passage_ids = [passage["passage_id"] for passage in passages]
        if not passages or len(passage_ids) != len(set(passage_ids)):
            raise ValueError("Source passages require unique identifiers")
        public_document(document)
    return data


def public_metadata(document):
    return {field: deepcopy(document[field]) for field in METADATA_FIELDS}


def public_document(document):
    return {
        **public_metadata(document),
        "passages": [{field: deepcopy(passage[field]) for field in PASSAGE_FIELDS}
                     for passage in document["passages"]],
    }


def verify_capture(document):
    """Missing/corrupt resources are infrastructure errors, not agent mistakes."""
    relative = Path(document["capture_path"])
    path = (ROOT / relative).resolve()
    if relative.is_absolute() or not path.is_relative_to(ROOT.resolve()):
        raise RuntimeError("Source capture must stay inside the selected checkout")
    try:
        content = path.read_bytes()
    except OSError as exc:
        raise RuntimeError("Required retained government source is unavailable") from exc
    if (len(content) != document["byte_count"] or
            hashlib.sha256(content).hexdigest() != document["sha256"]):
        raise RuntimeError("Retained government source failed integrity verification")


def _source(state, source_id, trusted):
    expected = trusted[source_id]
    candidates = [document for document in state.get("documents", [])
                  if document.get("source_id") == source_id]
    if len(candidates) != 1:
        raise RuntimeError("Frozen government source state is missing or ambiguous")
    current = candidates[0]
    if (public_document(current) != public_document(expected) or
            current.get("capture_path") != expected["capture_path"] or
            current.get("byte_count") != expected["byte_count"]):
        raise RuntimeError("Frozen government source state differs from the trusted package")
    verify_capture(expected)
    return expected


def execute(state, name, arguments):
    if name not in {"list_source_documents", "read_source_document"}:
        raise ToolError("UNKNOWN_TOOL", "This inquiry offers source listing and reading only.")
    required = set() if name == "list_source_documents" else {"source_id"}
    if (not isinstance(arguments, dict) or set(arguments) != required or
            (required and (type(arguments["source_id"]) is not str or
                           not arguments["source_id"].strip()))):
        raise ToolError("INVALID_ARGUMENTS", "Use exactly the documented source-tool arguments.")
    trusted = {document["source_id"]: document
               for document in trusted_database()["documents"]}
    if name == "list_source_documents":
        documents = [public_metadata(_source(state, source_id, trusted))
                     for source_id in trusted]
        return ToolResult({"documents": documents})
    source_id = arguments["source_id"]
    if source_id not in trusted:
        raise ToolError("NOT_FOUND", "No retained source has that identifier.")
    return ToolResult(public_document(_source(state, source_id, trusted)))
