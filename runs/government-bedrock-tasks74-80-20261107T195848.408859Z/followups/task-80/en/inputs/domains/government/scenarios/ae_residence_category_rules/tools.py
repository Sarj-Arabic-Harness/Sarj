"""Trusted task binding; tools read complete sources and local files only."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = 'ce75ed3d1a52f7b235cce3e9d730ab99f734f231cf9e9727abdb7b8468a91ee0'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
