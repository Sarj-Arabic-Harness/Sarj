"""Actual retained-source reads and a versioned local guide artifact store.

Government facts never come from the draft state. A guide save validates storage
shape and revision, not semantic correctness; private evaluation handles that.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime.schema import validate
from runtime.types import ToolError, ToolResult

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
SOURCES_PATH = PACKAGE / "sources.json"
TOOLS_PATH = PACKAGE / "tools.json"
SECTION_IDS = ("birth_certificate", "criminal_certificate", "translation", "verification")
TOOL_NAMES = {"list_source_documents", "read_source_document", "read_guide", "save_guide"}
METADATA_FIELDS = ("source_id", "title", "authority", "url", "captured_at_utc", "effective_date")
PASSAGE_FIELDS = ("passage_id", "locator", "text", "method")


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def guide_digest(title, sections):
    """Content hash; revisions identify history while equal content hashes equally."""
    encoded = json.dumps({"title": title, "sections": sections}, ensure_ascii=False,
                         sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def public_metadata(document):
    return {**{field: deepcopy(document[field]) for field in METADATA_FIELDS},
            "sha256": document["evidence"]["sha256"]}


def public_document(document):
    return {**public_metadata(document), "passages": [
        {field: deepcopy(passage[field]) for field in PASSAGE_FIELDS}
        for passage in document["passages"]]}


def verify_capture(document):
    relative = Path(document["evidence"]["path"])
    path = (ROOT / relative).resolve()
    evidence_root = (PACKAGE / "evidence").resolve()
    if relative.is_absolute() or not path.is_relative_to(evidence_root):
        raise RuntimeError("Source capture must stay in this package's evidence directory")
    try:
        content = path.read_bytes()
    except OSError as exc:
        raise RuntimeError("Required retained official source is unavailable") from exc
    evidence = document["evidence"]
    if (hashlib.sha256(content).hexdigest() != evidence["sha256"] or
            ("bytes" in evidence and len(content) != evidence["bytes"])):
        raise RuntimeError("Retained official source failed integrity verification")


def trusted_sources():
    """Read the trusted package collection, never agent/state-provided source text."""
    data = _read(SOURCES_PATH)
    documents = data.get("documents")
    if not isinstance(documents, list) or not documents:
        raise RuntimeError("Retained source collection requires documents")
    source_ids = [document["source_id"] for document in documents]
    if len(source_ids) != len(set(source_ids)):
        raise RuntimeError("Retained source identifiers must be unique")
    for document in documents:
        passages = document["passages"]
        ids = [passage["passage_id"] for passage in passages]
        if not passages or len(ids) != len(set(ids)):
            raise RuntimeError("Retained passage identifiers must be unique")
        public_document(document)
        verify_capture(document)
    return data


def _catalog():
    return {tool["name"]: tool for tool in _read(TOOLS_PATH)}


def _guide(state):
    """Reject corrupt local history; edits are append-only and content-hashed."""
    if not isinstance(state, dict) or set(state) != {"guide"}:
        raise RuntimeError("Local artifact state has an invalid shape")
    guide = state["guide"]
    if not isinstance(guide, dict) or set(guide) != {"revision", "versions"}:
        raise RuntimeError("Local guide state has an invalid shape")
    if (type(guide["revision"]) is not int or not isinstance(guide["versions"], list)
            or guide["revision"] != len(guide["versions"])):
        raise RuntimeError("Local guide revision/history is inconsistent")
    schema = _catalog()["save_guide"]["parameters"]
    for revision, version in enumerate(guide["versions"], 1):
        if not isinstance(version, dict) or set(version) != {"revision", "title", "sections", "sha256"}:
            raise RuntimeError("Local guide snapshot has an invalid shape")
        if type(version["revision"]) is not int or version["revision"] != revision:
            raise RuntimeError("Local guide revisions are not contiguous")
        values = {"expected_revision": revision - 1, "title": version["title"], "sections": version["sections"]}
        if (validate(values, schema) or not version["title"].strip() or
                any(not content.strip() for content in version["sections"].values())):
            raise RuntimeError("Local guide snapshot content has an invalid shape")
        if version["sha256"] != guide_digest(version["title"], version["sections"]):
            raise RuntimeError("Local guide snapshot failed integrity verification")
    return guide


def render_guide(version):
    """Human-readable export of the actual saved version, with no generated facts."""
    labels = {"birth_certificate": "شهادة الميلاد", "criminal_certificate": "صحيفة الحالة الجنائية",
              "translation": "الترجمة", "verification": "ما يحتاج إلى تحقق"}
    return "# " + version["title"] + "\n\n" + "\n\n".join(
        "## " + labels[key] + "\n\n" + version["sections"][key]
        for key in SECTION_IDS) + "\n"


def execute(state, name, arguments):
    if not isinstance(name, str) or name not in TOOL_NAMES:
        raise ToolError("UNKNOWN_TOOL", "This tool is not offered.")
    if validate(arguments, _catalog()[name]["parameters"]):
        raise ToolError("INVALID_ARGUMENTS", "Arguments must match the documented fields, types and limits.")
    if (name == "read_source_document" and not arguments["source_id"].strip()) or (
            name == "save_guide" and (not arguments["title"].strip() or
                                      any(not value.strip() for value in arguments["sections"].values()))):
        raise ToolError("INVALID_ARGUMENTS", "Text fields must contain non-whitespace content.")
    if name in {"list_source_documents", "read_source_document"}:
        documents = trusted_sources()["documents"]
        if name == "list_source_documents":
            return ToolResult({"documents": [public_metadata(document) for document in documents]})
        selected = [document for document in documents if document["source_id"] == arguments["source_id"]]
        if not selected:
            raise ToolError("NOT_FOUND", "No retained source has that identifier.")
        return ToolResult(public_document(selected[0]))
    guide = _guide(state)
    if name == "read_guide":
        if not guide["versions"]:
            return ToolResult({"revision": 0, "title": None, "sections": None, "sha256": None})
        return ToolResult(deepcopy(guide["versions"][-1]))
    if arguments["expected_revision"] != guide["revision"]:
        raise ToolError("CONFLICT", "The expected revision is stale; inspect the current local guide before revising it.")
    version = {"revision": guide["revision"] + 1, "title": arguments["title"],
               "sections": deepcopy(arguments["sections"]),
               "sha256": guide_digest(arguments["title"], arguments["sections"])}
    guide["versions"].append(version)
    guide["revision"] = version["revision"]
    return ToolResult({"revision": version["revision"], "sha256": version["sha256"],
                       "storage": "local_draft"}, committed=True)
