"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '7ec572af3bde6a3d80b1e2601958794bef5e367fd05f81e513a8d09b22b08b73'
TOOL_NAMES = {'read_workspace', 'read_document', 'search_documents', 'inspect_workbook', 'list_documents', 'save_bundle'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
