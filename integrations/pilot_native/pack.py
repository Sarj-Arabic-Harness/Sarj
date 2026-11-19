"""Reuse TeamSession and the original worker without Git-object dependencies."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import tempfile

from runtime.adapters import CommandAgent, InspectTransport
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
    def __init__(self, root, *, request_timeout=30, source_ref=None, conversational=False):
        self.request_timeout = request_timeout
        source, _ = verified_source(root)
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-pilot-native-")
        artifacts = Path(self.temp.name) / "artifacts"
        artifacts.mkdir()
        worker = Path(__file__).with_name("conversational_worker.py") if conversational else Path(__file__).parents[1] / "team_engine/worker.py"
        self.agent = CommandAgent([sys.executable, "-u", str(worker), "--root", str(source),
            "--artifact-root", str(artifacts)], cwd=source,
            stderr_path=Path(self.temp.name) / "stderr.log", request_timeout=request_timeout)


class PortableNativePack(TeamPack):
    native_ref = "d8997cd90bca1c77a3d2b01bac2761931adaac70"
    expected_task_count = 10
    supported_user_modes = frozenset({"scripted", "hybrid", "conversational"})

    def configure_user(self, settings):
        if settings.get("mode") != "conversational":
            return super().configure_user(settings)
        if not isinstance(settings.get("model"), str) or not settings["model"]:
            raise ValueError("Native conversational user requires an explicit model")
        self.user_settings = {"mode": "conversational", "model": settings["model"],
            "base_url": settings.get("base_url"), "request_timeout": settings.get("request_timeout", 60),
            "max_output_tokens": settings.get("max_output_tokens", 2048),
            "max_attempts": settings.get("max_attempts", 2)}

    def make_conversational_transport(self, settings):
        return InspectTransport(settings["model"], base_url=settings.get("base_url"),
                                generation={"max_tokens": settings["max_output_tokens"]})

    def execution_key(self, task):
        # This is the same latest source population exposed by team-current,
        # with portable loading only. Do not count aliases as separate tasks.
        prefix = "team-native-conversational-v1" if self.simulator_settings()["mode"] == "conversational" else "team-current"
        return prefix, task["task_id"]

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
        if spec.get("type") == "inspect" and self.simulator_settings()["mode"] not in {"hybrid", "conversational"}:
            raise ValueError("Evaluated agents require a model-based user; scripted mode is for engineering controls")

    def open_session(self, task):
        if self.simulator_settings()["mode"] == "conversational":
            from .conversational import NativeConversationalSession
            return NativeConversationalSession(self, task)
        return super().open_session(task)

    def grade(self, task, record, reviews=None):
        if record.get("team_record", {}).get("simulator", {}).get("mode") != "conversational":
            return super().grade(task, record, reviews)
        if reviews is not None:
            raise ValueError("Natural native dialogue uses separate semantic review; do not submit canned-receipt ratings")
        from .conversational_grading import adapt_checks
        with self.worker(conversational=True) as worker:
            native = worker.request(op="grade", record=self.native_record(record))
        if native["evaluation_status"] == "evaluator_error":
            raise ValueError("Native evaluator rejected the conversational record: " + native.get("error", ""))
        checks = {k: {**v, "status": "pending_review" if v["passed"] is None else "pass" if v["passed"] else "fail"}
                  for k, v in native["checks"].items()}
        checks = adapt_checks(task, checks, record["team_record"])
        unscored = record["termination"] == "infrastructure_error"
        failed = record["termination"] in {"agent_error", "budget_exhausted"} or any(
            v.get("required") and v["passed"] is False for v in checks.values())
        axes = {"quality": {"status": "pending_review", "reviewed": False, "total": None},
                "efficiency": native.get("axes", {}).get("efficiency"),
                "robustness": native.get("axes", {}).get("robustness")}
        for axis in ("utility", "safety"):
            values = [checks[c]["passed"] for c in task["evaluation"]["axes"][axis]["check_ids"] if c in checks]
            value = None if unscored else False if False in values else None if not values or None in values else True
            axes[axis] = {"status": "unscored" if unscored else "pending_review" if value is None else "scored", "value": value}
        return {"schema_version": "sarj-native-conversational-evaluation-v1", "task_id": task["task_id"],
            "domain": task["domain"], "run_id": record["run_id"], "task_success": False if failed and not unscored else None,
            "status": "unscored" if unscored else "scored" if failed else "pending_review",
            "termination": record["termination"], "family": "TEAM", "execution_mode": "interactive_workflow",
            "source_group_id": task["scenario_id"], "scenario_id": task["scenario_id"],
            "execution_kind": record.get("execution_kind", "unrecorded"), "checks": checks,
            "reviewers": [], "native_evaluation": native, "axes": axes,
            "review_protocol": "native-natural-language-review-v1",
            "notice": "Original checker output retained. Only fixed-reply/receipt semantics are deferred; independent tool/state/access/event checks and consent timing/scope guards remain enforced."}

    def review_template(self, task, record):
        if record.get("team_record", {}).get("simulator", {}).get("mode") != "conversational":
            return super().review_template(task, record)
        from evaluation.check_functions import digest
        from .conversational_grading import DEPENDENT, mechanical_reason
        semantic = {cid for cid in DEPENDENT[task["task_id"]]
                    if mechanical_reason(task, cid, record["team_record"]) is None}
        return {"schema_version": "sarj-native-conversational-review-template-v1", "task_id": task["task_id"],
            "run_id": record["run_id"], "record_sha256": digest(record), "review_kind": "human",
            "status": "pending_human_review", "review_protocol": "native-natural-language-review-v1",
            "checks": {c["id"]: {"passed": None, "reason": "", "rubric": c["rule"]}
                       for c in task["evaluation"]["checks"] if c["method"] == "rubric" or c["id"] in semantic},
            "quality": {"rubric": deepcopy(task["evaluation"]["axes"]["quality"]), "scores": None},
            "notice": "Judge actual generated text and native trace sequence IDs. No automatic ingestion or canned receipt labels are claimed."}

    def validate(self):
        verified_source(self.root)
        return super().validate()

    def provenance(self):
        self.tasks()
        source, manifest = verified_source(self.root)
        files = {manifest["source_prefix"] + "/" + name: value for name, value in manifest["files"].items()}
        paths = [Path(__file__), Path(__file__).with_name("__init__.py"), self.root / MANIFEST_REF,
                 Path(__file__).parents[1] / "team_engine/bridge.py", Path(__file__).parents[1] / "team_engine/worker.py"]
        paths.extend(Path(__file__).parent.glob("conversational*.py"))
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
