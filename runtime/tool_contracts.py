"""Public tool interface shared by local and isolated native backends.

Names, argument values, source schemas and permission checks stay authoritative.
Only publicly delivered observations are normalized; commit success is never
inferred from hidden state or a declared write effect.
"""
from copy import deepcopy
import json

VERSION = "sarj-public-tools-v1"
OBSERVATION_SCHEMA = {
    "anyOf": [
        {"type": "object", "properties": {"ok": {"const": True}, "result": {}},
         "required": ["ok", "result"]},
        {"type": "object", "properties": {"ok": {"const": False}, "error": {"type": "object"}},
         "required": ["ok", "error"]},
    ]
}
PUBLIC_TOOL_FIELDS = ("name", "description", "parameters", "returns", "errors", "effect", "app")


def public_tool(tool):
    if (not isinstance(tool, dict) or not isinstance(tool.get("name"), str)
            or not tool["name"] or not isinstance(tool.get("description"), str)
            or not isinstance(tool.get("parameters"), dict)
            or "returns" in tool and not isinstance(tool["returns"], dict)):
        raise ValueError("Incomplete public tool contract")
    return {key: deepcopy(tool[key]) for key in PUBLIC_TOOL_FIELDS if key in tool}


def public_view(view, *, native_results=False):
    result = deepcopy(view)
    result["tools"] = [public_tool(tool) for tool in view.get("tools", [])]
    result["protocol"]["tool_interface"] = {
        "version": VERSION,
        "observation_schema": deepcopy(OBSERVATION_SCHEMA),
        "return_schema_applies_to": "result",
        "commit_evidence": "explicit_public_receipt_or_error_only",
    }
    if native_results:
        for message in result.get("conversation", []):
            if message.get("role") != "tool":
                continue
            if "result" not in message or "content" in message:
                raise ValueError("Native public tool result has an unexpected shape")
            value = message.pop("result")
            if isinstance(value, dict) and isinstance(value.get("error"), dict):
                content = {"ok": False, "error": deepcopy(value["error"])}
                if set(value) != {"error"}:
                    content["result"] = value
            else:
                content = {"ok": True, "result": value}
            message["content"] = content
    return result


def native_description(tool, language):
    """Expose existing public output/error/effect information on native APIs."""
    tool = public_tool(tool)
    metadata = {key: tool[key] for key in ("app", "effect", "returns", "errors") if key in tool}
    prefix = "الاسم الأصلي: " if language == "ar" else "Canonical name: "
    label = "عقد الأداة الظاهر (returns يصف result): " if language == "ar" else "Public tool contract (returns describes result): "
    return (tool["description"] + "\n" + prefix + tool["name"] + "\n" + label
            + json.dumps(metadata, ensure_ascii=False, separators=(",", ":"), allow_nan=False))
