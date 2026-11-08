"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_workspace import CaseWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '5bde85de12cb8190fff66ad95a72180f8ae3c84548c3bb7fb8bf55ace370b164'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseWorkspace(PACKAGE, trusted_corpus)
