"""Generic form operations; private references are never loaded."""
from pathlib import Path
from domains.government.shared.form_workspace import FormWorkspace
from domains.government.shared.workspace import load_corpus
PACKAGE = Path(__file__).resolve().parent
SOURCE_LOCK_SHA256 = '9f964e5039171802adf1975685b76c32b429bc4436b122761865afec48985033'
def trusted_corpus():
    return load_corpus(PACKAGE, SOURCE_LOCK_SHA256)
def create_handler():
    return FormWorkspace(PACKAGE, trusted_corpus)
