"""Trusted pack registration; task JSON never selects executable imports."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
import hashlib
import re
from pathlib import Path
from typing import ClassVar
from jsonschema import Draft202012Validator

from evaluation.check_functions import evaluate, review_template
from runtime.adapters import strict_json
from runtime.runner import _prepare, LocalTrial, ReplayAgent, TaskDefinitionError


ROOT = Path(__file__).resolve().parents[1]


def read_asset(root, reference):
    if not isinstance(reference, str) or Path(reference).is_absolute():
        raise ValueError("Pack assets require relative paths")
    root = Path(root).resolve()
    path = (root / reference).resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("Pack asset escapes its repository root")
    return path


@dataclass
class EvaluationPack:
    supported_user_modes: ClassVar[frozenset] = frozenset({"scripted"})
    root: Path
    manifest: dict
    bindings: dict | None = None
    checker: object | None = None
    manifest_ref: str | None = None
    _tasks: list = field(default_factory=list)

    @property
    def id(self):
        return self.manifest["pack_id"]

    def execution_key(self, task):
        """Canonical task-version identity; alias views override this explicitly."""
        return self.id, task["task_id"]

    def tasks(self):
        if not self._tasks:
            self._tasks = strict_json(read_asset(self.root, self.manifest["tasks_ref"]).read_text(encoding="utf-8"))
        if not isinstance(self._tasks, list) or not self._tasks:
            raise ValueError("A pack requires a nonempty task array")
        ids = [task.get("task_id") for task in self._tasks if isinstance(task, dict)]
        if (len(ids) != len(self._tasks) or any(not isinstance(x, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", x) for x in ids)
                or len(set(ids)) != len(ids)):
            raise ValueError("Pack task IDs must be unique nonempty strings")
        return deepcopy(self._tasks)

    def mode(self, task):
        family = task.get("pilot_family", task.get("domain_context", {}).get("pilot_family"))
        mode = self.manifest["family_modes"].get(family)
        if mode not in {"qa", "conversation", "agent_workflow"}:
            raise ValueError("Pack must declare each task family's evaluation mode")
        actions = task.get("protocol", {}).get("allowed_actions", [])
        if mode == "qa" and actions != ["final"]:
            raise ValueError("QA tasks must permit final only")
        if mode == "conversation" and ("ask_user" not in actions or "tool_call" in actions):
            raise ValueError("Conversation-only tasks require ask_user and no business tools")
        return mode

    def validate(self):
        schema = strict_json((ROOT / "packs/pack.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(self.manifest)
        if self.manifest.get("schema_version") != "sarj-pack-v1":
            raise ValueError("Unsupported pack manifest version")
        if not isinstance(self.manifest.get("pack_version"), str) or not self.manifest["pack_version"]:
            raise ValueError("A pack version is required")
        for task in self.tasks():
            self.mode(task)
            _prepare(task, self.root, bindings=self.bindings)
            if self.bindings and self.bindings.get("simulator_factory") and "ask_user" in task["protocol"]["allowed_actions"]:
                user = self.bindings["simulator_factory"](task, {})
                if hasattr(user, "close"):
                    user.close()
        return {"pack_id": self.id, "pack_version": self.manifest["pack_version"],
                "tasks": len(self.tasks()), "modes": sorted({self.mode(t) for t in self.tasks()}),
                "status": self.manifest["status"]}

    def open_session(self, task):
        """Trusted packs may supply a native session without another agent loop."""
        return LocalTrial(task, self.root, bindings=self.bindings)

    def run(self, task, agent):
        from runtime.lifecycle import run_session
        return run_session(self.open_session(task), agent)

    def grade(self, task, record, reviews=None):
        return evaluate(task, record, reviews, checker=self.checker)

    def review_template(self, task, record):
        return review_template(task, record)

    def reference(self, task):
        references = strict_json(read_asset(self.root, self.manifest["references_ref"]).read_text(encoding="utf-8"))
        if task["task_id"] not in references:
            raise ValueError("Pack does not supply this task's authored reference")
        return ReplayAgent(references[task["task_id"]])

    def provenance(self):
        files = {self.manifest["tasks_ref"], self.manifest["references_ref"]}
        if self.manifest_ref:
            files.add(self.manifest_ref)
        if self.manifest.get("sources_ref"):
            files.add(self.manifest["sources_ref"])
        for task in self.tasks():
            files.update(task["environment"][key] for key in ("policy_ref", "tools_ref", "db_ref"))
        return {"pack_id": self.id, "version": self.manifest["pack_version"],
                "manifest": deepcopy(self.manifest),
                "files": {name: hashlib.sha256(read_asset(self.root, name).read_bytes()).hexdigest() for name in sorted(files)}}


class PackRegistry:
    def __init__(self):
        self._packs = {}

    def register(self, pack):
        if not isinstance(pack, EvaluationPack) or not isinstance(pack.id, str) or not pack.id or pack.id in self._packs:
            raise ValueError("Expected a trusted pack with a unique ID")
        self._packs[pack.id] = pack

    def get(self, pack_id):
        try:
            return self._packs[pack_id]
        except KeyError:
            raise ValueError("Unknown registered evaluation pack: " + str(pack_id)) from None

    def packs(self):
        return list(self._packs.values())


def builtin_registry(root=ROOT, *, dialogue_user=None):
    from runtime.simulators import DialogueUser, dialogue_checks
    root = Path(root).resolve()
    registry = PackRegistry()
    for name in ("education", "healthcare", "dialogue_smoke"):
        reference = f"packs/{name}/manifest.json"
        manifest = strict_json(read_asset(root, reference).read_text(encoding="utf-8"))
        kwargs = {}
        if name == "dialogue_smoke":
            kwargs = {"bindings": {"domains": {"education"},
                      "simulator_factory": dialogue_user or (lambda task, state: DialogueUser(task))},
                      "checker": dialogue_checks}
        pack = EvaluationPack(root, manifest, manifest_ref=reference, **kwargs)
        if name == "dialogue_smoke":
            pack.supported_user_modes = frozenset({"scripted", "hybrid", "llm"})
        registry.register(pack)
    return registry
