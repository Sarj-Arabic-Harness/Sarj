"""Validate matched tool languages without changing a task's public contract.

Task packages own their identities, allowed tools, resource paths and metadata.
This module owns the repeated schema/translation comparison. Linguistic
equivalence still requires review; structural equality cannot establish it.
"""
import hashlib
import json

from runtime.schema import check_schema
from runtime.types import ConstructionError


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(value):
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True,
                         separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def structure(value):
    """Descriptions may vary; identifiers, schemas and permissions may not."""
    if isinstance(value, dict):
        return {key: structure(item) for key, item in value.items() if key != "description"}
    if isinstance(value, list):
        return [structure(item) for item in value]
    return value


def descriptions(value, path=()):
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "description":
                if not isinstance(item, str) or not item.strip():
                    raise ConstructionError("Every localized description must contain text")
                yield path + (key,)
            else:
                yield from descriptions(item, path + (key,))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from descriptions(item, path + (index,))


def validate_catalogs(specification, *, root, expected_refs, tool_names,
                      error_codes, read=read_json):
    """Load both trusted catalogs and reject executable or documentation drift."""
    catalogs = {}
    for language in ("ar", "en"):
        condition = specification["conditions"][language]
        if (condition.get("id") != "tools-" + language or
                condition.get("tools_ref") != expected_refs[language]):
            raise ConstructionError("Condition must bind its trusted tool catalog")
        messages = condition.get("error_messages")
        if (not isinstance(messages, dict) or set(messages) != error_codes or
                any(not isinstance(text, str) or not text.strip() for text in messages.values())):
            raise ConstructionError("Every ordinary tool error needs a translation")
        catalog = read(root / condition["tools_ref"])
        if (not isinstance(catalog, list) or len(catalog) != len(tool_names) or
                any(not isinstance(tool, dict) for tool in catalog) or
                {tool.get("name") for tool in catalog} != set(tool_names)):
            raise ConstructionError("Conditions must retain exactly the registered task tools")
        for tool in catalog:
            check_schema(tool["parameters"])
            check_schema(tool["returns"])
            if ({error["code"] for error in tool["errors"]} != error_codes or
                    any(error["description"] != messages[error["code"]] for error in tool["errors"])):
                raise ConstructionError("Documented errors and runtime translations must match")
        catalogs[language] = catalog
    if (structure(catalogs["ar"]) != structure(catalogs["en"]) or
            set(descriptions(catalogs["ar"])) != set(descriptions(catalogs["en"]))):
        raise ConstructionError("Language conditions must differ only in localized descriptions")
    return catalogs
