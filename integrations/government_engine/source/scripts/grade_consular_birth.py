#!/usr/bin/env python3
"""Apply a completed, evidence-bound HUMAN review to a Lebanese consular birth revision episode.

This entry point verifies the exact source/code snapshot before evaluation. It
never creates review ratings, changes historical hashes or promotes fixture/AI
annotations to human review. A valid reviewed model failure is a successful CLI
operation with task_success=false.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.shared.grading import (
    InputVersionError, canonical as _canonical, read_json as _read_json,
    safe_path as _safe_path, verify_snapshot, apply_review, grade_main,
)

TASK_ID = "GOV-TA-LB-003-ar"
PACKAGE_RELATIVE = "domains/government/scenarios/lb_consular_birth_revision"


def required_input_paths():
    """Bind the full captured dependency closure, including shared local event execution.

    The government adapter imports condition modules from every government
    package. Task 10 uses shared scheduled-user-update execution; retaining
    the entire government subtree binds those imports without relying on a
    partial hand-maintained transitive list. No secret/environment files enter
    this source snapshot.
    """
    required = {path.relative_to(ROOT).as_posix()
                for folder in (ROOT / "runtime", ROOT / "evaluation", ROOT / "domains/government")
                for path in folder.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
                and not path.name.startswith(".env") and path.suffix not in {".pyc", ".pyo"}}
    required.update({"scripts/grade_consular_birth.py", "scripts/grade_government.py",
                     "scripts/run_consular_birth_software.py", "scripts/run_government_model.py",
                     "scripts/export_government_walkthrough.py"})
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        required.update({(base / "tasks.json").relative_to(ROOT).as_posix(),
                         (base / "scenarios/manifest.json").relative_to(ROOT).as_posix()})
        manifest = _read_json(base / "scenarios/manifest.json")
        for entry in manifest.get("packages", []) + manifest.get("tasks", []):
            relative = (Path(entry["path"]) / "task.json").as_posix()
            _safe_path(ROOT, relative)
            required.add(relative)
    for name in ("task.json", "db.json", "full_sources.json", "full_corpus.py", "build_full_corpus.py",
                 "document_catalog.json", "source_manifest.json", "tools.json", "tools.ar.json",
                 "conditions.json", "conditions.py", "policy.md", "source_notes.json",
                 "reference.json", "reference_answer.md", "tools.py", "checks.py",
                 "evaluation_cases.json", "evaluation_protocol.md"):
        required.add(f"{PACKAGE_RELATIVE}/{name}")
    for document in _read_json(ROOT / PACKAGE_RELATIVE / "full_sources.json")["documents"]:
        relative = document["original"]["path"]
        _safe_path(ROOT, relative)
        required.add(relative)
        for page in document["pages"]:
            for key in ("derived_text_path", "transcription_path", "image_path"):
                if key in page:
                    _safe_path(ROOT, page[key])
                    required.add(page[key])
    required.update({"domains/government/shared/__init__.py",
                     "domains/government/shared/conditions.py",
                     "domains/government/shared/grading.py"})
    return required


def verify_run_inputs(record, manifest_path):
    """Reject changed or incomplete evidence before any model judgment occurs."""
    try:
        if (not isinstance(record, dict) or not isinstance(record.get("task"), dict)
                or record["task"].get("task_id") != TASK_ID):
            raise InputVersionError("Record must identify the Lebanese consular birth revision task")
        manifest_path = Path(manifest_path)
        manifest = _read_json(manifest_path)
        if not isinstance(manifest, dict) or manifest.get("task_id") != TASK_ID:
            raise InputVersionError("Manifest does not identify the Lebanese consular birth revision task")
        if "task_version" in manifest or "task_version" in record["task"]:
            raise InputVersionError("Lebanese consular birth task identity has no task-version selector")
        snapshot_root = verify_snapshot(ROOT, record, manifest_path, manifest, required_input_paths())
        # Import selected bindings only after their exact code/source hashes pass.
        from domains.government.scenarios.lb_consular_birth_revision.conditions import (
            condition_metadata, task_for_condition,
        )
        base_task = _read_json(snapshot_root / PACKAGE_RELATIVE / "task.json")
        from domains.government.scenarios.lb_consular_birth_revision.tools import trusted_corpus
        trusted_corpus()  # Independently verify original-to-derived source bindings.
        condition = record.get("condition")
        if not isinstance(condition, dict) or condition.get("tool_language") not in {"ar", "en"}:
            raise InputVersionError("Lebanese consular birth revision run requires an explicit recorded language condition")
        language = condition["tool_language"]
        expected = condition_metadata(language)
        if _canonical(condition) != _canonical(expected):
            raise InputVersionError("Recorded condition differs from the retained language definition")
        if _canonical(manifest.get("condition")) != _canonical(expected):
            raise InputVersionError("Run manifest and recorded language condition disagree")
        if "model_run_settings" in record:
            settings = record["model_run_settings"]
            if not isinstance(settings, dict) or _canonical(settings.get("condition")) != _canonical(expected):
                raise InputVersionError("Model settings and recorded language condition disagree")
            if settings.get("task_id") != TASK_ID:
                raise InputVersionError("Model settings and recorded task identity disagree")
            if "task_version" in settings:
                raise InputVersionError("Lebanese consular birth model settings must not select a task version")
        expected_task = task_for_condition(language, base_task=base_task)
        if _canonical(record.get("task")) != _canonical(expected_task):
            raise InputVersionError("Recorded task differs from the retained task version")
        database = _read_json(snapshot_root / PACKAGE_RELATIVE / "db.json")
        if _canonical(record.get("initial_state")) != _canonical(database):
            raise InputVersionError("Recorded initial state differs from the retained empty preparation workspace")
        from domains.government.scenarios.lb_consular_birth_revision.checks import (
            artifact_context, artifact_verification,
        )
        with artifact_context(manifest_path.parent):
            artifact_check = artifact_verification(record)
        if artifact_check["bad"]:
            raise InputVersionError("Actual retained artifacts failed integrity: " +
                                    "; ".join(artifact_check["bad"]))
        return manifest
    except InputVersionError:
        raise
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        raise InputVersionError(f"Cannot verify the recorded input version: {exc}") from exc


def apply_human_review(record, review, *, episode_directory=None):
    """Apply supplied human ratings using this task's evaluation bindings."""
    from domains.government.scenarios.lb_consular_birth_revision.checks import artifact_context
    return apply_review(record, review, task_id=TASK_ID,
                        episode_directory=episode_directory, artifact_context=artifact_context,
                        require_outcome_branch=True)


def main(argv=None):
    return grade_main(argv, description=__doc__, task_id=TASK_ID,
                      verify_inputs=verify_run_inputs, apply_human_review=apply_human_review,
                      artifacts=True)


if __name__ == "__main__":
    raise SystemExit(main())
