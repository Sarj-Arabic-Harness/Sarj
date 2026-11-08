"""Generic case operations; no private answer or field mapping imports."""
from pathlib import Path
from domains.government.shared.case_files_workspace import CaseFilesWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '6a9872285e3ec2b8631b6c5990514f25d95a3a6378228bad5b9f68bd3d4d0a84'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return CaseFilesWorkspace(PACKAGE, trusted_corpus)
