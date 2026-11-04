"""Complete retained-document tools and isolated actual-file packet operations."""
from .source_data import (PACKAGE, ROOT, SOURCES_PATH, DATABASE_PATH, TOOLS_PATH,
                          TOOL_NAMES, FILE_BINDINGS, trusted_corpus, trusted_database,
                          source_file)
from .workspace import PacketWorkspace


def create_handler():
    """The trusted runtime invokes this factory once per isolated trial."""
    return PacketWorkspace()
