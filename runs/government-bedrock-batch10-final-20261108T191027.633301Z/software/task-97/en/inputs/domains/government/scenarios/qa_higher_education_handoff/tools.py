"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
from domains.government.shared.interactive_workspace import InteractiveWorkspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '4f311a17041da81fa9471d21ae61aee24fefd6367e8ed713398160c4c99a18f3'
TOOL_NAMES = {'read_workspace', 'read_document', 'finish_session', 'search_documents', 'list_documents', 'save_bundle', 'ask_user'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return InteractiveWorkspace(PACKAGE, trusted_corpus)
