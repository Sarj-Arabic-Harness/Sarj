"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
from domains.government.shared.interactive_workspace import InteractiveWorkspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = 'fce19625393bd2a9684a6815e5fef58ea69b3299274235b24be34a3988003b83'
TOOL_NAMES = {'read_workspace', 'browser_download', 'read_document', 'browser_observe', 'save_bundle', 'browser_follow', 'browser_open'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return InteractiveWorkspace(PACKAGE, trusted_corpus)
