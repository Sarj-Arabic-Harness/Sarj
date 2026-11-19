"""Verify trusted curation files without requiring Git history at execution time."""
from collections import Counter
import hashlib
import json
from pathlib import Path


MANIFEST_REF = "integrations/pilot_curation/source_manifest.json"


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verified_source(root):
    root = Path(root).resolve(strict=True)
    manifest = read(root / MANIFEST_REF)
    if manifest.get("schema_version") != "sarj-full-curation-source-v1":
        raise ValueError("Unsupported curation source manifest")
    source = (root / manifest["source_prefix"]).resolve(strict=True)
    if not source.is_relative_to(root):
        raise ValueError("Curation source must remain inside the repository")
    entries = manifest["tasks"]
    if (len(entries) != 190 or len({x["task_id"] for x in entries}) != 190
            or Counter(x["domain"] for x in entries) != {"islamic": 95, "commercial": 95}):
        raise ValueError("Expected 95 unique source identities from each curation domain")
    for name, expected in manifest["files"].items():
        path = (source / name).resolve(strict=True)
        if Path(name).is_absolute() or not path.is_relative_to(source) or not path.is_file():
            raise ValueError("Invalid curation source asset")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("Curation source changed: " + name)
    for entry in entries:
        package = Path(entry["package"])
        if (package.parts[0] != "curation" or len(package.parts) != 4
                or not all(p.isidentifier() for p in package.parts)):
            raise ValueError("Invalid trusted curation package")
        name = (package / "task.json").as_posix()
        if manifest["files"].get(name) != entry["task_sha256"]:
            raise ValueError("Curation task hash differs from manifest")
        task = read(source / name)
        if task["task_id"] != entry["task_id"] or task["domain"] != entry["domain"]:
            raise ValueError("Curation manifest identity mismatch")
    return source, manifest
