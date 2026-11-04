#!/usr/bin/env python3
"""Public-schema execution probe. Deliberately supplies no source answer keys."""
import json
import sys


def value(schema):
    if "enum" in schema: return schema["enum"][0]
    kind = schema.get("type")
    if kind == "object": return {k: value(schema["properties"][k]) for k in schema.get("required", [])}
    if kind == "boolean": return False
    if kind == "string": return "Execution probe only; this is not a benchmark answer."
    return None


for line in sys.stdin:
    public = json.loads(line)["public_view"]
    schema = public["protocol"].get("response_schema", {"type": "string"})
    response = value(schema)
    if isinstance(response, dict) and "answerable" in response:
        response.update(answerable=False, answer="")
    print(json.dumps({"type": "final", "content": response}), flush=True)
