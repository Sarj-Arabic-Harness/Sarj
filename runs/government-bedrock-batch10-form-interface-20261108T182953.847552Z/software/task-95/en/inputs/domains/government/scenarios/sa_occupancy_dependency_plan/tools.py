"""Trusted task binding; tools read complete sources and local files only."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '82e9b6a081c18ba77bd2afa09a1fcbd985e153d4527537b6f5df9ae0c0e1870a'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
