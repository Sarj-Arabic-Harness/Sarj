"""Task-local source binding for shared complete-document retrieval."""
from pathlib import Path
from runtime import document_tools
from runtime.document_tools import (
    TOOL_NAMES, WINDOW_LINES, WINDOW_STRIDE, public_metadata, public_window,
    normalize_search, query_terms, _search,
)
from . import full_corpus

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
DB_PATH = PACKAGE / "db.json"
TOOLS_PATH = PACKAGE / "tools.json"


def trusted_corpus():
    return full_corpus.load_verified_corpus()


def trusted_database():
    return document_tools.trusted_database(trusted_corpus, DB_PATH)


def execute(state, name, arguments):
    return document_tools.execute(state, name, arguments, corpus_loader=trusted_corpus,
                                  db_path=DB_PATH, tools_path=TOOLS_PATH)
