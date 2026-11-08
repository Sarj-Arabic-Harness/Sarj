"""Shared tools access complete retained resources, never private references."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '53a2656ac8754eff0cff7746836b1cd7c8e703ee50702a47d37b016565728d2f'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
