"""Read-only search and arbitrary page/line access over complete retained text.

Indexing is independent of the task and private reference answer. Every line
can be read and cited; no former E/L/F/C passage selection is used here.
"""
from copy import deepcopy
import json
from pathlib import Path
import re
import unicodedata

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from . import full_corpus

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
DB_PATH = PACKAGE / "db.json"
TOOLS_PATH = PACKAGE / "tools.json"
TOOL_NAMES = {"list_documents", "search_documents", "read_document"}
METADATA_FIELDS = ("document_id", "title", "url", "media_type", "captured_at_utc", "sha256",
                   "publication_date", "effective_from", "effective_until",
                   "page_count", "page_line_counts")
WINDOW_LINES = 8
WINDOW_STRIDE = 4


def trusted_corpus():
    """Verify whole originals, complete representations and coverage bindings."""
    return full_corpus.load_verified_corpus()


def trusted_database():
    corpus = trusted_corpus()
    expected = {"document_ids": [document["document_id"] for document in corpus["documents"]]}
    actual = json.loads(DB_PATH.read_text(encoding="utf-8"))
    if actual != expected:
        raise RuntimeError("Initial document catalogue differs from the verified complete corpus")
    return deepcopy(expected)


def public_metadata(document):
    return {"document_id": document["document_id"], "title": document["title"],
            "url": document["url"], "media_type": document["media_type"],
            "captured_at_utc": document["captured_at_utc"],
            "sha256": document["original"]["sha256"],
            "publication_date": document.get("publication_date"),
            "effective_from": document.get("effective_from"),
            "effective_until": document.get("effective_until"),
            "page_count": len(document["pages"]),
            "page_line_counts": [len(page["lines"]) for page in document["pages"]]}


def public_window(document, page, start_line, max_lines):
    """Return a caller-selected span of unchanged full-document lines."""
    total = len(page["lines"])
    if start_line > total and not (total == 0 and start_line == 1):
        raise ToolError("NOT_FOUND", "No retained document, page or line range has that address.")
    end_line = min(total, start_line + max_lines - 1)
    return {"document": public_metadata(document), "page": page["page"],
            "total_lines": total, "start_line": start_line, "end_line": end_line,
            "next_line": end_line + 1 if end_line < total else None,
            "lines": [{"line": line, "text": page["lines"][line - 1]}
                      for line in range(start_line, end_line + 1)],
            "extraction_method": page["extraction_method"],
            "human_review_pending": page["human_review_pending"],
            "coverage_notes": deepcopy(page.get("coverage_notes", []))}


def normalize_search(text):
    """Transparent lexical normalization only; returned source text is untouched."""
    text = unicodedata.normalize("NFKC", text).casefold()
    text = "".join(char for char in text if unicodedata.category(char) != "Mn" and char != "ـ")
    text = text.translate(str.maketrans("أإآٱى٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹",
                                      "ااااي01234567890123456789"))
    return text


def query_terms(query):
    return list(dict.fromkeys(re.findall(r"[^\W_]+", normalize_search(query), flags=re.UNICODE)))


def _search(corpus, arguments):
    terms = query_terms(arguments["query"])
    if not terms:
        raise ToolError("INVALID_ARGUMENTS", "Search needs at least one letter or digit.")
    document_id = arguments.get("document_id")
    documents = corpus["documents"]
    if document_id is not None:
        documents = [document for document in documents if document["document_id"] == document_id]
        if not documents:
            raise ToolError("NOT_FOUND", "No retained document, page or line range has that address.")
    matches = []
    # Full coverage: every line belongs to at least one window. The query alone
    # controls inclusion. Corpus/page/start-line order is stable, with no gold
    # answer scores, service-specific words or preferred document ranking.
    for document in documents:
        for page in document["pages"]:
            lines = page["lines"]
            for start in range(0, len(lines), WINDOW_STRIDE):
                text = normalize_search("\n".join(lines[start:start + WINDOW_LINES]))
                if all(term in text for term in terms):
                    matches.append(public_window(document, page, start + 1, WINDOW_LINES))
    offset, limit = arguments.get("offset", 0), arguments.get("limit", 5)
    selected = matches[offset:offset + limit]
    next_offset = offset + len(selected)
    return {"query": arguments["query"], "normalized_terms": terms, "offset": offset,
            "total_matches": len(matches),
            "next_offset": next_offset if next_offset < len(matches) else None,
            "matches": selected}


def execute(state, name, arguments):
    if not isinstance(name, str) or name not in TOOL_NAMES:
        raise ToolError("UNKNOWN_TOOL", "This inquiry offers document listing, searching and reading only.")
    schemas = {tool["name"]: tool for tool in json.loads(TOOLS_PATH.read_text(encoding="utf-8"))}
    if validate(arguments, schemas[name]["parameters"]):
        raise ToolError("INVALID_ARGUMENTS", "Arguments must match the documented fields, types and limits.")
    corpus = trusted_corpus()
    expected = {"document_ids": [document["document_id"] for document in corpus["documents"]]}
    if state != expected or json.loads(DB_PATH.read_text(encoding="utf-8")) != expected:
        raise RuntimeError("Read-only catalogue differs from the complete trusted collection")
    if name == "list_documents":
        return ToolResult({"documents": [public_metadata(document) for document in corpus["documents"]]})
    if name == "search_documents":
        return ToolResult(_search(corpus, arguments))
    document = next((d for d in corpus["documents"]
                     if d["document_id"] == arguments["document_id"]), None)
    if document is None:
        raise ToolError("NOT_FOUND", "No retained document, page or line range has that address.")
    page_number = arguments.get("page", 1)
    page = next((p for p in document["pages"] if p["page"] == page_number), None)
    if page is None:
        raise ToolError("NOT_FOUND", "No retained document, page or line range has that address.")
    return ToolResult(public_window(document, page, arguments.get("start_line", 1),
                                   arguments.get("max_lines", 80)))
