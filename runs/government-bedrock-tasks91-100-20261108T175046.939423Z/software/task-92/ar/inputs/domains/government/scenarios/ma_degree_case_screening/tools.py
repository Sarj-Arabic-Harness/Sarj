"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_workspace import CaseWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = 'a32ffb9fdf1d3ff529a2a43c685a76ca43c03a8f7875ca71c4f67943eee28e40'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseWorkspace(PACKAGE, trusted_corpus)
