#!/usr/bin/env python3
"""Apply a completed, evidence-bound HUMAN review to a government run."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evaluation.evaluate import evaluate_run


TASK_ID = "GOV-GI-LB-001-ar"
PACKAGE_RELATIVE = "domains/government/scenarios/lb_civil_extract_inquiry"


class InputVersionError(ValueError):
    """The selected evidence cannot be graded with this checkout/version."""


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _safe_path(base, relative):
    if (type(relative) is not str or not relative or "\\" in relative or
            Path(relative).is_absolute() or ".." in Path(relative).parts or
            Path(relative).as_posix() != relative or relative == "."):
        raise InputVersionError("Manifest paths must be canonical checkout-relative paths")
    base = base.resolve()
    target = (base / relative).resolve()
    if not target.is_relative_to(base):
        raise InputVersionError(f"Manifest input escapes its evidence root: {relative}")
    return target


def required_input_paths():
    """Common inputs captured by both exporters, plus referenced original files."""
    folders = (ROOT / "runtime", ROOT / "evaluation", ROOT / "domains/government")
    required = {path.relative_to(ROOT).as_posix()
                for folder in folders for path in folder.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
                and path.suffix not in {".pyc", ".pyo"}}
    required.update({"scripts/grade_government.py", "domains/government/scenarios/manifest.json"})
    for name in ("task.json", "db.json", "tools.json", "tools.ar.json", "conditions.json",
                 "conditions.py", "policy.md", "source_notes.json", "reference.json",
                 "reference_answer.md", "tools.py", "checks.py"):
        required.add(f"{PACKAGE_RELATIVE}/{name}")
    # The registry reads every manifest/task definition before selecting this task.
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        required.add((base / "tasks.json").relative_to(ROOT).as_posix())
        manifest_path = base / "scenarios/manifest.json"
        if manifest_path.is_file():
            required.add(manifest_path.relative_to(ROOT).as_posix())
            manifest = _read_json(manifest_path)
            for entry in manifest.get("packages", manifest.get("tasks", [])):
                relative = str(Path(entry["path"]) / "task.json")
                _safe_path(ROOT, relative)
                required.add(relative)
    # Full source manifests, extraction code and every derived page are required,
    # not just the passages a particular answer happened to cite.
    for name in ("full_sources.json", "full_corpus.py", "build_full_corpus.py"):
        required.add(f"{PACKAGE_RELATIVE}/{name}")
    corpus = _read_json(ROOT / PACKAGE_RELATIVE / "full_sources.json")
    for document in corpus["documents"]:
        referenced = [document["original"]["path"]]
        for page in document["pages"]:
            referenced.append(page["derived_text_path"])
            referenced.extend(page[key] for key in ("transcription_path", "image_path") if key in page)
        for relative in referenced:
            _safe_path(ROOT, relative)
            required.add(relative)
    required.add(f"{PACKAGE_RELATIVE}/documents/pdf_pages/manifest.json")
    required.update({"scripts/run_government_software.py", "scripts/run_government_model.py"})
    return required


def _task_for_recorded_condition(record, manifest, base_task):
    """Bind a labelled episode to its exact trusted language condition.

    Legacy unlabelled software records may still use the canonical task. A model
    episode or any condition-labelled artifact cannot silently fall back to it.
    Called only after all retained and current input hashes have been verified.
    """
    required = ("condition" in record or "condition" in manifest or
                record.get("run_type") in {"model_agent", "mocked_model_agent"} or
                "model_run_settings" in record)
    if not required:
        return base_task
    condition = record.get("condition")
    if not isinstance(condition, dict):
        raise InputVersionError("A labelled/model run requires its recorded language condition")
    language = condition.get("tool_language")
    if language not in {"ar", "en"}:
        raise InputVersionError("Unknown recorded tool-language condition")
    from domains.government.scenarios.lb_civil_extract_inquiry.conditions import (
        condition_metadata, task_for_condition,
    )
    expected = condition_metadata(language)
    if _canonical(condition) != _canonical(expected):
        raise InputVersionError("Recorded condition differs from the retained language definition")
    if _canonical(manifest.get("condition")) != _canonical(expected):
        raise InputVersionError("Run manifest and recorded language condition disagree")
    if "model_run_settings" in record:
        settings = record["model_run_settings"]
        if (not isinstance(settings, dict) or
                _canonical(settings.get("condition")) != _canonical(expected)):
            raise InputVersionError("Model settings and recorded language condition disagree")
    return task_for_condition(language, base_task=base_task)


def verify_run_inputs(record, manifest_path):
    """Verify retained inputs and the current version before any grading occurs.

    A stale or incomplete source/code snapshot is an evidence-version error, not
    a model failure. The caller must restore the original checkout/version rather
    than replace hashes or silently grade using newer source transcriptions.
    """
    try:
        manifest_path = Path(manifest_path)
        manifest = _read_json(manifest_path)
        if manifest.get("task_id") != TASK_ID:
            raise InputVersionError("Manifest does not identify the selected government task")
        if manifest.get("input_files_unchanged_during_run") is not True:
            raise InputVersionError("Manifest does not confirm unchanged inputs for the completed run")
        hashes = manifest.get("sha256")
        if not isinstance(hashes, dict) or not hashes:
            raise InputVersionError("Manifest needs a nonempty sha256 input map")
        missing = required_input_paths() - set(hashes)
        if missing:
            raise InputVersionError("Manifest omits required inputs: " + ", ".join(sorted(missing)))
        snapshot_root = (manifest_path.parent / "inputs").resolve()
        if not snapshot_root.is_relative_to(manifest_path.parent.resolve()):
            raise InputVersionError("Snapshot directory escapes the manifest directory")
        for relative, digest in sorted(hashes.items()):
            if type(digest) is not str or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
                raise InputVersionError(f"Invalid SHA-256 digest for input: {relative}")
            snapshot = _safe_path(snapshot_root, relative)
            current = _safe_path(ROOT, relative)
            if not snapshot.is_file():
                raise InputVersionError(f"Retained input is missing: {relative}")
            if hashlib.sha256(snapshot.read_bytes()).hexdigest() != digest:
                raise InputVersionError(f"Retained input failed hash verification: {relative}")
            if not current.is_file():
                raise InputVersionError(f"Current checkout is missing recorded input: {relative}")
            if hashlib.sha256(current.read_bytes()).hexdigest() != digest:
                raise InputVersionError(f"Current checkout differs from the run's input version: {relative}")
        # Hash identity alone does not prove the complete corpus was constructed
        # correctly; verify page coverage and raw-to-derived bindings as well.
        from domains.government.scenarios.lb_civil_extract_inquiry.tools import trusted_corpus
        trusted_corpus()
        base_task = _read_json(snapshot_root / PACKAGE_RELATIVE / "task.json")
        task = _task_for_recorded_condition(record, manifest, base_task)
        database = _read_json(snapshot_root / PACKAGE_RELATIVE / "db.json")
        if _canonical(record.get("task")) != _canonical(task):
            raise InputVersionError("Recorded task differs from the retained task version")
        if _canonical(record.get("initial_state")) != _canonical(database):
            raise InputVersionError("Recorded initial evidence differs from the retained database")
        return manifest
    except InputVersionError:
        raise
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        raise InputVersionError(f"Cannot verify the recorded input version: {exc}") from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path,
                        help="Run manifest; defaults to record's directory. For a replay case, pass its batch manifest.")
    args = parser.parse_args(argv)
    try:
        record = _read_json(args.record)
        review = _read_json(args.review)
    except (OSError, ValueError) as exc:
        parser.error(f"Cannot read record/review: {exc}")
    if not isinstance(record, dict) or record.get("task", {}).get("task_id") != TASK_ID:
        parser.error("This command grades GOV-GI-LB-001-ar only")
    try:
        verify_run_inputs(record, args.manifest or args.record.parent / "manifest.json")
    except InputVersionError as exc:
        parser.error(f"Input-version verification failed: {exc}. Use the original run manifest and "
                     "restore its exact source/code version before grading; do not replace recorded hashes.")
    if not isinstance(review, dict) or review.get("review_kind") != "human":
        parser.error("Provide an actual completed human review; fixture labels are not human ratings")
    if record.get("input_files_unchanged_during_run") is False:
        parser.error("Changed run inputs invalidate this episode; retain it as an infrastructure failure")
    result = evaluate_run(record, review)
    if "condition" in record:
        result["condition"] = record["condition"]
    with args.output.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Evaluation: {result['evaluation_status']}; task_success: {result['task_success']}")
    print(f"Result: {args.output}")
    # A normally evaluated model failure is valid output, not a broken command.
    return 0 if result["evaluation_status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
