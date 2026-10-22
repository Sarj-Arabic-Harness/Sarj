"""Read-only local guide tools. No network, mailbox access or submissions."""

from copy import deepcopy

from runtime.types import ToolError, ToolResult


METADATA_FIELDS = (
    "document_id", "service", "version", "title", "institution", "country",
    "source_url", "source_accessed_on",
)


def execute(state: dict, name: str, arguments: dict) -> ToolResult:
    """Return isolated public data; the runtime validates arguments first."""
    if name == "list_service_guides":
        documents = [
            {key: deepcopy(document[key]) for key in METADATA_FIELDS}
            for document in state["documents"]
            if document["service"] == arguments["service"]
        ]
        return ToolResult({"documents": documents}, committed=False)

    if name == "read_service_guide":
        for document in state["documents"]:
            if document["document_id"] == arguments["document_id"]:
                public = {
                    key: deepcopy(document[key])
                    for key in (*METADATA_FIELDS, "content")
                }
                return ToolResult(public, committed=False)
        raise ToolError("NOT_FOUND", "The requested guide does not exist.")

    raise ToolError("UNKNOWN_TOOL", "The requested guide tool is not available.")
