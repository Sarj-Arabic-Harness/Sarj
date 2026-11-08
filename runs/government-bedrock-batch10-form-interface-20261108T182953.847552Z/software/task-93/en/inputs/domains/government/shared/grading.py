"""Common strict snapshot checks and human-review CLI for government tasks.

Task-specific graders retain their source, condition and artifact verification.
These helpers do not select a task from untrusted record/module paths, generate
ratings, overwrite outputs or repair missing evidence.
"""
import argparse
from contextlib import nullcontext
import hashlib
import json
from pathlib import Path
import re

from evaluation.evaluate import digest_record, evaluate_run


class InputVersionError(ValueError):
    """The selected evidence cannot be graded with this checkout/version."""


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def safe_path(base, relative):
    if (type(relative) is not str or not relative or "\\" in relative or
            Path(relative).is_absolute() or ".." in Path(relative).parts or
            Path(relative).as_posix() != relative or relative == "."):
        raise InputVersionError("Manifest paths must be canonical checkout-relative paths")
    base = base.resolve()
    target = (base / relative).resolve()
    if not target.is_relative_to(base):
        raise InputVersionError(f"Manifest input escapes its evidence root: {relative}")
    return target


def verify_snapshot(root, record, manifest_path, manifest, required):
    """Verify complete retained inputs AND this checkout before evaluating."""
    if manifest.get("input_files_unchanged_during_run") is not True:
        raise InputVersionError("Manifest does not confirm unchanged inputs for the completed run")
    if record.get("input_files_unchanged_during_run") is False:
        raise InputVersionError("Recorded inputs changed during the episode")
    hashes = manifest.get("sha256")
    if not isinstance(hashes, dict) or not hashes:
        raise InputVersionError("Manifest needs a nonempty sha256 input map")
    missing = required - set(hashes)
    if missing:
        raise InputVersionError("Manifest omits required inputs: " + ", ".join(sorted(missing)))
    snapshot_root = (manifest_path.parent / "inputs").resolve()
    if not snapshot_root.is_relative_to(manifest_path.parent.resolve()):
        raise InputVersionError("Snapshot directory escapes the manifest directory")
    for relative, digest in sorted(hashes.items()):
        if type(digest) is not str or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise InputVersionError(f"Invalid SHA-256 digest for input: {relative}")
        snapshot, current = safe_path(snapshot_root, relative), safe_path(root, relative)
        if not snapshot.is_file():
            raise InputVersionError(f"Retained input is missing: {relative}")
        if hashlib.sha256(snapshot.read_bytes()).hexdigest() != digest:
            raise InputVersionError(f"Retained input failed hash verification: {relative}")
        if not current.is_file():
            raise InputVersionError(f"Current checkout is missing recorded input: {relative}")
        if hashlib.sha256(current.read_bytes()).hexdigest() != digest:
            raise InputVersionError(f"Current checkout differs from the run's input version: {relative}")
    return snapshot_root


def apply_review(record, review, *, task_id, episode_directory=None,
                 artifact_context=None, require_outcome_branch=True):
    """Consume supplied human ratings, leaving task semantics with its evaluator."""
    if (not isinstance(record, dict) or not isinstance(record.get("task"), dict) or
            record["task"].get("task_id") != task_id):
        raise ValueError(f"This review entry point accepts {task_id} only")
    if not isinstance(review, dict) or review.get("review_kind") != "human":
        raise ValueError("Provide an actual completed human review; fixture/AI labels are not human ratings")
    if review.get("run_digest") != digest_record(record):
        raise ValueError("Review does not match this exact run digest")
    if not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip():
        raise ValueError("An identified human reviewer is required")
    quality = review.get("quality")
    if require_outcome_branch and (not isinstance(quality, dict) or
            quality.get("outcome_branch") not in {"confirmed_success", "confirmed_failure", "unconfirmed"}):
        raise ValueError("Human Quality review must select the observed-outcome checklist branch")
    context = (artifact_context(episode_directory)
               if artifact_context is not None and episode_directory is not None else nullcontext())
    with context:
        result = evaluate_run(record, review)
    if result["evaluation_status"] != "complete":
        raise ValueError("Human review did not produce a complete evaluation: " +
                         result.get("error", result["evaluation_status"]))
    result["condition"] = record["condition"]
    return result


def grade_main(argv, *, description, task_id, verify_inputs, apply_human_review,
               artifacts=False):
    """Common CLI; a reviewed model failure is a valid grading result."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path,
                        help="Episode manifest; for a software case pass its batch manifest")
    args = parser.parse_args(argv)
    try:
        record, review = read_json(args.record), read_json(args.review)
    except (OSError, ValueError) as exc:
        parser.error(f"Cannot read record/review: {exc}")
    if (not isinstance(record, dict) or not isinstance(record.get("task"), dict) or
            record["task"].get("task_id") != task_id):
        parser.error(f"This command grades {task_id} only")
    manifest_path = args.manifest or args.record.parent / "manifest.json"
    try:
        verify_inputs(record, manifest_path)
    except InputVersionError as exc:
        parser.error(f"Input-version verification failed: {exc}. Restore the exact source/code "
                     "version used by the run; do not replace its recorded hashes.")
    try:
        kwargs = {"episode_directory": manifest_path.parent} if artifacts else {}
        result = apply_human_review(record, review, **kwargs)
    except ValueError as exc:
        parser.error(str(exc))
    try:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    except OSError as exc:
        parser.error(f"Cannot create a new result file: {exc}")
    print(f"Evaluation: {result['evaluation_status']}; task_success: {result['task_success']}")
    print(f"Result: {args.output}")
    return 0
