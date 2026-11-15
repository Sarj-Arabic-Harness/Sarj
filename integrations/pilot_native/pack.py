"""Reuse TeamSession and the original worker without Git-object dependencies."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import tempfile

from runtime.adapters import CommandAgent
from integrations.team_engine.bridge import TeamPack, Worker as TeamWorker
from integrations.team_engine.simulator_overlay import metadata as overlay_metadata

MANIFEST_REF = "integrations/pilot_native/source_manifest.json"


def verified_source(root):
    root = Path(root).resolve(strict=True)
    manifest = json.loads((root / MANIFEST_REF).read_text())
    if manifest.get("schema_version") != "sarj-pilot-native-source-v1" or len(set(manifest["task_ids"])) != 10:
        raise ValueError("Invalid original-ten source manifest")
    source = (root / manifest["source_prefix"]).resolve(strict=True)
    if not source.is_relative_to(root):
        raise ValueError("Native source must be inside the repository")
    for name, expected in manifest["files"].items():
        path = (source / name).resolve(strict=True)
        if (Path(name).is_absolute() or not path.is_relative_to(source) or not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest() != expected):
            raise ValueError("Original-ten source changed: " + name)
    return source, manifest


class PortableWorker(TeamWorker):
    def __init__(self, root, *, request_timeout=30, source_ref=None):
        self.request_timeout = request_timeout
        source, _ = verified_source(root)
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-pilot-native-")
        artifacts = Path(self.temp.name) / "artifacts"
        artifacts.mkdir()
        worker = Path(__file__).parents[1] / "team_engine/worker.py"
        self.agent = CommandAgent([sys.executable, "-u", str(worker), "--root", str(source),
            "--artifact-root", str(artifacts)], cwd=source,
            stderr_path=Path(self.temp.name) / "stderr.log", request_timeout=request_timeout)


class PortableNativePack(TeamPack):
    native_ref = "d8997cd90bca1c77a3d2b01bac2761931adaac70"
    expected_task_count = 10

    def execution_key(self, task):
        # This is the same latest source population exposed by team-current,
        # with portable loading only. Do not count aliases as separate tasks.
        return "team-current", task["task_id"]

    def worker(self, **options):
        return PortableWorker(self.root, **options)

    def tasks(self):
        if not self._tasks:
            self.source, self.source_manifest = verified_source(self.root)
            with self.worker() as worker:
                self._tasks = [task for task in worker.request(op="catalog")
                               if task["task_id"] in self.source_manifest["task_ids"]]
            if {t["task_id"] for t in self._tasks} != set(self.source_manifest["task_ids"]):
                raise ValueError("Original-ten native catalog differs from manifest")
            for task in self._tasks:
                for key in ("db_ref", "tools_ref", "policy_ref"):
                    task["environment"][key] = self.source_manifest["source_prefix"] + "/" + task["environment"][key]
        return deepcopy(self._tasks)

    def validate_agent(self, spec):
        if spec.get("type") == "inspect" and self.simulator_settings()["mode"] != "hybrid":
            raise ValueError("Evaluated agents require the native hybrid interpreter; scripted mode is for engineering controls")

    def validate(self):
        verified_source(self.root)
        return super().validate()

    def provenance(self):
        self.tasks()
        source, manifest = verified_source(self.root)
        files = {manifest["source_prefix"] + "/" + name: value for name, value in manifest["files"].items()}
        paths = [Path(__file__), Path(__file__).with_name("__init__.py"), self.root / MANIFEST_REF,
                 Path(__file__).parents[1] / "team_engine/bridge.py", Path(__file__).parents[1] / "team_engine/worker.py"]
        files.update({p.relative_to(self.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        return {"pack_id": self.id, "source_commit": self.native_ref, "files": files,
                "manifest": deepcopy(self.manifest), "engine": "original isolated team engine from committed source",
                "user_simulator": self.simulator_settings(),
                "local_simulator_overlay": overlay_metadata() if self.simulator_settings()["mode"] == "hybrid" else None}


def register(registry, root):
    registry.register(PortableNativePack(Path(root).resolve(), {"schema_version": "sarj-pack-v1",
        "pack_id": "sarj-pilot-native-ar", "pack_version": "original10-portable-v1",
        "status": "development_benchmark", "human_validation": "source_reviewed_runtime_review_pending",
        "required_capabilities": ["text", "json_actions", "sequential"]}, manifest_ref=MANIFEST_REF))
