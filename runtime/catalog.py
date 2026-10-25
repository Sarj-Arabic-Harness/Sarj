"""Trusted repository task registry; records cannot select executable modules."""
import json
from pathlib import Path

from .types import ConstructionError

ROOT = Path(__file__).resolve().parents[1]
LEGACY_IDS = {"ISL-GI-001-ar", "COM-TA-001-ar"}


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def list_profiles(root=ROOT):
    root = Path(root).resolve()
    profiles = []
    for domain in ("islamic", "commercial", "government"):
        base = root / "domains" / domain
        for task in _read(base / "tasks.json"):
            if task["task_id"] in LEGACY_IDS:
                profiles.append(dict(task=task, domain=domain, package=None,
                                     tool_module=f"domains.{domain}.tools", check_module=None))
        manifest = base / "scenarios" / "manifest.json"
        if not manifest.is_file():
            continue
        data = _read(manifest)
        for entry in data.get("packages", data.get("tasks", [])):
            relative = Path(entry["path"])
            package = (root / relative).resolve()
            expected_parent = (base / "scenarios").resolve()
            if (relative.is_absolute() or package.parent != expected_parent
                    or not package.is_relative_to(root)
                    or not all(part.isidentifier() for part in relative.parts)):
                raise ConstructionError("Invalid scenario package path")
            task = _read(package / "task.json")
            if task.get("task_id") != entry["task_id"] or task.get("domain") != domain:
                raise ConstructionError("Manifest and task identity disagree")
            module = ".".join(relative.parts)
            profiles.append(dict(task=task, domain=domain, package=relative.as_posix(),
                                 tool_module=module + ".tools", check_module=module + ".checks"))
    ids = [p["task"]["task_id"] for p in profiles]
    if len(ids) != len(set(ids)):
        raise ConstructionError("Duplicate registered task ID")
    return profiles


def get_profile(task_id, root=ROOT):
    found = [p for p in list_profiles(root) if p["task"]["task_id"] == task_id]
    if len(found) != 1:
        raise ConstructionError("Task ID must select one registered scenario")
    return found[0]
