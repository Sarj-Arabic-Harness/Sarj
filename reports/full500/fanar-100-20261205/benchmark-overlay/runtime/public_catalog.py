"""Public functions for transports that accept the source JSON Schema at the root."""
from copy import deepcopy

from jsonschema import Draft202012Validator

from runtime.contracts import AgentProtocolError
from runtime.native_tools import functions


def direct_function_catalog(view, language="en"):
    tools, aliases, actions = functions(view, language)
    public_parameters = {tool["name"]: tool["parameters"] for tool in view.get("tools", [])}
    catalog = []
    for tool in tools:
        if tool.name in aliases:
            parameters = public_parameters[aliases[tool.name]]
        else:
            _, parameters = actions[tool.name]
        catalog.append({"name": tool.name, "description": tool.description, "parameters": deepcopy(parameters)})
    return catalog, aliases, actions


def direct_tool_action(original_name, schema, arguments, call_id):
    """Construct the benchmark action at its transport boundary after schema validation."""
    if not Draft202012Validator(schema).is_valid(arguments):
        raise AgentProtocolError("Tool inputs violate the public parameter schema")
    return {"type": "tool_call", "name": original_name, "arguments": arguments, "call_id": call_id}
