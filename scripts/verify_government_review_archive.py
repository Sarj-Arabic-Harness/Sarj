#!/usr/bin/env python3
"""Verify archived bytes and their original manifests; no model calls or grading.

The optional Git-index check also verifies the bytes staged for publication,
catching line-ending conversion or accidentally omitted files before a push.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

MANIFEST = "docs/government/review_archive.json"
SHA256 = re.compile(r"[0-9a-f]{64}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe_path(root, relative):
    require(isinstance(relative, str), "Archive path must be text")
    path = PurePosixPath(relative)
    require(not path.is_absolute() and path.parts and ".." not in path.parts
            and path.as_posix() == relative, "Unsafe archive path: " + relative)
    target = root.joinpath(*path.parts)
    require(target.resolve().is_relative_to(root), "Path escapes archive root: " + relative)
    require(not target.is_symlink(), "Symlink is not archived evidence: " + relative)
    return target


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify_git_index(root, hashes, directories):
    """Read staged blobs without changing the index, checkout or evidence."""
    paths = [entry["path"] for entry in directories]
    output = subprocess.check_output(
        ["git", "ls-files", "--stage", "-z", "--", *paths], cwd=root)
    staged = {}
    prefixes = {path + "/" for path in paths}
    for row in output.split(b"\0"):
        if not row:
            continue
        metadata, path = row.split(b"\t", 1)
        mode, oid, stage = metadata.split()
        name = path.decode("utf-8")
        if any(name.startswith(prefix) for prefix in prefixes):
            require(name in hashes, "Unindexed evidence is staged: " + name)
        if name in hashes:
            require(mode in (b"100644", b"100755") and stage == b"0",
                    "Invalid Git index entry: " + name)
            staged[name] = oid
    require(set(staged) == set(hashes), "Git index omits archived files")
    process = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for name, oid in staged.items():
            process.stdin.write(oid + b"\n")
            process.stdin.flush()
            header = process.stdout.readline().split()
            require(len(header) == 3 and header[1] == b"blob",
                    "Cannot read staged blob: " + name)
            remaining = int(header[2])
            digest = hashlib.sha256()
            while remaining:
                data = process.stdout.read(min(remaining, 1024 * 1024))
                require(bool(data), "Truncated staged blob: " + name)
                digest.update(data)
                remaining -= len(data)
            require(process.stdout.read(1) == b"\n", "Invalid Git blob boundary")
            require(digest.hexdigest() == hashes[name],
                    "Staged bytes differ from original archive: " + name)
    finally:
        process.stdin.close()
        process.stdout.close()
        if process.poll() is None:
            process.terminate()
        process.wait()
    return len(staged)


def verify(root, *, git_index=False, manifest_path=MANIFEST):
    root = Path(root).resolve()
    manifest = read_json(safe_path(root, manifest_path))
    require(manifest.get("schema_version") == "1", "Unknown archive schema")
    hashes = manifest.get("sha256")
    require(isinstance(hashes, dict) and bool(hashes), "Missing archive checksums")
    directories = manifest.get("directories")
    require(isinstance(directories, list) and bool(directories), "Missing archive directories")
    prefixes = [entry["path"] + "/" for entry in directories]
    require(len(prefixes) == len(set(prefixes)), "Repeated archive directory")
    byte_counts = {}
    for name, expected in hashes.items():
        require(isinstance(expected, str) and SHA256.fullmatch(expected),
                "Invalid checksum: " + name)
        require(sum(name.startswith(prefix) for prefix in prefixes) == 1,
                "File must belong to one declared directory: " + name)
        path = safe_path(root, name)
        data = path.read_bytes()
        require(hashlib.sha256(data).hexdigest() == expected,
                "Archived file is changed: " + name)
        byte_counts[name] = len(data)
    for entry, prefix in zip(directories, prefixes):
        names = [name for name in hashes if name.startswith(prefix)]
        directory = safe_path(root, entry["path"])
        found = {path.relative_to(root).as_posix() for path in directory.rglob("*")
                 if path.is_file() or path.is_symlink()}
        require(found == set(names), "Frozen directory file set differs: " + entry["path"])
        require(entry["file_count"] == len(names) and
                entry["bytes"] == sum(byte_counts[name] for name in names),
                "Directory totals differ: " + entry["path"])
    counts = manifest["counts"]
    require(counts["files"] == len(hashes) and counts["directories"] == len(directories)
            and counts["bytes"] == sum(byte_counts.values()), "Archive totals differ")

    def retained_hash(path, digest):
        relative = path.relative_to(root).as_posix()
        require(hashes.get(relative) == digest,
                "Original manifest does not match archived bytes: " + relative)

    input_manifests = snapshot_indexes = 0
    for name in hashes:
        path = root / name
        if path.name == "manifest.json" and (path.parent / "inputs").is_dir():
            original = read_json(path)
            mapping = original.get("sha256")
            require(isinstance(mapping, dict) and bool(mapping),
                    "Input manifest is missing checksums: " + name)
            for relative, digest in mapping.items():
                target = safe_path((path.parent / "inputs").resolve(), relative)
                retained_hash(target, digest)
            input_manifests += 1
        elif path.name == "snapshot_index.json":
            for item in read_json(path)["files"]:
                target = safe_path(root, item["path"])
                retained_hash(target, item["sha256"])
                require(byte_counts[item["path"]] == item["bytes"],
                        "Original snapshot size differs: " + item["path"])
            snapshot_indexes += 1

    episodes = planned_bindings = 0
    for entry in directories:
        if entry["kind"] not in {"actual_model_pair", "actual_model_pair_collection"}:
            continue
        pair = safe_path(root, entry["path"])
        plan = read_json(pair / "plan.json")
        planned_hashes = plan.get("input_sha256_before_inference")
        task_hashes = plan.get("task_input_sha256_before_inference")
        if task_hashes is not None:
            require(isinstance(task_hashes, dict) and bool(task_hashes),
                    "Missing per-task prospective input hashes")
        if planned_hashes is not None and (pair / "inputs").is_dir():
            for relative, digest in planned_hashes.items():
                retained_hash(safe_path((pair / "inputs").resolve(), relative), digest)
        for language in entry["episodes"]:
            directory = pair / language
            record = read_json(directory / "record.json")
            canonical = json.dumps(record, ensure_ascii=False, sort_keys=True,
                                   separators=(",", ":"), allow_nan=False).encode("utf-8")
            digest = hashlib.sha256(canonical).hexdigest()
            template = read_json(directory / "review.template.json")
            require(template["run_digest"] == digest,
                    "Review template is not bound to the retained record")
            require(template["reviewer"] == "" and
                    all(check["passed"] is None for check in template["checks"].values()),
                    "Original unfilled review template has changed")
            episode_manifest = read_json(directory / "manifest.json")
            if planned_hashes is not None:
                require(episode_manifest["sha256"] == planned_hashes,
                        "Episode input hashes differ from the pre-inference plan")
            if task_hashes is not None:
                task = record.get("task")
                task_id = task.get("task_id") if isinstance(task, dict) else None
                require(isinstance(task_id, str) and task_id in task_hashes,
                        "Episode task is absent from the pre-inference plan")
                require(episode_manifest["sha256"] == task_hashes[task_id],
                        "Episode input hashes differ from its task's pre-inference plan")
            if planned_hashes is not None or task_hashes is not None:
                planned_bindings += 1
            episodes += 1
    # New batch archives count every retained API trial, including a request
    # rejected before inference. Keep response-bearing model counts separate.
    require(episodes == counts.get("api_trial_records", counts["actual_model_episodes"]),
            "API trial/episode record count differs")
    staged_files = verify_git_index(root, hashes, directories) if git_index else None
    return {"archive_files_verified": len(hashes), "archive_directories": len(directories),
            "archive_bytes": sum(byte_counts.values()), "original_input_manifests_verified": input_manifests,
            "original_source_indexes_verified": snapshot_indexes,
            "model_records_and_review_template_digests_verified": episodes,
            "prospective_episode_input_bindings_verified": planned_bindings,
            "git_index_files_verified": staged_files, "model_calls": 0,
            "human_reviews_performed": 0}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--manifest", default=MANIFEST,
                        help="Repository-relative checksum manifest; defaults to the historical archive")
    parser.add_argument("--git-index", action="store_true", help="Also verify exact staged Git blobs")
    args = parser.parse_args(argv)
    try:
        result = verify(args.root, git_index=args.git_index, manifest_path=args.manifest)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print("Archive verification failed: " + str(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
