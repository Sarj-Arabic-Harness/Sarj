"""Generic form operations; private references are never loaded."""
from pathlib import Path
from domains.government.shared.form_workspace import FormWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '80cb2761c9536813a0c794dd78200530c25d05befec0c779740365e2e71a03ad'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return FormWorkspace(PACKAGE, trusted_corpus)
