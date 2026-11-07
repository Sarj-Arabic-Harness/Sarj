"""Trusted task binding; tools read complete sources and local files only."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '5ac09e7890622d37adbc8f1d7f3a7a0f275a0f1df88abacdf766a5dbc4b99913'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
