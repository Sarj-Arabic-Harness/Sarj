"""Matched interface languages over the registered attestation task.

The shared runtime gates this task's update on a committed save. Language
selection stays outside the agent interface and changes no task/evidence facts.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from runtime.catalog import get_profile
from runtime.runner import load_trial
from runtime.schema import check_schema
from runtime.types import ConstructionError

from . import tools as handlers

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
TASK_ID = "GOV-TA-EG-001-ar"
TASK_VERSION = "2.0"
LANGUAGES = ("ar", "en")
EXPECTED_PACKAGE = "domains/government/scenarios/eg_document_attestation"
EXPECTED_REFS = {"ar": EXPECTED_PACKAGE + "/tools.ar.json", "en": EXPECTED_PACKAGE + "/tools.json"}
ERROR_CODES = {"UNKNOWN_TOOL", "INVALID_ARGUMENTS", "NOT_FOUND", "CONFLICT"}


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def _structure(value):
    if isinstance(value, dict):
        return {key: _structure(item) for key, item in value.items() if key != "description"}
    if isinstance(value, list):
        return [_structure(item) for item in value]
    return value


def _descriptions(value, path=()):
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "description":
                if not isinstance(item, str) or not item.strip():
                    raise ConstructionError("Every localized description must contain text")
                yield path + (key,)
            else:
                yield from _descriptions(item, path + (key,))
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from _descriptions(item, path + (i,))


def _bundle(language):
    if language not in LANGUAGES:
        raise ConstructionError("Tool language must be ar or en")
    spec = _read(PACKAGE / "conditions.json")
    if (spec.get("schema_version") != "1" or spec.get("task_id") != TASK_ID or
            spec.get("task_version") != TASK_VERSION or set(spec.get("conditions", {})) != set(LANGUAGES)):
        raise ConstructionError("Invalid attestation language-condition specification")
    catalogs = {}
    for lang in LANGUAGES:
        cond = spec["conditions"][lang]
        if cond.get("tools_ref") != EXPECTED_REFS[lang] or cond.get("id") != "tools-" + lang:
            raise ConstructionError("Condition must bind its trusted tool catalog")
        messages = cond.get("error_messages")
        if (not isinstance(messages, dict) or set(messages) != ERROR_CODES or
                any(not isinstance(v, str) or not v.strip() for v in messages.values())):
            raise ConstructionError("Every ordinary tool error needs a translation")
        catalog = _read(ROOT / cond["tools_ref"])
        if (not isinstance(catalog, list) or len(catalog) != len(handlers.TOOL_NAMES) or
                {tool.get("name") for tool in catalog} != handlers.TOOL_NAMES):
            raise ConstructionError("Conditions must offer the complete-document and local-guide tools")
        for tool in catalog:
            check_schema(tool["parameters"])
            check_schema(tool["returns"])
            if ({e["code"] for e in tool["errors"]} != ERROR_CODES or
                    any(e["description"] != messages[e["code"]] for e in tool["errors"])):
                raise ConstructionError("Documented errors and runtime translations must match")
        catalogs[lang] = catalog
    if (_structure(catalogs["ar"]) != _structure(catalogs["en"]) or
            set(_descriptions(catalogs["ar"])) != set(_descriptions(catalogs["en"]))):
        raise ConstructionError("Language conditions must differ only in localized descriptions")
    return spec, catalogs[language]


def tools_for_condition(language):
    return deepcopy(_bundle(language)[1])


def error_messages_for(language):
    return deepcopy(_bundle(language)[0]["conditions"][language]["error_messages"])


def task_for_condition(language, base_task=None):
    spec, _ = _bundle(language)
    task = deepcopy(_read(PACKAGE / "task.json") if base_task is None else base_task)
    if (task.get("task_id") != TASK_ID or task.get("domain") != "government" or
            task.get("task_version") != spec["task_version"]):
        raise ConstructionError("Language conditions bind the attestation task and revision")
    task["environment"]["tools_ref"] = EXPECTED_REFS[language]
    task["language"]["tool_descriptions"] = language
    task["language"]["tool_error_messages"] = language
    return task


def condition_metadata(language):
    spec, _ = _bundle(language)
    cond = spec["conditions"][language]
    return {"id": cond["id"], "version": spec["version"], "task_version": spec["task_version"],
            "tool_language": language, "error_message_language": language,
            "tools_sha256": hashlib.sha256((ROOT / cond["tools_ref"]).read_bytes()).hexdigest(),
            "error_messages_sha256": _digest(cond["error_messages"]),
            "conditions_sha256": hashlib.sha256((PACKAGE / "conditions.json").read_bytes()).hexdigest(),
            "sources_sha256": hashlib.sha256(handlers.SOURCES_PATH.read_bytes()).hexdigest(),
            "fixed_languages": deepcopy(spec["fixed_languages"])}


def load_condition_trial(language="ar", *, state_override=None, **kwargs):
    """Trusted local package loader; select language outside the agent interface."""
    if {"task_override", "tool_error_messages", "package_profile", "handler"} & kwargs.keys():
        raise ConstructionError("Condition bindings cannot be overridden independently")
    profile = get_profile(TASK_ID)
    if profile["package"] != EXPECTED_PACKAGE:
        raise ConstructionError("Attestation task must use its trusted registered package")
    task = task_for_condition(language, profile["task"])
    for key, suffix in (("policy_ref", "policy.md"), ("db_ref", "db.json")):
        if task["environment"][key] != EXPECTED_PACKAGE + "/" + suffix:
            raise ConstructionError("Unexpected attestation resource binding")
    return load_trial(TASK_ID, task_override=task, state_override=state_override,
                      tool_error_messages=error_messages_for(language), **kwargs)
