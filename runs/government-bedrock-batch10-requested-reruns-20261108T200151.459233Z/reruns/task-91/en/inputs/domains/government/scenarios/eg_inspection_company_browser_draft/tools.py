"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_files_workspace import CaseFilesWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '5f6400e654d5cf9c0935b562860b60d9da113123eb49b6129ab96cf4ca7a3ca4'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseFilesWorkspace(PACKAGE, trusted_corpus)
