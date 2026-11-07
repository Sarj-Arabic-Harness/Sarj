"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = 'a8242b93eaa1feaa911727f702dd6680eb94abd4f97a385fb27000bea179c464'
TOOL_NAMES = {'read_workspace', 'read_document', 'search_documents', 'inspect_workbook', 'list_documents', 'save_bundle'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
