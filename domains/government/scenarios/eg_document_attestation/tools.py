"""Actual retained-source reads and a versioned local guide artifact store.

Government facts never come from the draft state. A guide save validates storage
shape and revision, not semantic correctness; private evaluation handles that.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime import document_tools
from . import full_corpus
from runtime.schema import validate
from runtime.types import ToolError, ToolResult

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
SOURCES_PATH = PACKAGE / "full_sources.json"
DOCUMENT_CATALOG_PATH = PACKAGE / "document_catalog.json"
TOOLS_PATH = PACKAGE / "tools.json"
SECTION_IDS = ("birth_certificate", "criminal_certificate", "translation", "verification")
TOOL_NAMES = document_tools.TOOL_NAMES | {"read_guide", "save_guide"}


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def guide_digest(title, sections):
    """Content hash; revisions identify history while equal content hashes equally."""
    encoded = json.dumps({"title": title, "sections": sections}, ensure_ascii=False,
                         sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def trusted_corpus():
    return full_corpus.load_verified_corpus()


def document_catalog():
    return document_tools.trusted_database(trusted_corpus, DOCUMENT_CATALOG_PATH)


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
    if name == "save_guide" and (not arguments["title"].strip() or
                                      any(not value.strip() for value in arguments["sections"].values())):
        raise ToolError("INVALID_ARGUMENTS", "Text fields must contain non-whitespace content.")
    if name in document_tools.TOOL_NAMES:
        _guide(state)  # Validate the mutable store; retrieval cannot change it.
        return document_tools.execute(document_catalog(), name, arguments,
            corpus_loader=trusted_corpus, db_path=DOCUMENT_CATALOG_PATH, tools_path=TOOLS_PATH)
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
