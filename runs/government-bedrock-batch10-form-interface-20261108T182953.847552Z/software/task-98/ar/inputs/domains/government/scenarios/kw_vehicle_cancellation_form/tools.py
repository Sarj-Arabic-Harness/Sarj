"""Generic form operations; private references are never loaded."""
from pathlib import Path
from domains.government.shared.form_workspace import FormWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '44fd3d3e27e2cd01aa233068d15229e812b2726f780f44a10f6531cb7137fe54'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return FormWorkspace(PACKAGE, trusted_corpus)
