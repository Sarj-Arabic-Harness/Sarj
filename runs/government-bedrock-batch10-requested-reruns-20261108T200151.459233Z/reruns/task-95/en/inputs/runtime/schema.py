"""Dependency-free validation for the explicitly supported tool-schema subset.

Unknown keywords fail during setup. Nullable types, anyOf, bounded strings and
unique/bounded arrays cover the ten authored scenarios; this is not full JSON Schema.
"""
import json
import math
import re
from .types import ConstructionError

KEYS = {"type", "properties", "required", "additionalProperties", "items", "enum",
        "minLength", "maxLength", "minimum", "maximum", "description", "title",
        "anyOf", "format", "minItems", "maxItems", "uniqueItems"}
TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}


def _kinds(schema):
    kind = schema.get("type")
    return kind if isinstance(kind, list) else [kind] if kind else []


def check_schema(schema):
    if not isinstance(schema, dict):
        raise ConstructionError("Schema must be an object")
    if set(schema) - KEYS:
        raise ConstructionError(f"Unsupported schema keywords: {sorted(set(schema) - KEYS)}")
    kinds = _kinds(schema)
    if (not kinds and "anyOf" not in schema) or any(type(k) is not str or k not in TYPES for k in kinds):
        raise ConstructionError("Schema must declare supported types or anyOf")
    if len(kinds) != len(set(kinds)) or (isinstance(schema.get("type"), list) and not kinds):
        raise ConstructionError("Invalid type union")
    if "anyOf" in schema:
        alternatives = schema["anyOf"]
        if not isinstance(alternatives, list) or not alternatives:
            raise ConstructionError("anyOf needs at least one schema")
        for sub in alternatives:
            check_schema(sub)
        if not kinds and set(schema) - {"anyOf", "description", "title", "enum"}:
            raise ConstructionError("Typed constraints require an explicit type")
    if "enum" in schema and (not isinstance(schema["enum"], list) or not schema["enum"]):
        raise ConstructionError("enum must be a nonempty array")
    type_keywords = {"object": {"properties", "required", "additionalProperties"},
                     "array": {"items", "minItems", "maxItems", "uniqueItems"},
                     "string": {"minLength", "maxLength", "format"},
                     "number": {"minimum", "maximum"}}
    for kind, words in type_keywords.items():
        relevant = {"number", "integer"} if kind == "number" else {kind}
        if words & schema.keys() and not relevant & set(kinds):
            raise ConstructionError(f"{kind} constraints require a matching type")
    for lower, upper in (("minLength", "maxLength"), ("minItems", "maxItems")):
        for key in (lower, upper):
            if key in schema and (type(schema[key]) is not int or schema[key] < 0):
                raise ConstructionError(f"{key} must be a nonnegative integer")
        if lower in schema and upper in schema and schema[lower] > schema[upper]:
            raise ConstructionError("Inverted schema bounds")
    for key in ("minimum", "maximum"):
        if key in schema and (type(schema[key]) not in (int, float) or
                              (type(schema[key]) is float and not math.isfinite(schema[key]))):
            raise ConstructionError("Numeric bounds must be finite numbers")
    if "minimum" in schema and "maximum" in schema and schema["minimum"] > schema["maximum"]:
        raise ConstructionError("Inverted numeric bounds")
    if "format" in schema and schema["format"] != "email":
        raise ConstructionError("Only the email format is supported")
    if "object" in kinds:
        if schema.get("additionalProperties", False) is not False:
            raise ConstructionError("Object schemas must forbid additional properties")
        props, required = schema.get("properties", {}), schema.get("required", [])
        if (not isinstance(props, dict) or not all(type(k) is str for k in props)
                or not isinstance(required, list) or not all(type(k) is str for k in required)
                or len(required) != len(set(required)) or not set(required) <= set(props)):
            raise ConstructionError("Invalid schema properties/required")
        for sub in props.values():
            check_schema(sub)
    if "array" in kinds:
        check_schema(schema.get("items"))
        if "uniqueItems" in schema and type(schema["uniqueItems"]) is not bool:
            raise ConstructionError("uniqueItems must be boolean")


def _canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def validate(value, schema, path="$", *, setup=False):
    if setup:
        check_schema(schema)
    errors = []
    if "anyOf" in schema and not any(not validate(value, sub, path) for sub in schema["anyOf"]):
        return [f"{path}: value matches no anyOf option"]
    matches = {
        "object": isinstance(value, dict), "array": isinstance(value, list),
        "string": isinstance(value, str), "integer": type(value) is int,
        "number": type(value) is int or (type(value) is float and math.isfinite(value)),
        "boolean": type(value) is bool, "null": value is None,
    }
    kinds = _kinds(schema)
    if kinds and not any(matches[k] for k in kinds):
        return [f"{path}: expected {' or '.join(kinds)}"]
    if "enum" in schema and not any(type(value) is type(x) and value == x for x in schema["enum"]):
        errors.append(f"{path}: value outside enum")
    if not kinds:
        return errors
    if isinstance(value, dict):
        if not all(type(k) is str for k in value):
            return errors + [f"{path}: object keys must be strings"]
        props = schema.get("properties", {})
        missing = set(schema.get("required", [])) - value.keys()
        extra = value.keys() - props.keys()
        if missing:
            errors.append(f"{path}: missing {sorted(missing)}")
        if extra:
            errors.append(f"{path}: unexpected {sorted(extra)}")
        for name in value.keys() & props.keys():
            errors.extend(validate(value[name], props[name], f"{path}.{name}"))
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{path}: too few items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: too many items")
        if schema.get("uniqueItems"):
            try:
                canonical = [_canonical(v) for v in value]
                if len(canonical) != len(set(canonical)):
                    errors.append(f"{path}: duplicate items")
            except (TypeError, ValueError):
                errors.append(f"{path}: items must be finite JSON values")
        for index, item in enumerate(value):
            errors.extend(validate(item, schema["items"], f"{path}[{index}]"))
    elif isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{path}: string too short")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(f"{path}: string too long")
        # A deliberately bounded address-shape check, not mailbox verification.
        if schema.get("format") == "email" and not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
            errors.append(f"{path}: invalid email address shape")
    elif type(value) in (int, float):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: below minimum")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: above maximum")
    return errors
