#!/usr/bin/env python3
"""Import a pinned, explicit MathDial subset; never run upstream code or models.

Default operation is offline verification. ``--download`` fetches the public
artifact and re-creates selected raw records and the adaptation handoff payload.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "benchmark" / "sources"
ATTRIBUTION = (
    "MathDial: Jakub Macina, Nico Daheim, Sankalan Chowdhury, Tanmay Sinha, "
    "Manu Kapur, Iryna Gurevych, and Mrinmaya Sachan (2023), Findings of EMNLP, "
    "pp. 5602–5621. https://aclanthology.org/2023.findings-emnlp.372/"
)
CONTENT_BOUNDARY = (
    "Problem + complete student incorrect attempt may be exposed in adapted tasks. "
    "Keep upstream ground truth, full conversation, student profile, teacher "
    "annotations and this audit host-only. Arabic is a new draft adaptation."
)


class SourceImportError(ValueError):
    """The pinned artifact, record identity, or local import does not match."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise SourceImportError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(data: bytes | str):
    return json.loads(data, object_pairs_hook=_unique_object,
                      parse_constant=lambda value: (_ for _ in ()).throw(
                          SourceImportError(f"Nonfinite JSON number: {value}")))


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def _identity(item) -> None:
    if not re.fullmatch(r"mathdial-train-[0-9]+-s[0-9]+-r[0-9]{4}", item["source_id"]):
        raise SourceImportError("Unsafe source ID")
    index = item["row_index_zero_based"]
    if type(index) is not int or index < 0:
        raise SourceImportError("Invalid explicit source row index")


def make_payload(config, item, record):
    return {
        "source_id": item["source_id"],
        "upstream_url": config["url"],
        "revision": config["revision"],
        "row_index_zero_based": item["row_index_zero_based"],
        "qid": item["qid"],
        "scenario": item["scenario"],
        "license": config["license"],
        "attribution": ATTRIBUTION,
        "raw_record_path": f"benchmark/sources/raw/mathdial/{item['source_id']}.json",
        "problem_en": record["question"],
        "student_attempt_en": record["student_incorrect_solution"],
        "student_work_nonempty_lines_en": [
            line.strip() for line in record["student_incorrect_solution"].splitlines() if line.strip()
        ],
        "upstream_ground_truth_en": record["ground_truth"],
        "audit": item["audit"],
        "content_boundary": CONTENT_BOUNDARY,
    }


