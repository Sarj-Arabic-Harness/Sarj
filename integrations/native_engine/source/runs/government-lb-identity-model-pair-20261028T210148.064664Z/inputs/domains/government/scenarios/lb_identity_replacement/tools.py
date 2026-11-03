"""Trusted source tools and a per-trial actual-file preparation workspace."""
from .source_data import (PACKAGE, ROOT, SOURCES_PATH, DATABASE_PATH, TOOLS_PATH,
                          TOOL_NAMES, trusted_sources, trusted_database,
                          public_metadata, public_document, source_catalog,
                          read_source_document, source_file)
from .workspace import PacketWorkspace


def create_handler():
    """The trusted runtime invokes this factory once per isolated trial."""
    return PacketWorkspace()
