"""Read-only, category-preserving access to byte-verified official UAE captures.

All passages come from retained HTML and pass structural verification before
exposure. Missing or corrupt evidence is infrastructure failure, never a
generated substitute or an ordinary missing-source response.
"""
from copy import deepcopy
import json
from pathlib import Path

from runtime.schema import validate
from runtime.types import ToolError, ToolResult

from . import verify_sources

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
SOURCES_PATH = PACKAGE / "sources.json"
DATABASE_PATH = PACKAGE / "db.json"
TOOLS_PATH = PACKAGE / "tools.json"
TOOL_NAMES = {"list_source_documents", "read_source_document"}
METADATA_FIELDS = ("source_id", "title", "url", "authority", "language",
                   "captured_at_utc", "effective_date")
PASSAGE_FIELDS = ("passage_id", "heading", "category", "text")
CATEGORY_FIELDS = ("value", "label")

# These identities and byte digests bind task version 1.0 to the frozen captures.
# The editable map cannot bless changed evidence by replacing its own digest.
SOURCE_CAPTURES = {
    "AE-SRC-UAE-IDENTITY": (
        "uae_emirates_id_20261025.html", 98063,
        "22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17", 6),
    "AE-SRC-ICP-ID-REPLACEMENT": (
        "icp_replacement_20261025.html", 616068,
        "83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef", 6),
    "AE-SRC-ICP-ID-RENEWAL": (
        "icp_renewal_20261025.html", 624468,
        "93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef", 8),
}


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def public_metadata(document):
    """Fixed whitelist: private notes, DOM selectors and paths cannot leak."""
    return {field: deepcopy(document[field]) for field in METADATA_FIELDS}


def public_document(document):
    return {**public_metadata(document), "passages": [
        {**{field: deepcopy(passage[field]) for field in PASSAGE_FIELDS},
         "category_evidence": [
             {field: deepcopy(category[field]) for field in CATEGORY_FIELDS}
             for category in passage["category_evidence"]]}
        for passage in document["passages"]]}


def trusted_sources():
    """Authenticate the complete collection, then return its private source map."""
    data = _read(SOURCES_PATH)
    documents = data.get("documents")
    if (not isinstance(documents, list) or
            [document.get("source_id") for document in documents] != list(SOURCE_CAPTURES)):
        raise RuntimeError("Retained source collection differs from this task revision")
    for document in documents:
        filename, byte_count, digest, passage_count = SOURCE_CAPTURES[document["source_id"]]
        evidence = document["evidence"]
        relative = Path(evidence["path"])
        expected = (PACKAGE / "evidence" / filename).resolve()
        if relative.is_absolute() or ".." in relative.parts or (ROOT / relative).resolve() != expected:
            raise RuntimeError("Source capture must bind its retained package evidence")
        if (evidence["bytes"], evidence["sha256"]) != (byte_count, digest):
            raise RuntimeError("Source capture metadata differs from the frozen official bytes")
        if [passage["passage_id"] for passage in document["passages"]] != [
                f"P{number}" for number in range(1, passage_count + 1)]:
            raise RuntimeError("Retained passage collection is incomplete or reordered")
        public_document(document)
    # Verifies full node quotations, headings and categories against actual DOM;
    # reading a hash alone would miss changed map text or erased applicant scope.
    verified = verify_sources.verify(SOURCES_PATH, root=ROOT, source_map=data)
    if (verified["documents_verified"], verified["passages_verified"],
            verified["category_bindings_verified"]) != (3, 20, 8):
        raise RuntimeError("Retained source coverage differs from this task revision")
    return data


def trusted_database():
    """The state contains only fixed source identities, never source content."""
    state = _read(DATABASE_PATH)
    if state != {"source_ids": list(SOURCE_CAPTURES)}:
        raise RuntimeError("Read-only source database differs from this task revision")
    return state


def execute(state, name, arguments):
    if not isinstance(name, str) or name not in TOOL_NAMES:
        raise ToolError("UNKNOWN_TOOL", "This tool is not offered; no state change.")
    catalog = {tool["name"]: tool for tool in _read(TOOLS_PATH)}
    if validate(arguments, catalog[name]["parameters"]):
        raise ToolError("INVALID_ARGUMENTS", "Arguments must match the documented fields and types; no state change.")
    if state != trusted_database():
        raise RuntimeError("Read-only source database state was changed")
    documents = trusted_sources()["documents"]
    if name == "list_source_documents":
        return ToolResult({"documents": [public_metadata(document) for document in documents]})
    for document in documents:
        if document["source_id"] == arguments["source_id"]:
            return ToolResult(public_document(document))
    raise ToolError("NOT_FOUND", "No retained source has that identifier; no state change.")