def import_mathdial(artifact: bytes, source_root: Path = SOURCES, *, retrieved_at=None):
    config = load_json((source_root / "mathdial_selection.json").read_bytes())
    if sha256(artifact) != config["artifact_sha256"]:
        raise SourceImportError("Upstream artifact SHA-256 differs from the pinned selection")
    lines = artifact.splitlines(keepends=True)
    prepared, seen = [], set()
    # Validate everything before writing any raw record.
    for item in config["items"]:
        _identity(item)
        if item["source_id"] in seen:
            raise SourceImportError("Duplicate selected source ID")
        seen.add(item["source_id"])
        try:
            raw = lines[item["row_index_zero_based"]]
        except IndexError as exc:
            raise SourceImportError("Selected row is absent") from exc
        if sha256(raw) != item["raw_record_sha256"]:
            raise SourceImportError("Selected record SHA-256 differs")
        record = load_json(raw)
        if (record.get("qid"), record.get("scenario")) != (item["qid"], item["scenario"]):
            raise SourceImportError("Selected qid/scenario differs")
        for field in ("question", "student_incorrect_solution", "ground_truth", "conversation"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise SourceImportError(f"Incomplete source record: {field}")
        prepared.append((item, raw, record))
    payload = []
    raw_root = source_root / "raw" / "mathdial"
    raw_root.mkdir(parents=True, exist_ok=True)
    for item, raw, record in prepared:
        # Preserve the complete original JSONL record bytes, including its newline.
        (raw_root / f"{item['source_id']}.json").write_bytes(raw)
        payload.append(make_payload(config, item, record))
    write_json(source_root / "selected" / "mathdial_education_payload.json", payload)
    manifest = {
        "schema_version": "1.0",
        "source": "MathDial",
        "repository": "https://github.com/eth-nlped/mathdial",
        "revision": config["revision"],
        "artifact_path": config["path"],
        "artifact_url": config["url"],
        "artifact_sha256": config["artifact_sha256"],
        "artifact_bytes": len(artifact),
        "artifact_record_count": len(lines),
        "retrieved_at": retrieved_at or datetime.now(timezone.utc).isoformat(),
        "selection_policy": config["selection_policy"],
        "selected_record_count": len(prepared),
        "license": config["license"],
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "license_evidence": "evidence/mathdial_github_README.md",
        "license_discrepancy": {
            "github_declaration": "CC-BY-SA-4.0",
            "huggingface_declaration": "CC-BY-4.0",
            "huggingface_revision": "acc3878459e0bd8c04ab840056572f0b8b1abe1f",
            "decision": "Import pinned GitHub data and retain its explicit CC-BY-SA-4.0 terms; document the differing card rather than resolve author intent.",
        },
        "attribution": ATTRIBUTION,
        "student_origin": "LLM-simulated student; human teacher dialogue, according to the upstream paper and README.",
        "problem_ancestry": {
            "dataset": "GSM8K",
            "evidence": "MathDial paper, section 3: dialogues based on GSM8K math word problems.",
            "license_notice": "evidence/GSM8K_LICENSE.txt",
            "license": "MIT; Copyright (c) 2021 OpenAI",
        },
        "transformations": "Raw records unchanged. Handoff extracts English problem/attempt and nonempty work lines; local math audit added; Arabic adaptation is new and unreviewed.",
        "selected_records": [
            {key: item[key] for key in ("source_id", "row_index_zero_based", "qid", "scenario", "raw_record_sha256")}
            for item, _, _ in prepared
        ],
    }
    write_json(source_root / "mathdial_import_manifest.json", manifest)
    return manifest


def verify_import(source_root: Path = SOURCES):
    config = load_json((source_root / "mathdial_selection.json").read_bytes())
    manifest = load_json((source_root / "mathdial_import_manifest.json").read_bytes())
    payload = load_json((source_root / "selected" / "mathdial_education_payload.json").read_bytes())
    if (manifest["artifact_sha256"] != config["artifact_sha256"]
            or manifest["revision"] != config["revision"]
            or manifest["license"] != config["license"]
            or manifest["attribution"] != ATTRIBUTION):
        raise SourceImportError("Manifest differs from the pinned artifact")
    if len(payload) != len(config["items"]) or manifest["selected_record_count"] != len(payload):
        raise SourceImportError("Selected record count differs")
    expected_records = []
    for index, item in enumerate(config["items"]):
        _identity(item)
        path = source_root / "raw" / "mathdial" / f"{item['source_id']}.json"
        raw = path.read_bytes()
        if sha256(raw) != item["raw_record_sha256"]:
            raise SourceImportError(f"Raw selected record changed: {item['source_id']}")
        record = load_json(raw)
        if (record.get("qid"), record.get("scenario")) != (item["qid"], item["scenario"]):
            raise SourceImportError("Raw record identity differs")
        if payload[index] != make_payload(config, item, record):
            raise SourceImportError("Adaptation handoff no longer agrees with raw record/audit")
        expected_records.append({key: item[key] for key in (
            "source_id", "row_index_zero_based", "qid", "scenario", "raw_record_sha256")})
    if manifest["selected_records"] != expected_records:
        raise SourceImportError("Manifest record identities differ")
    evidence_manifest = load_json((source_root / "evidence" / "manifest.json").read_bytes())
    for evidence in evidence_manifest:
        path_ref = evidence.get("path")
        if path_ref is None:
            continue  # Explicitly inspected-but-unretained or unavailable evidence.
        prefix = "benchmark/sources/"
        if not path_ref.startswith(prefix):
            raise SourceImportError("Evidence path is outside the source bundle")
        path = (source_root / path_ref[len(prefix):]).resolve()
        if not path.is_relative_to(source_root.resolve()):
            raise SourceImportError("Evidence path escapes the source bundle")
        if sha256(path.read_bytes()) != evidence["sha256"]:
            raise SourceImportError("Retained license/method evidence changed")
    return {"source": "MathDial", "verified_records": len(payload), "revision": config["revision"],
            "license": config["license"], "network_used": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="Reimport the explicit subset from the pinned public URL")
    args = parser.parse_args(argv)
    if args.download:
        config = load_json((SOURCES / "mathdial_selection.json").read_bytes())
        expected_url = (f"https://raw.githubusercontent.com/eth-nlped/mathdial/"
                        f"{config['revision']}/data/train.jsonl")
        if config["url"] != expected_url or not re.fullmatch(r"[0-9a-f]{40}", config["revision"]):
            raise SourceImportError("Source URL must be the pinned public MathDial artifact")
        with urllib.request.urlopen(config["url"], timeout=30) as response:
            artifact = response.read(25_000_001)
        if len(artifact) > 25_000_000:
            raise SourceImportError("Source exceeds the 25 MB import bound")
        import_mathdial(artifact)
    print(json.dumps(verify_import(), ensure_ascii=False))


if __name__ == "__main__":
    main()
