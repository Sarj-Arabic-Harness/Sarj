"""Import pinned data only; never run a teammate's code or create source facts.

The checked-in registries identify the tasks but do not replace the generated
task array. A source checkout/cache supplies its original bytes. All imported
files need a digest from the pinned repository or a digest-verified manifest.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import tempfile

SELECTION_REF = "configs/pilot100/selection.json"
ARRAY_REF = "packs/agent500/ar/tasks.json"
SOURCE_MANIFEST_REF = "packs/agent500/manifest.json"
REGISTRY_REF = "benchmark_intake/submissions/arabic-agent500/catalog.json"
PACK_MANIFEST_REF = "packs/agent500/ar/manifest.json"
OUTPUT_REF = "runs/pilot100-data"
PILOT_MANIFEST_REF = OUTPUT_REF + "/manifest.json"
PILOT_PACK_ID = "sarj-pilot-agent40-ar"
DOMAINS = {"education", "healthcare"}


class DataPreparationError(ValueError):
    """Missing, changed, or unsafe source data; no model failure is implied."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def object_digest(value) -> str:
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True).encode())


def _json(data: bytes, reference: str):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise DataPreparationError(f"Duplicate JSON key in {reference}: {key}")
            result[key] = value
        return result
    try:
        return json.loads(data, object_pairs_hook=pairs,
                          parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    except (ValueError, UnicodeError) as exc:
        raise DataPreparationError(f"Invalid JSON in {reference}: {exc}") from exc


def _path(root: Path, reference: str) -> Path:
    if (not isinstance(reference, str) or not reference or "\\" in reference
            or PurePosixPath(reference).is_absolute()
            or any(part in {"", ".", ".."} for part in reference.split("/"))):
        raise DataPreparationError(f"Expected a safe repository-relative path: {reference!r}")
    target = root / reference
    if not target.resolve().is_relative_to(root.resolve()):
        raise DataPreparationError(f"Source path leaves its checkout: {reference}")
    if target.exists() and not target.is_file():
        raise DataPreparationError(f"Expected a regular data file: {reference}")
    return target


def _load(root: Path, ref: str):
    try:
        return _json(_path(root, ref).read_bytes(), ref)
    except FileNotFoundError as exc:
        raise DataPreparationError(f"Required checked-in metadata is missing: {ref}") from exc


def _hex(value, ref):
    if not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
        raise DataPreparationError(f"Invalid pinned SHA256 for {ref}")
    return value


class _Plan:
    def __init__(self, root, selection_path=None, source_root=None):
        self.root = Path(root).resolve()
        self.source = Path(source_root).resolve() if source_root else None
        if self.source is not None and not self.source.is_dir():
            raise DataPreparationError("Source root must be the teammate checkout/cache directory")
        self.selection_path = Path(selection_path) if selection_path else self.root / SELECTION_REF
        self.selection = _json(self.selection_path.read_bytes(), str(self.selection_path))
        self.rows = [row for row in self.selection["tasks"] if row.get("domain") in DOMAINS]
        ids = [row["task_id"] for row in self.rows]
        if not ids or len(ids) != len(set(ids)):
            raise DataPreparationError("Selected education/healthcare task IDs must be nonempty and unique")
        self.expected = {}
        self.assets = {}
        self.missing = {}
        self.selected = None
        self._metadata()

    def add_hash(self, ref, value):
        _path(self.root, ref)
        value = _hex(value, ref)
        if ref in self.expected and self.expected[ref] != value:
            raise DataPreparationError(f"Conflicting pinned digests for {ref}")
        self.expected[ref] = value

    def _metadata(self):
        manifest = _load(self.root, SOURCE_MANIFEST_REF)
        self.array_hash = _hex(manifest["task_array_sha256"], ARRAY_REF)
        if manifest["task_array"] != ARRAY_REF:
            raise DataPreparationError("Unexpected source task array in pinned manifest")
        self.add_hash(ARRAY_REF, self.array_hash)
        for row in manifest["transformations"]:
            self.add_hash(row["state_ref"], row["state_sha256"])
        for ref in ("curated/manifest.json", "expansion/100/manifest.json"):
            for name, sha in _load(self.root, ref)["files"].items():
                self.add_hash(name, sha)
        expansion = _load(self.root, "expansion/100/manifest.json")
        self.cache_ref = expansion["source_cache_manifest"]
        self.add_hash(self.cache_ref, expansion["source_cache_manifest_sha256"])
        registry_bytes = _path(self.root, REGISTRY_REF).read_bytes()
        registry = _json(registry_bytes, REGISTRY_REF)
        entries = {case["task_ids"]["ar"]: case for family in registry["families"].values()
                   for case in family["cases"]}
        for row in self.rows:
            array_sha = row.get("source_array_sha256", row.get("source_task_array_expected_sha256"))
            registry_sha = row.get("registry_source_sha256", row.get("source_registry_sha256"))
            entry_sha = row.get("registry_entry_sha256", row.get("source_registry_entry_sha256"))
            entry = entries.get(row["task_id"])
            if row.get("source_path") != ARRAY_REF or array_sha != self.array_hash:
                raise DataPreparationError(f"Selection pins a different task array: {row['task_id']}")
            if registry_sha != digest(registry_bytes) or not entry or object_digest(entry) != entry_sha:
                raise DataPreparationError(f"Selection registry identity changed: {row['task_id']}")
            if entry["family"] != row["family"] or entry["source_group_id"] != row["source_group_id"]:
                raise DataPreparationError(f"Selection identity differs from registry: {row['task_id']}")
        self.entries = entries

    def asset(self, ref, *, role, task_id=None, allow_existing_unpinned=False):
        if ref in self.assets:
            if task_id and task_id not in self.assets[ref]["task_ids"]:
                self.assets[ref]["task_ids"].append(task_id)
            return self.assets[ref]["data"]
        path = _path(self.root, ref)
        expected = self.expected.get(ref)
        supplied = False
        if not path.exists() and self.source is not None:
            path = _path(self.source, ref)
            supplied = path.exists()
        if not path.exists():
            self.missing[ref] = {"path": ref, "role": role, "expected_sha256": expected,
                                 "task_ids": [task_id] if task_id else []}
            return None
        if supplied and (expected is None or Path(ref).suffix not in {".json", ".md"}):
            raise DataPreparationError(f"Cannot import unpinned data or executable code: {ref}")
        if expected is None and not allow_existing_unpinned:
            raise DataPreparationError(f"No trusted source digest is available for {ref}")
        data = path.read_bytes()
        actual = digest(data)
        if expected is not None and actual != expected:
            raise DataPreparationError(f"Source digest mismatch for {ref}: expected {expected}, got {actual}")
        if Path(ref).suffix == ".json":
            _json(data, ref)
        self.assets[ref] = {"data": data, "sha256": actual, "role": role,
                            "task_ids": [task_id] if task_id else [], "import": supplied}
        self.missing.pop(ref, None)
        return data

    def cache_manifest(self):
        raw = self.asset(self.cache_ref, role="source_observation_hash_manifest")
        if raw is not None:
            parent = PurePosixPath(self.cache_ref).parent
            for ref, sha in _json(raw, self.cache_ref)["files"].items():
                # Validate the relative entry before joining, even if unselected.
                _path(self.root, ref)
                self.add_hash(str(parent / ref), sha)

    def predicted_dependencies(self):
        """Precise known data prerequisites, even when the task array is absent."""
        for row in self.rows:
            entry = self.entries[row["task_id"]]
            cid = entry["underlying_case_id"]
            if row["domain"] == "education":
                self.asset(f"packs/agent500/state/ar/{row['task_id']}.json",
                           role="initial_state", task_id=row["task_id"])
                continue
            adapted = "-ADAPT-" in cid
            prefix = "runs/expansion-100-20261031/compiled" if adapted else "runs/curated-fhir"
            self.asset(f"{prefix}/fixtures/{cid}.json", role="initial_state", task_id=row["task_id"])
            patient = entry["source_group_id"].removeprefix("medagentbench:patient:")
            if patient == entry["source_group_id"]:
                raise DataPreparationError(f"Unrecognized patient group in registry: {row['task_id']}")
            label = "VS" if row["family"] == "HC3" else "GLU"
            prefix = str(PurePosixPath(self.cache_ref).parent) if adapted else "runs/curated-fhir"
            self.asset(f"{prefix}/observations/{patient}-{label}.json",
                       role="source_observations", task_id=row["task_id"])

    def build(self):
        if any("-ADAPT-" in row["task_id"] for row in self.rows):
            self.cache_manifest()
        raw = self.asset(ARRAY_REF, role="frozen_source_task_array")
        if raw is None:
            self.predicted_dependencies()
            return self.report()
        tasks = _json(raw, ARRAY_REF)
        if not isinstance(tasks, list) or not tasks or any(not isinstance(t, dict) for t in tasks):
            raise DataPreparationError("Source task array must be a nonempty list of objects")
        ids = [task.get("task_id") for task in tasks]
        if any(not isinstance(i, str) or not i for i in ids) or len(ids) != len(set(ids)):
            raise DataPreparationError("Source task array has missing or duplicated task IDs")
        by_id = dict(zip(ids, tasks))
        selected = []
        for row in self.rows:
            task = by_id.get(row["task_id"])
            if task is None:
                raise DataPreparationError(f"Pinned array does not contain selected task {row['task_id']}")
            metadata = task.get("benchmark_metadata", {})
            if (task.get("domain") != row["domain"]
                    or task.get("domain_context", {}).get("pilot_family") != row["family"]
                    or metadata.get("source_group_id") != row["source_group_id"]
                    or metadata.get("capability_profile", {}).get("kind") != row["profile"]
                    or metadata.get("underlying_case_id") != self.entries[row["task_id"]]["underlying_case_id"]):
                raise DataPreparationError(f"Materialized task identity/profile differs from selection: {row['task_id']}")
            for key in ("policy_ref", "tools_ref", "db_ref"):
                self.asset(task["environment"][key], role=key, task_id=task["task_id"],
                           allow_existing_unpinned=key != "db_ref")
            source_ref = task.get("evaluation", {}).get("source_material", {}).get("source_observations_ref")
            if source_ref:
                self.asset(source_ref, role="source_observations", task_id=task["task_id"])
            selected.append(task)
        pack = _load(self.root, PACK_MANIFEST_REF)
        for key in ("references_ref", "sources_ref"):
            if pack.get(key):
                self.asset(pack[key], role=key, allow_existing_unpinned=True)
        self.selected = selected
        return self.report()

    def report(self):
        return {"schema_version": "sarj-pilot-data-status-v1",
                "status": "missing_data" if self.missing else "ready",
                "selection_id": self.selection.get("selection_id"),
                "selected_task_count": len(self.rows),
                "selected_task_ids": [row["task_id"] for row in self.rows],
                "source_task_array": ARRAY_REF, "source_task_array_sha256": self.array_hash,
                "task_definitions_verified": self.selected is not None,
                "selected_task_sha256": ({t["task_id"]: object_digest(t) for t in self.selected}
                                          if self.selected is not None else {}),
                "verified_files": {ref: item["sha256"] for ref, item in sorted(self.assets.items())},
                "missing": list(self.missing.values()),
                "verified_file_count": len(self.assets),
                "files_to_import": [ref for ref, item in self.assets.items() if item["import"]],
                "subset_manifest": PILOT_MANIFEST_REF,
                "note": "Data readiness only; source content approval and model task success are separate."}


def inspect_data(root, selection_path=None, source_root=None):
    """Read-only data readiness. It neither calls models nor executes source code."""
    return _Plan(root, selection_path, source_root).build()


def _write_new(root, ref, data):
    target = _path(root, ref)
    if target.exists():
        if target.read_bytes() != data:
            raise DataPreparationError(f"Refusing to overwrite different existing data: {ref}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    # Recheck after mkdir to reject a redirected parent before writing.
    target = _path(root, ref)
    fd, temp = tempfile.mkstemp(prefix=".pilot-import-", dir=target.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        # Hard link publishes the complete file without overwriting a racing file.
        try:
            os.link(temp, target)
        except FileExistsError:
            if target.read_bytes() != data:
                raise DataPreparationError(f"Data appeared during import; not overwritten: {ref}")
    finally:
        os.unlink(temp)


def _dump(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def prepare_data(root, selection_path=None, source_root=None):
    """Verify every needed byte first, then import data and write the exact subset."""
    plan = _Plan(root, selection_path, source_root)
    report = plan.build()
    if report["status"] != "ready":
        return report
    tasks_ref = OUTPUT_REF + "/tasks.ar.json"
    manifest = deepcopy(_load(plan.root, PACK_MANIFEST_REF))
    manifest.update(pack_id=PILOT_PACK_ID, tasks_ref=tasks_ref)
    receipt = {"schema_version": "sarj-pilot-data-receipt-v1",
               "selection_id": plan.selection.get("selection_id"),
               "selection_sha256": digest(plan.selection_path.read_bytes()),
               "source_task_array": ARRAY_REF, "source_task_array_sha256": plan.array_hash,
               "selected_task_sha256": {t["task_id"]: object_digest(t) for t in plan.selected},
               "files": {ref: item["sha256"] for ref, item in sorted(plan.assets.items())},
               "notice": "Exact selected source task objects; no task facts or review status changed."}
    outputs = {tasks_ref: _dump(plan.selected), PILOT_MANIFEST_REF: _dump(manifest),
               OUTPUT_REF + "/receipt.json": _dump(receipt)}
    # Detect all destination conflicts before publishing any data.
    for ref, data in outputs.items():
        target = _path(plan.root, ref)
        if target.exists() and target.read_bytes() != data:
            raise DataPreparationError(f"Refusing to overwrite a different prepared subset: {ref}")
    for ref, item in plan.assets.items():
        if item["import"]:
            _write_new(plan.root, ref, item["data"])
    for ref, data in outputs.items():
        _write_new(plan.root, ref, data)
    return {**report, "prepared": True, "receipt": OUTPUT_REF + "/receipt.json"}


def export_data(root, destination, selection_path=None, source_root=None):
    """Write a data-only cache directory with original repository-relative paths.

    Keep the full frozen task array to verify its published digest. External
    state and observation files are limited to the selected cases. No scripts,
    credentials, run transcripts, or unselected clinical fixtures are copied.
    """
    plan = _Plan(root, selection_path, source_root)
    report = plan.build()
    if report["status"] != "ready":
        return report
    destination = Path(destination).resolve()
    if destination.exists() and not destination.is_dir():
        raise DataPreparationError("Cache export destination must be a directory")
    outputs = {ref: item["data"] for ref, item in plan.assets.items()}
    outputs["pilot-data-export.json"] = _dump({
        "schema_version": "sarj-pilot-data-export-v1",
        "selection_id": plan.selection.get("selection_id"),
        "source_task_array_sha256": plan.array_hash,
        "selected_task_ids": [t["task_id"] for t in plan.selected],
        "files": {ref: item["sha256"] for ref, item in sorted(plan.assets.items())},
        "notice": "The source task array is complete for hash verification; external clinical caches cover selected cases only.",
    })
    for ref, data in outputs.items():
        target = _path(destination, ref)
        if target.exists() and target.read_bytes() != data:
            raise DataPreparationError(f"Refusing to overwrite different exported data: {ref}")
    for ref, data in outputs.items():
        _write_new(destination, ref, data)
    return {**report, "exported": True, "export_root": str(destination),
            "export_file_count": len(outputs)}
