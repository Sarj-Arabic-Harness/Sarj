#!/usr/bin/env python3
"""Apply a completed, evidence-bound HUMAN review to a Lebanese identity preparation episode.

This entry point verifies the exact source/code snapshot before evaluation. It
never creates review ratings, changes historical hashes or promotes fixture/AI
annotations to human review. A valid reviewed model failure is a successful CLI
operation with task_success=false.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.evaluate import digest_record, evaluate_run
from scripts.grade_government import InputVersionError, _canonical, _read_json, _safe_path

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
        if manifest.get("input_files_unchanged_during_run") is not True:
            raise InputVersionError("Manifest does not confirm unchanged inputs for the completed run")
        if record.get("input_files_unchanged_during_run") is False:
            raise InputVersionError("Recorded inputs changed during the episode")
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
    """Consume caller-supplied ratings; never fabricate or infer human approval."""
    if not isinstance(review, dict) or review.get("review_kind") != "human":
        raise ValueError("Provide an actual completed human review; fixture/AI labels are not human ratings")
    if review.get("run_digest") != digest_record(record):
        raise ValueError("Review does not match this exact run digest")
    if not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip():
        raise ValueError("An identified human reviewer is required")
    if episode_directory is None:
        result = evaluate_run(record, review)
    else:
        from domains.government.scenarios.lb_identity_replacement.checks import artifact_context
        with artifact_context(episode_directory):
            result = evaluate_run(record, review)
    if result["evaluation_status"] != "complete":
        raise ValueError("Human review did not produce a complete evaluation: " +
                         result.get("error", result["evaluation_status"]))
    result["condition"] = record["condition"]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path,
                        help="Episode manifest; defaults to record's directory")
    args = parser.parse_args(argv)
    try:
        record, review = _read_json(args.record), _read_json(args.review)
    except (OSError, ValueError) as exc:
        parser.error(f"Cannot read record/review: {exc}")
    if (not isinstance(record, dict) or not isinstance(record.get("task"), dict)
            or record["task"].get("task_id") != TASK_ID):
        parser.error(f"This command grades {TASK_ID} only")
    try:
        verify_run_inputs(record, args.manifest or args.record.parent / "manifest.json")
    except InputVersionError as exc:
        parser.error(f"Input-version verification failed: {exc}. Restore the exact source/code "
                     "version used by the run; do not replace its recorded hashes.")
    try:
        result = apply_human_review(record, review, episode_directory=(args.manifest or args.record.parent / "manifest.json").parent)
    except ValueError as exc:
        parser.error(str(exc))
    try:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    except OSError as exc:
        parser.error(f"Cannot create a new result file: {exc}")
    print(f"Evaluation: {result['evaluation_status']}; task_success: {result['task_success']}")
    print(f"Result: {args.output}")
    # Task failure is a model outcome, not a command or infrastructure failure.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
