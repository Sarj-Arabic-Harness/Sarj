"""Prepare editable text units while freezing non-language benchmark contracts."""
from __future__ import annotations

import json
import re
from copy import deepcopy
from pathlib import Path

from evaluation.check_functions import digest, reviewer_key


def _read(root, ref):
    path = (root / ref).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Reference leaves repository")
    return path.read_text(encoding="utf-8")


def _descriptions(value, prefix=""):
    if isinstance(value, dict):
        for key, child in value.items():
            path = prefix + "/" + key.replace("~", "~0").replace("/", "~1")
            if key == "description" and isinstance(child, str):
                yield path, child
            else:
                yield from _descriptions(child, path)
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from _descriptions(child, prefix + "/" + str(i))


def _language(text):
    return "ar" if re.search(r"[\u0600-\u06ff]", text) else "en"


def _fixture_units(task, root):
    """Only target records that may actually be returned by the teacher tools.

    Protected classmates, grades, identifiers, canonical math and private gold
    are intentionally outside this authoring translation surface.
    """
    if task.get("benchmark_metadata", {}).get("family") != "ET1":
        return
    state = json.loads(_read(root, task["environment"]["db_ref"]))
    target = task["evaluation"]["target"]
    assignment = state["assignments"][target["assignment_id"]]
    submission = state["submissions"][target["submission_id"]]
    for field in ("title", "equation", "assistance_policy"):
        value = assignment.get(field)
        if isinstance(value, str) and value.strip():
            yield f"environment/database/assignments/{target['assignment_id']}/{field}", value
    for index, value in enumerate(submission.get("work_lines", [])):
        # A numeric or symbolic expression needs preservation, not translation.
        if isinstance(value, str) and re.search(r"[\u0600-\u06ff]|[A-Za-z]{2,}", value):
            yield f"environment/database/submissions/{target['submission_id']}/work_lines/{index}", value


def export_pack(tasks, root):
    records = []
    for task in tasks:
        env = task["environment"]
        corpus = "benchmark" if task.get("benchmark_metadata") else "pilot"
        drafts_path = root / corpus / task["domain"] / "translations.json"
        drafts = json.loads(drafts_path.read_text(encoding="utf-8")) if drafts_path.is_file() else {}
        if isinstance(drafts, dict) and isinstance(drafts.get("variants"), list):
            draft = next((row for row in drafts["variants"] if row.get("source_task_id") == task["task_id"]), {})
        else:
            draft = drafts.get(task["task_id"], {})
        if isinstance(draft, str):
            draft = {"user_request": draft}
        units = []

        def unit(key, source, source_language, target_language, target=""):
            units.append({"id": key, "source_text": source, "source_language": source_language,
                          "target_language": target_language, "target_text": target,
                          "status": "draft", "reviewers": [], "review_notes": ""})

        unit("agent_input/user_request", task["agent_input"]["user_request"], "ar", "en",
             draft.get("user_request", draft.get("request", "")))
        if isinstance(task["agent_input"].get("context"), str):
            text = task["agent_input"]["context"]
            language = _language(text) if corpus == "benchmark" else "en"
            unit("agent_input/context", text, language, "ar" if language == "en" else "en")
        unit("environment/policy", _read(root, env["policy_ref"]), "en", "ar")
        tools = json.loads(_read(root, env["tools_ref"]))
        for path, value in _descriptions(tools):
            unit("environment/tools" + path, value, "en", "ar")
        if corpus == "benchmark":
            for path, value in _fixture_units(task, root):
                language = _language(value)
                unit(path, value, language, "en" if language == "ar" else "ar")
        simulator = task.get("user_simulator", {})
        for i, rule in enumerate(simulator.get("response_rules", [])):
            unit(f"user_simulator/response_rules/{i}/reply", rule["reply"], "ar", "en",
                 draft.get("simulator_reply", "") if corpus == "benchmark" else "")
        if "fallback" in simulator:
            unit("user_simulator/fallback", simulator["fallback"], "ar", "en",
                 draft.get("simulator_fallback", "") if corpus == "benchmark" else "")
        records.append({
            "task_id": task["task_id"], "scenario_id": task["scenario_id"], "split": task["split"],
            "contract_sha256": digest({"task": task, "files": {key: _read(root, env[key])
                                      for key in ("policy_ref", "tools_ref", "db_ref")}}),
            "units": units,
        })
    return {"schema_version": "sarj-translation-pack-v1", "scope": "authoring_only_not_agent_input",
            "instructions": "Edit target_text, status, reviewers and review_notes only. Preserve identifiers, "
                            "equations, dates, units, permissions and negation. Two bilingual reviewers must "
                            "check semantic equivalence; a structural check cannot do that. English drafts "
                            "are preparation, not active benchmark instances or dialect evidence.",
            "tasks": records}


def validate_pack(pack, tasks, root):
    expected = export_pack(tasks, root)
    if not isinstance(pack, dict) or set(pack) != set(expected):
        raise ValueError("Translation pack structure changed")
    frozen = deepcopy(pack)
    expected_frozen = deepcopy(expected)
    if len(pack["tasks"]) != len(expected["tasks"]):
        raise ValueError("Translation pack task set changed")
    reviewed = 0
    for row, base in zip(frozen["tasks"], expected_frozen["tasks"]):
        if len(row["units"]) != len(base["units"]):
            raise ValueError("Translation unit set changed")
        for unit, source in zip(row["units"], base["units"]):
            if set(unit) != set(source):
                raise ValueError("Translation unit fields changed")
            if not isinstance(unit["target_text"], str) or not isinstance(unit["review_notes"], str):
                raise ValueError("Translation text/notes must be strings")
            if unit["status"] not in ("draft", "reviewed"):
                raise ValueError("Invalid translation review status")
            names = unit["reviewers"]
            if (not isinstance(names, list) or any(not isinstance(n, str) or not n.strip() for n in names)
                    or len({reviewer_key(n) for n in names}) != len(names)):
                raise ValueError("Invalid reviewer identifiers")
            if unit["status"] == "reviewed":
                if not unit["target_text"].strip() or len(names) < 2:
                    raise ValueError("Reviewed translation requires text and two independent reviewers")
                reviewed += 1
            for key in ("target_text", "status", "reviewers", "review_notes"):
                unit[key] = source[key]
    if frozen != expected_frozen:
        raise ValueError("Frozen source text or benchmark contract changed; export a new pack")
    return {"status": "structurally_valid", "reviewed_units": reviewed,
            "total_units": sum(len(row["units"]) for row in pack["tasks"]),
            "semantic_equivalence": "requires_human_review", "promoted_tasks": 0}
