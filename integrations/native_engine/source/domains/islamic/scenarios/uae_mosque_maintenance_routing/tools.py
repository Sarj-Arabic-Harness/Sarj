"""Read-only local maintenance guide, no real report submission."""
from domains.islamic.scenarios._support import validate, read_guide
from runtime.types import ToolError

def execute(state, name, arguments):
    if name == "read_maintenance_guide":
        validate(arguments, ()); return read_guide(state)
    raise ToolError("UNKNOWN_TOOL", "Tool not offered by this scenario.")
