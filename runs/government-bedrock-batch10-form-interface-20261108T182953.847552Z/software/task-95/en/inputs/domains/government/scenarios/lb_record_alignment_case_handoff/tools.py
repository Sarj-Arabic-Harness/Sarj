"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_workspace import CaseWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '5f198ff862daa1573160ca2d0b12f1bcd18785cf6c54fbe49ba3663c6eba5fe7'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseWorkspace(PACKAGE, trusted_corpus)
