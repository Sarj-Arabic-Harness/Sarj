"""Matched interface languages over the registered attestation task.

The shared runtime gates this task's update on a committed save. Language
selection stays outside the agent interface and changes no task/evidence facts.
"""
from copy import deepcopy
import hashlib
from pathlib import Path

from runtime.catalog import get_profile
from runtime.runner import load_trial
from runtime.types import ConstructionError
from domains.government.shared.conditions import (
    read_json as _read, digest as _digest, structure as _structure,
    descriptions as _descriptions, validate_catalogs,
)

from . import tools as handlers

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
TASK_ID = "GOV-TA-EG-001-ar"
TASK_VERSION = "2.0"
LANGUAGES = ("ar", "en")
EXPECTED_PACKAGE = "domains/government/scenarios/eg_document_attestation"
EXPECTED_REFS = {"ar": EXPECTED_PACKAGE + "/tools.ar.json", "en": EXPECTED_PACKAGE + "/tools.json"}
ERROR_CODES = {"UNKNOWN_TOOL", "INVALID_ARGUMENTS", "NOT_FOUND", "CONFLICT"}


def _bundle(language):
    if language not in LANGUAGES:
        raise ConstructionError("Tool language must be ar or en")
    spec = _read(PACKAGE / "conditions.json")
    if (spec.get("schema_version") != "1" or spec.get("task_id") != TASK_ID or
            spec.get("task_version") != TASK_VERSION or set(spec.get("conditions", {})) != set(LANGUAGES)):
        raise ConstructionError("Invalid attestation language-condition specification")
    catalogs = validate_catalogs(spec, root=ROOT, expected_refs=EXPECTED_REFS,
                                 tool_names=handlers.TOOL_NAMES,
                                 error_codes=ERROR_CODES, read=_read)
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
