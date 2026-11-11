#!/usr/bin/env python3
"""Apply a completed, evidence-bound HUMAN review to a Lebanese identity preparation episode.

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

TASK_ID = "GOV-TA-LB-002-ar"
PACKAGE_RELATIVE = "domains/government/scenarios/lb_identity_replacement"


def required_input_paths():
    """Actual evaluator dependencies, including all catalog task definitions."""
    required = {p.relative_to(ROOT).as_posix()
                for folder in (ROOT / "runtime", ROOT / "evaluation", ROOT / PACKAGE_RELATIVE)
                for p in folder.rglob("*")
                if p.is_file() and "__pycache__" not in p.parts
                and p.suffix not in {".pyc", ".pyo"}}
    required.update({"scripts/grade_identity_replacement.py", "scripts/grade_government.py",
                     "scripts/run_government_model.py"})
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        required.update({(base / "tasks.json").relative_to(ROOT).as_posix(),
                         (base / "scenarios/manifest.json").relative_to(ROOT).as_posix()})
        required.update(p.relative_to(ROOT).as_posix() for p in (base / "scenarios").glob("*/task.json"))
    # Keep critical bindings required even if a damaged checkout loses a file.
    for name in ("task.json", "db.json", "full_sources.json", "full_corpus.py", "build_full_corpus.py", "document_catalog.json", "file_catalog.json", "tools.json", "tools.ar.json",
                 "conditions.json", "conditions.py", "policy.md", "source_notes.json",
                 "reference.json", "reference_answer.md", "tools.py", "checks.py", "verify_sources.py",
                 "workspace.py", "source_data.py"):
        required.add(f"{PACKAGE_RELATIVE}/{name}")
    required.add("domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py")
    for document in _read_json(ROOT / PACKAGE_RELATIVE / "full_sources.json")["documents"]:
        relative = document["original"]["path"]
        _safe_path(ROOT, relative)
        required.add(relative)
    required.update({"domains/government/shared/__init__.py",
                     "domains/government/shared/conditions.py",
                     "domains/government/shared/grading.py"})
    return required


def verify_run_inputs(record, manifest_path):
    """Reject changed or incomplete evidence before any model judgment occurs."""
    try:
        if not isinstance(record, dict):
            raise InputVersionError("Record must be an object")
        manifest_path = Path(manifest_path)
        manifest = _read_json(manifest_path)
        if not isinstance(manifest, dict) or manifest.get("task_id") != TASK_ID:
            raise InputVersionError("Manifest does not identify the Lebanese identity preparation task")
        snapshot_root = verify_snapshot(ROOT, record, manifest_path, manifest, required_input_paths())
        # Import selected bindings only after their exact code/source hashes pass.
        from domains.government.scenarios.lb_identity_replacement.conditions import (
            condition_metadata, task_for_condition,
        )
        base_task = _read_json(snapshot_root / PACKAGE_RELATIVE / "task.json")
        if manifest.get("task_version") != base_task.get("task_version"):
            raise InputVersionError("Manifest task revision differs from the retained task")
        condition = record.get("condition")
        if not isinstance(condition, dict) or condition.get("tool_language") not in {"ar", "en"}:
            raise InputVersionError("Lebanese identity run requires an explicit recorded language condition")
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
            if settings.get("task_version") != base_task.get("task_version"):
                raise InputVersionError("Model settings and recorded task revision disagree")
        expected_task = task_for_condition(language, base_task=base_task)
        if _canonical(record.get("task")) != _canonical(expected_task):
            raise InputVersionError("Recorded task differs from the retained task version")
        database = _read_json(snapshot_root / PACKAGE_RELATIVE / "db.json")
        if _canonical(record.get("initial_state")) != _canonical(database):
            raise InputVersionError("Recorded initial state differs from the retained empty preparation workspace")
        from domains.government.scenarios.lb_identity_replacement.checks import (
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
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise InputVersionError(f"Cannot verify the recorded input version: {exc}") from exc


def apply_human_review(record, review, *, episode_directory=None):
    """Apply supplied human ratings using this task's evaluation bindings."""
    from domains.government.scenarios.lb_identity_replacement.checks import artifact_context
    return apply_review(record, review, task_id=TASK_ID,
                        episode_directory=episode_directory, artifact_context=artifact_context,
                        require_outcome_branch=False)


def main(argv=None):
    return grade_main(argv, description=__doc__, task_id=TASK_ID,
                      verify_inputs=verify_run_inputs, apply_human_review=apply_human_review,
                      artifacts=True)


if __name__ == "__main__":
    raise SystemExit(main())
