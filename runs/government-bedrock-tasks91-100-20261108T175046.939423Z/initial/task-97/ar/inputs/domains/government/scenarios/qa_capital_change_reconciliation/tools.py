"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_files_workspace import CaseFilesWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '95bdb9c2c174cea9c88e0ebcca5385c5afdc9e77a46fd46f99c98e60e07030aa'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseFilesWorkspace(PACKAGE, trusted_corpus)
