"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_files_workspace import CaseFilesWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '69dcb1629d17373d2667319f0518ed092b347be847ce21139663bb014c3cdb6d'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseFilesWorkspace(PACKAGE, trusted_corpus)
