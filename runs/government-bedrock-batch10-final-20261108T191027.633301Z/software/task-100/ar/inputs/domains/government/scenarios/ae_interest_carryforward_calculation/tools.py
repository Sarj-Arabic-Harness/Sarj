"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '69fe9047fd18bf425f02b26151cfab9b9fc887b3e4de61aa89c8f416f5fa7718'
TOOL_NAMES = {'read_workspace', 'read_document', 'search_documents', 'inspect_workbook', 'list_documents', 'save_bundle'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return Workspace(PACKAGE, trusted_corpus)
