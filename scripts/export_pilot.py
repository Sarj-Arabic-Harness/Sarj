"""Export the current local pilot code and verified data, without Git or secrets."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from integrations.pilot_data import inspect_data

FOLDERS = ("runtime", "evaluation", "domains", "pilot", "packs", "integrations", "configs",
           "examples", "scripts", "tests", "verification", "benchmark_intake", "benchmark",
           "curated", "expansion", "source_bank", "docs", "notebooks")
ROOT_FILES = ("README.md", "LICENSE", "LICENSE.md", "pyproject.toml", "uv.lock", "benchmark.current.json",
              ".gitignore", ".gitattributes", "PORTABLE_BASELINE.json")
SOURCE_SPECS = (
    ("integrations/pilot_native/source_manifest.json", "integrations/native_engine/source"),
    ("integrations/pilot_curation/source_manifest.json", "integrations/native_engine/source"),
    ("integrations/government_engine/manifest.json", "integrations/government_engine/source"),
)
SOURCE_PREFIXES = {prefix for _, prefix in SOURCE_SPECS}
EXCLUDED_PARTS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules", "runs"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".zip", ".tar", ".gz", ".log", ".pem", ".key"}


def safe_file(root, ref):
    if (not isinstance(ref, str) or not ref or "\\" in ref or PurePosixPath(ref).is_absolute()
            or any(part in {"", ".", ".."} for part in ref.split("/"))):
        raise ValueError("Unsafe export path: " + str(ref))
    path = root / ref
    if path.is_symlink() or not path.resolve().is_relative_to(root) or not path.is_file():
        raise ValueError("Export asset is missing or leaves the project: " + ref)
    return path


def secret_or_history(ref, *, data=False):
    parts = PurePosixPath(ref).parts
    if any(part in (EXCLUDED_PARTS - ({"runs"} if data else set())) for part in parts):
        return True
    return any(part.startswith(".env") or part.startswith("id_rsa") or part.startswith("id_ed25519")
               or part.lower() in {"credentials", "credentials.json", "secrets", "secrets.json", "secrets.toml"}
               for part in parts) or PurePosixPath(ref).suffix in EXCLUDED_SUFFIXES


def collect_files(root, data_report):
    root = Path(root).resolve()
    paths = set()
    for folder in FOLDERS:
        base = root / folder
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            ref = path.relative_to(root).as_posix()
            if (not path.is_file() or secret_or_history(ref)
                    or any(ref == prefix or ref.startswith(prefix + "/") for prefix in SOURCE_PREFIXES)
                    or ref.startswith("curated/cases/")):
                continue
            paths.add(ref)
    for ref in ROOT_FILES:
        if (root / ref).is_file():
            paths.add(ref)
    # The native source trees contain old run folders. Include only the exact
    # validated source manifests, not a recursive copy of those trees.
    for manifest_ref, default_prefix in SOURCE_SPECS:
        manifest_path = safe_file(root, manifest_ref)
        manifest = json.loads(manifest_path.read_text())
        prefix = manifest.get("source_prefix", default_prefix)
        if prefix != default_prefix:
            raise ValueError("Unexpected native source prefix: " + manifest_ref)
        declared_inputs = set(manifest.get("selection", {}).get("additional_input_paths", [])) if manifest_ref == "integrations/government_engine/manifest.json" else set()
        for name, info in manifest["files"].items():
            expected = info["sha256"] if isinstance(info, dict) else info
            # Three byte-pinned historical exports are declared government task
            # inputs. This narrow exception never includes other run records.
            if secret_or_history(name, data=name in declared_inputs):
                raise ValueError("Source manifest unexpectedly includes excluded history/secrets: " + name)
            ref = str(PurePosixPath(prefix) / name)
            path = safe_file(root, ref)
            if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                raise ValueError("Pinned source changed before export: " + ref)
            paths.add(ref)
    # These are the only exceptions to excluding runs/: verified source assets
    # and the three prepared data files, never experiment results or transcripts.
    for ref, expected in data_report.get("verified_files", {}).items():
        if secret_or_history(ref, data=True):
            raise ValueError("Data receipt includes excluded secrets or code artifacts: " + ref)
        path = safe_file(root, ref)
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("Verified source data changed before export: " + ref)
        paths.add(ref)
    if data_report.get("status") == "ready":
        for name in ("tasks.ar.json", "manifest.json", "receipt.json"):
            ref = "runs/pilot100-data/" + name
            if (root / ref).is_file():
                paths.add(ref)
    # Never accidentally export other generated task arrays/clinical collections.
    for ref in ("packs/curated/ar/tasks.json", "packs/curated/en/tasks.json", "packs/capabilities/ar/tasks.json"):
        paths.discard(ref)
    return {ref: safe_file(root, ref) for ref in sorted(paths)}


def export_pilot(root, output, *, profile="pilot100"):
    root, output = Path(root).resolve(), Path(output).resolve()
    if profile not in {"pilot100", "pilot52"}:
        raise ValueError("Unknown export profile")
    selected = 100
    profile_metadata = {}
    if profile == "pilot52":
        from scripts.pilot52 import cohort, COUNTS
        selected = len(cohort(root))
        profile_metadata = {"profile": "pilot52-conversational-v1", "domain_counts": COUNTS,
                            "entrypoint": "scripts/pilot52.py", "notebook": "notebooks/pilot52.ipynb",
                            "selection": "configs/pilot52/selection.json",
                            "live_smoke_required": True}
    data = inspect_data(root)
    paths = collect_files(root, data)
    prepared = (root / "runs/pilot100-data/manifest.json").is_file()
    if data["status"] == "ready" and prepared:
        from integrations.pilot_data.pack import register
        from runtime.packs import PackRegistry
        register(PackRegistry(), root)
    manifest = {"schema_version": "sarj-portable-export-v1", "source": "current_local_working_files",
                "selected_tasks": selected, **profile_metadata,
                "full_pilot_data_ready": data["status"] == "ready" and prepared,
                "prepared_source_subset": prepared,
                "source_data": data,
                "files": {ref: hashlib.sha256(path.read_bytes()).hexdigest() for ref, path in paths.items()},
                "notice": "This is a hash-pinned local source snapshot, not benchmark approval or model validation. Missing source data remains a run blocker."}
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError("Archive already exists; choose a new output name")
    fd, temporary = tempfile.mkstemp(prefix=".pilot-export-", suffix=".zip", dir=output.parent)
    os.close(fd)
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for ref, path in paths.items():
                content = path.read_bytes()
                if hashlib.sha256(content).hexdigest() != manifest["files"][ref]:
                    raise ValueError("Working source changed during export; create a fresh snapshot: " + ref)
                archive.writestr("sarj-portable-pilot/" + ref, content)
            archive.writestr("sarj-portable-pilot/PORTABLE_EXPORT.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        os.link(temporary, output)
    finally:
        os.unlink(temporary)
    return {"archive": str(output), "files": len(paths), "bytes": output.stat().st_size,
            "selected_tasks": selected, "profile": profile,
            "full_pilot_data_ready": manifest["full_pilot_data_ready"],
            "missing_source_files": len(data.get("missing", [])),
            "notice": "Transfer once; run the same CLI locally, on a CPU notebook, or on another host."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--profile", choices=("pilot100", "pilot52"), default="pilot100")
    args = parser.parse_args(argv)
    try:
        result = export_pilot(args.root, args.output, profile=args.profile)
    except (ValueError, OSError, KeyError) as exc:
        print("Export blocked: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
