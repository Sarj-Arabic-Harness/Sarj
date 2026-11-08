"""Shared tools access complete retained resources, never private references."""
from pathlib import Path
from domains.government.shared.workspace import Workspace, load_corpus, TOOL_NAMES
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '8a0818f9269ed968d5f0b783e57afda18d86281bcbcccb68bc63c032ecfbc6c9'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
