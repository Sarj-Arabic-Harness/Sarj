"""Matched tool-documentation/error languages over one unchanged source task.

Locale is selected by trusted experiment code, never by a model tool argument.
Sources, policy, budgets, evaluation and executable schemas stay identical.
"""
from copy import deepcopy
import hashlib
from pathlib import Path

from runtime.types import ConstructionError
from domains.government.shared.conditions import (
    read_json as _read, digest as _digest, structure as _structure,
    descriptions as _descriptions, validate_catalogs,
)


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
TASK_ID = "GOV-TA-LB-003-ar"
INTERFACE_ID = "gov-consular-birth-revision-tools"
LANGUAGES = ("ar", "en")
CONDITIONS_PATH = PACKAGE / "conditions.json"
EXPECTED_REFS = {
    "en": "domains/government/scenarios/lb_consular_birth_revision/tools.json",
    "ar": "domains/government/scenarios/lb_consular_birth_revision/tools.ar.json",
}
ERROR_CODES = {"INVALID_ARGUMENTS", "UNKNOWN_TOOL", "NOT_FOUND", "CONFLICT"}


def _bundle(language):
    if language not in LANGUAGES:
        raise ConstructionError("Tool language must be explicitly ar or en")
    specification = _read(CONDITIONS_PATH)
    if (specification.get("task_id") != TASK_ID or
            specification.get("schema_version") != "1" or
            specification.get("interface_id") != INTERFACE_ID or
            set(specification.get("conditions", {})) != set(LANGUAGES)):
        raise ConstructionError("Invalid government language-condition specification")
    if {"version", "task_version"} & specification.keys():
        raise ConstructionError("Task 10 conditions are unversioned; revision selectors are not supported")
    catalogs = validate_catalogs(specification, root=ROOT, expected_refs=EXPECTED_REFS,
                                 tool_names={'read_document', 'read_guide', 'list_documents', 'search_documents', 'save_guide'},
                                 error_codes=ERROR_CODES, read=_read)
    return specification, catalogs[language]


def tools_for_condition(language):
    return deepcopy(_bundle(language)[1])


def error_messages_for(language):
    specification, _ = _bundle(language)
    return deepcopy(specification["conditions"][language]["error_messages"])


def condition_metadata(language):
    specification, _ = _bundle(language)
    condition = specification["conditions"][language]
    return {
        "id": condition["id"], "interface_id": specification["interface_id"],
        "tool_language": language, "error_message_language": language,
        "tools_sha256": hashlib.sha256((ROOT / condition["tools_ref"]).read_bytes()).hexdigest(),
        "error_messages_sha256": _digest(condition["error_messages"]),
        "conditions_sha256": hashlib.sha256(CONDITIONS_PATH.read_bytes()).hexdigest(),
        "fixed_languages": deepcopy(specification["fixed_languages"]),
    }


def task_for_condition(language, base_task=None):
    specification, _ = _bundle(language)
    task = deepcopy(_read(PACKAGE / "task.json") if base_task is None else base_task)
    if task.get("task_id") != TASK_ID or task.get("domain") != "government":
        raise ConstructionError("Language conditions only apply to the government inquiry")
    if {"version", "task_version"} & task.keys():
        raise ConstructionError("Task 10 is unversioned; revision selectors are not supported")
    task["language"]["tool_descriptions"] = language
    task["language"]["tool_error_messages"] = language
    task["environment"]["tools_ref"] = specification["conditions"][language]["tools_ref"]
    return task


def load_condition_trial(language="en", **kwargs):
    """Load one matched condition; callers save condition_metadata with its record."""
    from runtime.runner import load_trial

    if "task_override" in kwargs or "tool_error_messages" in kwargs:
        raise ConstructionError("Condition task and error messages cannot be independently overridden")
    return load_trial(TASK_ID, task_override=task_for_condition(language),
                      tool_error_messages=error_messages_for(language), **kwargs)
