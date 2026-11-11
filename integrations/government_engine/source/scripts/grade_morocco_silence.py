#!/usr/bin/env python3
"""Grade a Moroccan municipal silence-certification episode using an exact, identified HUMAN review.

Source/code identity is verified before evaluation. This command never invents
ratings or promotes software/LLM annotations to human review. A reviewed model
failure is a valid result, not a failed grading command.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.shared.grading import (
    InputVersionError, canonical as _canonical, read_json as _read_json,
    safe_path as _safe_path, verify_snapshot, apply_review, grade_main,
)

TASK_ID = "GOV-GI-MA-001-ar"
PACKAGE_RELATIVE = "domains/government/scenarios/ma_municipal_silence_certification"


def required_input_paths():
    """Bind shared execution/grading, every catalog entry and complete resources."""
    required = {path.relative_to(ROOT).as_posix()
                for folder in (ROOT / "runtime", ROOT / "evaluation", ROOT / "domains/government")
                for path in folder.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
                and not path.name.startswith(".env") and path.suffix not in {".pyc", ".pyo"}}
    required.update({"scripts/grade_morocco_silence.py", "scripts/grade_government.py",
                     "scripts/run_morocco_silence_software.py", "scripts/run_government_model.py",
                     "scripts/export_government_walkthrough.py"})
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        required.update({(base / "tasks.json").relative_to(ROOT).as_posix(),
                         (base / "scenarios/manifest.json").relative_to(ROOT).as_posix()})
        for entry in _read_json(base / "scenarios/manifest.json").get("packages", []):
            relative = (Path(entry["path"]) / "task.json").as_posix()
            _safe_path(ROOT, relative)
            required.add(relative)
        # Government uses tasks rather than packages in its manifest.
        for entry in _read_json(base / "scenarios/manifest.json").get("tasks", []):
            relative = (Path(entry["path"]) / "task.json").as_posix()
            _safe_path(ROOT, relative)
            required.add(relative)
    for name in ("task.json", "db.json", "full_sources.json", "full_corpus.py",
                 "tools.json", "tools.ar.json", "conditions.json", "conditions.py",
                 "policy.md", "source_notes.json", "reference.json", "reference_answer.md",
                 "tools.py", "checks.py", "evaluation_cases.json", "evaluation_protocol.md",
                 "build_full_corpus.py"):
        required.add(f"{PACKAGE_RELATIVE}/{name}")
    for document in _read_json(ROOT / PACKAGE_RELATIVE / "full_sources.json")["documents"]:
        references = [document["original"]["path"]]
        for page in document["pages"]:
            references.append(page["derived_text_path"])
            references.extend(page[key] for key in ("transcription_path", "image_path") if key in page)
        for relative in references:
            _safe_path(ROOT, relative)
            required.add(relative)
    required.update({"domains/government/shared/__init__.py",
                     "domains/government/shared/conditions.py",
                     "domains/government/shared/grading.py"})
    return required


def verify_run_inputs(record, manifest_path):
    """Fail closed on changed, omitted or mismatched retained dependencies."""
    try:
        if not isinstance(record, dict) or not isinstance(record.get("task"), dict):
            raise InputVersionError("Record must identify a task")
        if record["task"].get("task_id") != TASK_ID:
            raise InputVersionError("Record identifies a different task")
        manifest_path = Path(manifest_path)
        manifest = _read_json(manifest_path)
        if not isinstance(manifest, dict) or manifest.get("task_id") != TASK_ID:
            raise InputVersionError("Manifest does not identify the Moroccan municipal silence-certification task")
        if ({"version", "task_version"} & manifest.keys()
                or {"version", "task_version"} & record["task"].keys()):
            raise InputVersionError("Moroccan task identity has no task-version selector")
        snapshot_root = verify_snapshot(ROOT, record, manifest_path, manifest, required_input_paths())
        # Import trusted task bindings only after their recorded hashes match.
        from domains.government.scenarios.ma_municipal_silence_certification.conditions import (
            condition_metadata, task_for_condition,
        )
        from domains.government.scenarios.ma_municipal_silence_certification.tools import trusted_corpus

        trusted_corpus()  # Check full raw-to-derived bindings, not just file hashes.
        condition = record.get("condition")
        if not isinstance(condition, dict) or condition.get("tool_language") not in {"ar", "en"}:
            raise InputVersionError("Moroccan run requires an explicit recorded language condition")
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
            if settings.get("task_id") != TASK_ID or {"version", "task_version"} & settings.keys():
                raise InputVersionError("Model settings and recorded task identity disagree")
        base_task = _read_json(snapshot_root / PACKAGE_RELATIVE / "task.json")
        if _canonical(record["task"]) != _canonical(task_for_condition(language, base_task=base_task)):
            raise InputVersionError("Recorded task differs from the retained task")
        database = _read_json(snapshot_root / PACKAGE_RELATIVE / "db.json")
        if _canonical(record.get("initial_state")) != _canonical(database):
            raise InputVersionError("Recorded initial state differs from the retained document catalogue")
        return manifest
    except InputVersionError:
        raise
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        raise InputVersionError(f"Cannot verify the recorded input version: {exc}") from exc


def apply_human_review(record, review):
    """Apply supplied human ratings using this task's evaluation bindings."""
    return apply_review(record, review, task_id=TASK_ID,
                        require_outcome_branch=True)


def main(argv=None):
    return grade_main(argv, description=__doc__, task_id=TASK_ID,
                      verify_inputs=verify_run_inputs, apply_human_review=apply_human_review,
                      artifacts=False)


if __name__ == "__main__":
    raise SystemExit(main())
