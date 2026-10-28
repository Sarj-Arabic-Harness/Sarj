#!/usr/bin/env python3
"""Verify frozen source packages and final evidence offline; never score a model."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = (
    "sarj-staged-full-loop-v1",
    "sarj-staged-allam-full-loop-v1",
    "sarj-openai-api-v2",
)


def verify_package(package):
    manifest = json.loads((package / "MANIFEST.json").read_text(encoding="utf-8"))
    for relative, expected in manifest.items():
        path = (package / relative).resolve()
        if not path.is_relative_to(package.resolve()):
            raise ValueError(f"Path leaves package: {relative}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Source changed: {package.name}/{relative}")
    # Reject accidental additional publishable sources while ignoring local caches.
    actual = {
        path.relative_to(package).as_posix()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
        and path.suffix not in {".pyc", ".pyo"} and path.name != ".DS_Store"
    }
    if actual != set(manifest) | {"MANIFEST.json"}:
        raise ValueError(f"Unexpected or missing package files: {package.name}")
    print(f"PASS: {package.name}: {len(manifest)} source hashes", flush=True)
    return {
        relative.removeprefix("snapshot/"): digest
        for relative, digest in manifest.items() if relative.startswith("snapshot/")
    }


def main():
    snapshots = [verify_package(ROOT / "experiments/packages" / name) for name in PACKAGES]
    if not snapshots[0] == snapshots[1] == snapshots[2] or len(snapshots[0]) != 111:
        raise ValueError("The three frozen benchmark snapshots differ")
    subprocess.run(
        [sys.executable, str(ROOT / "runs/pilot_2026_10_25/verify_evidence.py")],
        check=True,
    )
    print("PASS: final artifacts unchanged; no model calls or grading performed.")


if __name__ == "__main__":
    main()
