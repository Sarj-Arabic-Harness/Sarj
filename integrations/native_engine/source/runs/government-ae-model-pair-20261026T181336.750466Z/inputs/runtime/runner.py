"""Load a registered task from the same checkout as its executable handlers."""
import importlib
import json
from pathlib import Path

from .environment import Trial
from .catalog import get_profile
from .types import ConstructionError

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_scripted_trial(task_id, **kwargs):
    """Explicit finite-phrase mode for offline software regression tests only."""
    return load_trial(task_id, simulator_mode="scripted", **kwargs)


def load_trial(task_id, *, root=ROOT, task_override=None, state_override=None, **kwargs):
    root = Path(root).resolve()
    if root != ROOT.resolve():
        raise ConstructionError("Run from the selected checkout; mixing data and handlers from different roots is unsupported")
    profile = get_profile(task_id, root)
    domain, original = profile["domain"], profile["task"]
    task = task_override if task_override is not None else original
    if task.get("domain") != domain or task.get("task_id") != task_id:
        raise ConstructionError("Task override cannot change identity/domain")
    paths = {}
    for key in ("policy_ref", "tools_ref", "db_ref"):
        ref = task["environment"][key]
        path = (root / ref).resolve()
        if Path(ref).is_absolute() or not path.is_relative_to(root) or not path.is_file():
            raise ConstructionError(f"Invalid resource reference: {key}")
        paths[key] = path
    state = state_override if state_override is not None else task["environment"].get("initial_state", read_json(paths["db_ref"]))
    return Trial(task, state, paths["policy_ref"].read_text(encoding="utf-8"),
                 read_json(paths["tools_ref"]), importlib.import_module(profile["tool_module"]).execute,
                 package_profile=profile["package"] is not None, **kwargs)
