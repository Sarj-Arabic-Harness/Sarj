"""Only declared retained originals and actual local artifacts are public."""
from pathlib import Path
from domains.government.shared.workspace import load_corpus, Workspace
from domains.government.shared.interactive_workspace import InteractiveWorkspace
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '61c954279b6c04e0315cc8e99c6262410a1b92dbe0adf58bae6756b4d33b80b6'
TOOL_NAMES = {'read_workspace', 'browser_download', 'read_document', 'browser_observe', 'save_bundle', 'browser_follow', 'browser_open'}
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return InteractiveWorkspace(PACKAGE, trusted_corpus)
