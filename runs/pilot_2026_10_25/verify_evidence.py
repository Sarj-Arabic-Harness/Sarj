#!/usr/bin/env python3
"""Verify the retained final pilot locally without extracting or modifying it."""

import collections
import hashlib
import json
from pathlib import Path
import zipfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    root = Path(__file__).resolve().parent
    index = json.loads((root / "summary.json").read_text(encoding="utf-8"))
    checksum_lines = {
        path: digest
        for digest, path in (
            line.split(maxsplit=1)
            for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
    totals = collections.Counter()
    statuses = collections.Counter()
    for archive in index["archives"]:
        path = root / archive["path"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        require(digest == archive["sha256"], f"Archive checksum mismatch: {path.name}")
        require(digest == checksum_lines[archive["path"]], "Checksum indexes disagree")
        with zipfile.ZipFile(path) as bundle:
            manifest = json.loads(bundle.read("EXPORT_MANIFEST.json"))
            require(len(manifest["files"]) == archive["export_payload_files"],
                    "Payload count differs from index")
            for name, metadata in manifest["files"].items():
                expected = metadata["sha256"] if isinstance(metadata, dict) else metadata
                actual = hashlib.sha256(bundle.read(name)).hexdigest()
                require(actual == expected, f"Payload checksum mismatch: {path.name}:{name}")
            records = {name.rsplit("/", 1)[0] for name in bundle.namelist()
                       if name.endswith("/record.json")}
            evaluations = {name.rsplit("/", 1)[0] for name in bundle.namelist()
                           if name.endswith("/evaluation.json")}
            require(records == evaluations, f"Record/evaluation pairs differ: {path.name}")
            require(len(records) == archive["canonical_records"], "Record count differs")
            archive_statuses = collections.Counter()
            for prefix in sorted(evaluations):
                evaluation = json.loads(bundle.read(prefix + "/evaluation.json"))
                require(evaluation["task_success"] is None, "Official score was changed")
                archive_statuses[evaluation["evaluation_status"]] += 1
            require(dict(archive_statuses) == archive["official_evaluation_statuses"],
                    "Official evaluation status differs from index")
            totals["records"] += len(records)
            totals["payload_files"] += len(manifest["files"])
            statuses.update(archive_statuses)
        print(f"PASS: {archive['id']}: {len(records)} records; archive and payload hashes match")
    require(totals["records"] == index["total_attempts"] == 40, "Expected 40 attempts")
    require(statuses == {"pending_review": 39, "infrastructure_error": 1},
            "Unexpected official result totals")
    print(f"PASS: {totals['records']} attempts, {totals['payload_files']} payload hashes; "
          "39 pending review, 1 infrastructure error. No scoring or API calls made.")


if __name__ == "__main__":
    main()
