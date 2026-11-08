"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_workspace import CaseWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '5193eb1b69bc9ffe5b20082caf05fb716646d286a4d99f6dd0f2c8eca7fbe3d7'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseWorkspace(PACKAGE, trusted_corpus)
