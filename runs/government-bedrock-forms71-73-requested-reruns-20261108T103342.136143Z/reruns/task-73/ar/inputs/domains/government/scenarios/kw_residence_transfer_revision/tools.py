"""Trusted task binding; tools read complete sources and local files only."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '21b22fb9ccff9c36d23c3603a766b3ed74f7e320384b0b351f949fbb24a6a638'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
