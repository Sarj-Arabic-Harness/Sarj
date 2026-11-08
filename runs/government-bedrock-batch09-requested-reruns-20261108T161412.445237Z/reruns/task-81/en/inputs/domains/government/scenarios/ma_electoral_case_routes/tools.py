"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_workspace import CaseWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '64d4fa9e66cb1e3eb7fad39cad7411ea1e892f125a64d2f258a43662f29040b9'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseWorkspace(PACKAGE, trusted_corpus)
