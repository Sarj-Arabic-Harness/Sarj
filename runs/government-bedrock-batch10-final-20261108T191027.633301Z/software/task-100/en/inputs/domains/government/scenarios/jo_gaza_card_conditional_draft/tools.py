"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_files_workspace import CaseFilesWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = 'bc28e3880575214064c4dac39535bdbc973fe98c04475107a646fa73361dea72'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseFilesWorkspace(PACKAGE, trusted_corpus)
