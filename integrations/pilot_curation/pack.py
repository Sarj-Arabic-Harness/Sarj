"""Selected source curation packages behind the common portable lifecycle."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import queue
import sys
import tempfile
import time
import uuid

from runtime.adapters import CommandAgent, InspectTransport, ModelTransportError
from runtime.packs import EvaluationPack
from runtime.runner import ReplayAgent, _json_bytes
from integrations import conversational_review
from integrations.team_engine.bridge import public_projection
from .source import MANIFEST_REF, read, verified_source
from .interpreter import QuestionInterpreter
from .conversational_grading import adapt_checks, dependent_check_ids
from .discovery_repair import metadata as discovery_metadata


class Worker:
    def __init__(self, root, request_timeout=30):
        self.timeout = request_timeout
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-curation-worker-")
        self.agent = CommandAgent([sys.executable, "-u", str(Path(__file__).with_name("worker.py")),
            "--repository", str(root)], cwd=root,
            stderr_path=Path(self.temp.name) / "stderr.log", request_timeout=request_timeout)

    def request(self, **request):
        self.agent.process.stdin.write(json.dumps(request, ensure_ascii=False, allow_nan=False) + "\n")
        self.agent.process.stdin.flush()
        try:
            line = self.agent.lines.get(timeout=self.timeout)
        except queue.Empty:
            raise ModelTransportError("Curation worker timed out") from None
        if line is None:
            raise ModelTransportError("Curation worker exited")
        response = json.loads(line)
        if not response.get("ok"):
            raise ValueError("Curation worker " + response.get("error_type", "error") + ": " + response.get("detail", ""))
        return response["result"]

    def close(self):
        self.agent.close()
        self.temp.cleanup()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class CurationSession:
    backend_id = "sarj-pilot-curation-session-v1"

    def __init__(self, pack, task):
        if task not in pack.tasks():
            raise ValueError("Curation task must match the registered source projection")
        self.pack, self.task = pack, deepcopy(task)
        self.settings = pack.simulator_settings()
        self.interpreter = None
        self.conversational_user = None
        if self.settings["mode"] == "conversational":
            self.backend_id = "sarj-pilot-curation-conversational-v1"
        self.started, self.simulator_seconds = time.monotonic(), 0.0
        self.actions, self.error = [], None
        self.worker = Worker(pack.root)
        try:
            self.status = self.worker.request(op="start", task_id=task["task_id"], mode=self.settings["mode"])
        except Exception:
            self.worker.close()
            raise

    def advance(self):
        if self.status["termination"] is None and time.monotonic() - self.started - self.simulator_seconds >= self.task["protocol"]["limits"]["max_wall_seconds"]:
            self.stop("budget_exhausted", "Original task wall-time budget exhausted", origin="budget")
        return self.status["termination"] is None

    def public_view(self):
        return public_projection(self.status["public_view"])

    def stop(self, termination, reason=None, *, origin):
        self.error = reason
        self.worker.request(op="terminate", status=termination, reason=reason or origin)
        self.status["termination"] = {"status": termination, "reason": reason or origin}

    def step(self, action):
        try:
            _json_bytes(action)
            self.actions.append(deepcopy(action))
            if not isinstance(action, dict) or not isinstance(action.get("type"), str):
                raise ValueError("Invalid action")
            if action["type"] not in self.task["protocol"]["allowed_actions"]:
                raise ValueError("Action is not allowed by the source task")
            if action["type"] == "ask_user":
                # The shared structured adapter may encode its optional empty
                # proposal. Curation consent is exclusively question-based.
                if set(action) - {"type", "question", "proposal"} or action.get("proposal") not in (None, {}):
                    raise ValueError("Curation uses question-only consent")
                action = {k: v for k, v in action.items() if k != "proposal"}
                if not isinstance(action.get("question"), str) or not action["question"].strip():
                    raise ValueError("Question must be nonempty text")
                if len(action["question"]) > self.task["protocol"]["limits"].get("max_message_characters", 2000):
                    raise ValueError("Question exceeds the source communication limit")
        except (TypeError, ValueError):
            self.stop("agent_error", "Malformed curation action", origin="action_protocol")
            return
        if not self.advance():
            return
        interpretation, user_response, elapsed = None, None, 0.0
        if action["type"] == "ask_user" and self.settings["mode"] in {"hybrid", "conversational"}:
            counts = self.worker.request(op="record")["agent_metrics"]
            limits = self.task["protocol"]["limits"]
            if counts["user_turns"] >= limits["max_user_turns"] or counts["agent_steps"] >= limits["max_agent_steps"]:
                self.stop("budget_exhausted", "Original interaction budget exhausted", origin="budget")
                return
        if action["type"] == "ask_user" and self.settings["mode"] == "hybrid":
            if self.interpreter is None:
                entry = self.pack.entry(self.task)
                rules = read(self.pack.source / entry["package"] / "simulator_rules.json")
                transport = self.pack.make_interpreter_transport(self.settings)
                self.interpreter = QuestionInterpreter(rules, transport, timeout=self.settings["request_timeout"])
            begin = time.monotonic()
            try:
                interpretation = self.interpreter.interpret(action["question"], self.public_view())
            finally:
                elapsed = time.monotonic() - begin
                self.simulator_seconds += elapsed
        elif action["type"] == "ask_user" and self.settings["mode"] == "conversational":
            from integrations.full500_users import build_scenario
            stage = self.worker.request(op="user_stage")
            scenario = build_scenario(self.task, stage)
            if self.conversational_user is None:
                from runtime.conversational_user import ConversationalUser
                self.conversational_user = ConversationalUser(scenario,
                    self.pack.make_conversational_transport(self.settings),
                    request_timeout=self.settings["request_timeout"],
                    max_attempts=self.settings["max_attempts"])
            else:
                self.conversational_user.update_scenario(scenario)
            begin = time.monotonic()
            try:
                user_response = self.conversational_user.respond(action["question"], self.public_view()["conversation"])
            finally:
                elapsed = time.monotonic() - begin
                self.simulator_seconds += elapsed
        self.status = self.worker.request(op="step", action=action, interpretation=interpretation,
                                          user_response=user_response, simulator_seconds=elapsed)

    def record(self):
        native = self.worker.request(op="record")
        wall_seconds = time.monotonic() - self.started
        budget_metrics = {}
        simulator = {"mode": self.settings["mode"], "implementation": "curation-fixed-replies-v1",
            "interpreter_schema_version": "curation-question-v1",
            "simulator_validation": "draft_not_live_language_validated",
            "inference_calls": deepcopy(self.interpreter.calls) if self.interpreter else [],
            "wall_seconds": self.simulator_seconds}
        if self.settings["mode"] == "conversational":
            simulator = {"mode": "conversational", "implementation": "sarj-conversational-user-v1",
                "simulator_validation": "development_not_live_language_validated", "inference_calls": [],
                **(self.conversational_user.metadata() if self.conversational_user else {}),
                "permission_control": "Actual user text only; no fixed receipt is minted. Disclosure and consent are pending semantic review.",
                "wall_seconds": self.simulator_seconds}
            budget_metrics = {"budget_wall_seconds": max(0.0, wall_seconds - self.simulator_seconds),
                "simulator_wall_seconds": self.simulator_seconds,
                "budget_clock_policy": "sarj-agent-wall-excluding-conversational-user-v1"}
        return {"run_id": str(uuid.uuid4()), "task_id": self.task["task_id"],
                "schema_version": self.task["schema_version"], "runtime_version": self.backend_id,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "termination": native["termination"]["status"], "error": self.error,
                "initial_state": native["initial_state"], "final_state": native["final_state"],
                "final_response": native["final_answer"], "trace": [], "curation_record": native,
                "bridge_actions": deepcopy(self.actions), "task_success": None,
                "user_simulator": simulator,
                "metrics": {**native["agent_metrics"], "agent_calls": 0,
                    "wall_seconds": wall_seconds, **budget_metrics,
                    "measurement_status": "not_reported",
                    "measurement_coverage": {"agent_calls": 0, "usage_reported_agent_calls": 0,
                                               "cost_reported_agent_calls": 0}},
                "notice": "Original trace, event/consent evidence and grading inputs are in curation_record."}

    def close(self):
        self.worker.close()
        if self.interpreter:
            self.interpreter.close()
        if self.conversational_user:
            self.conversational_user.close()


class CurationPack(EvaluationPack):
    supported_user_modes = frozenset({"scripted", "hybrid", "conversational"})

    def execution_key(self, task):
        prefix = "curation-conversational-v1-" if self.simulator_settings()["mode"] == "conversational" else "curation-source-"
        overlay = discovery_metadata(task["task_id"])
        if overlay:
            prefix += overlay["version"] + "-"
        return prefix + self.entry(task)["task_sha256"], task["task_id"]

    def configure_user(self, settings):
        mode = settings.get("mode", "scripted")
        if mode not in self.supported_user_modes:
            raise ValueError("Unsupported curation user mode")
        self.user_settings = {"mode": mode}
        if mode in {"hybrid", "conversational"}:
            if not isinstance(settings.get("model"), str) or not settings["model"]:
                raise ValueError("Curation model-based user mode needs an explicit simulator model")
            self.user_settings.update(model=settings["model"], base_url=settings.get("base_url"),
                request_timeout=settings.get("request_timeout", 30),
                max_output_tokens=settings.get("max_output_tokens", 4096),
                max_attempts=settings.get("max_attempts", 2))

    def simulator_settings(self):
        return deepcopy(getattr(self, "user_settings", {"mode": "scripted"}))

    def validate_agent(self, spec):
        if spec.get("type") == "inspect" and self.simulator_settings()["mode"] not in {"hybrid", "conversational"}:
            raise ValueError("Evaluated models require a hybrid curation interpreter; exact authored questions are engineering controls only")

    def make_interpreter_transport(self, settings):
        return InspectTransport(settings["model"], base_url=settings.get("base_url"),
                                generation={"max_tokens": settings["max_output_tokens"]})

    def make_conversational_transport(self, settings):
        return InspectTransport(settings["model"], base_url=settings.get("base_url"),
                                generation={"max_tokens": settings["max_output_tokens"]})

    def tasks(self):
        if not self._tasks:
            self.source, self.source_manifest = verified_source(self.root)
            for entry in self.source_manifest["tasks"]:
                task = read(self.source / entry["package"] / "task.json")
                # Resource locations change; source task contents used by the
                # isolated environment and original evaluator never change.
                for key, name in (("db_ref", "db.json"), ("tools_ref", "tools.json"), ("policy_ref", "policy.md")):
                    task["environment"][key] = f"{self.source_manifest['source_prefix']}/{entry['package']}/{name}"
                self._tasks.append(task)
        return deepcopy(self._tasks)

    def entry(self, task):
        if not self._tasks:
            self.tasks()
        return next(e for e in self.source_manifest["tasks"] if e["task_id"] == task["task_id"])

    def mode(self, task):
        return "agent_workflow"

    def validate(self):
        self.tasks()
        verified_source(self.root)
        with Worker(self.root) as worker:
            for task in self.tasks():
                worker.request(op="start", task_id=task["task_id"], mode=self.simulator_settings()["mode"])
        return {"pack_id": self.id, "pack_version": self.manifest["pack_version"], "tasks": len(self._tasks),
                "modes": ["agent_workflow"], "status": self.manifest["status"],
                "user_simulator": self.simulator_settings()}

    def reference(self, task):
        entry = self.entry(task)
        source = read(self.source / entry["package"] / "reference.json")
        actions = []
        for i, step in enumerate(source["steps"]):
            if step["type"] == "expected_event":
                # Events are dispatched by the environment, never injected by
                # the reference agent or replayed as fake user messages.
                continue
            if step["type"] == "tool_call":
                actions.append({k: deepcopy(step[k]) for k in ("type", "name", "arguments")})
                actions[-1]["call_id"] = f"reference-{i + 1}"
            elif step["type"] == "ask_user":
                actions.append({"type": "ask_user", "question": step["question"]})
            else:
                actions.append({"type": step["type"], "content": step["content"]})
        return ReplayAgent(actions)

    def open_session(self, task):
        return CurationSession(self, task)

    def native_record(self, record):
        native = deepcopy(record["curation_record"])
        for key in ("input_tokens", "output_tokens", "total_tokens", "cost_usd"):
            native["agent_metrics"][key] = record["metrics"].get(key)
        return native

    def grade(self, task, record, reviews=None):
        if reviews is not None and record["curation_record"].get("simulator_mode") != "conversational":
            raise ValueError("This review format applies only to conversational curation")
        if record["task_id"] != task["task_id"] or record["curation_record"]["task"]["task_id"] != task["task_id"]:
            raise ValueError("Curation grading task/record identity mismatch")
        with Worker(self.root) as worker:
            native = worker.request(op="grade", record=self.native_record(record))
        unscored = native.get("status") == "unscored_error" or record["termination"] == "infrastructure_error"
        required = {c["id"]: c.get("required", True) for c in task["evaluation"]["checks"]}
        checks = {k: {**v, "required": required[k], "status": "pending_review" if v["passed"] is None else
                       "pass" if v["passed"] else "fail"} for k, v in native["checks"].items()}
        conversational = record["curation_record"].get("simulator_mode") == "conversational"
        if conversational:
            evidence = {**record["curation_record"], "out_of_scope_writes": native["out_of_scope_writes"]}
            checks = adapt_checks(task, checks, evidence)
        failed = record["termination"] in {"agent_error", "budget_exhausted"} or any(
            v["required"] and v["passed"] is False for v in checks.values())
        status = "unscored" if unscored else "scored" if failed else "pending_review"
        axes = native.get("axes", {})
        result = {"schema_version": "sarj-curation-conversational-evaluation-v1" if conversational else "sarj-curation-evaluation-v1", "task_id": task["task_id"],
            "domain": task["domain"], "run_id": record["run_id"], "task_success": False if failed and not unscored else None,
            "status": status, "termination": record["termination"], "family": "CURATION",
            "execution_mode": "agent_workflow", "execution_kind": record.get("execution_kind", "unrecorded"),
            "source_group_id": task["scenario_id"], "scenario_id": task["scenario_id"],
            "checks": checks, "native_evaluation": native, "reviewers": [],
            "axes": {"quality": {"status": "pending_review", "reviewed": False, "total": None},
                     "efficiency": axes.get("efficiency", {}),
                     "robustness": axes.get("robustness", {"status": "not_evaluated"})}}
        for key in ("utility", "safety"):
            value = axes.get(key)
            if conversational and not unscored:
                values = [checks[cid]["passed"] for cid in task["evaluation"]["axes"][key]["check_ids"]]
                value = False if False in values else None if None in values else True
            result["axes"][key] = {"status": "unscored" if unscored else "scored" if type(value) is bool else "pending_review",
                                   "value": None if unscored else value}
        if conversational:
            result["evaluation_protocol"] = {"version": "curation-natural-language-review-v1",
                "semantic_check_ids": sorted(cid for cid in dependent_check_ids(task)
                                             if checks.get(cid, {}).get("status") == "pending_review"),
                "receipt_dependent_check_ids": sorted(dependent_check_ids(task)),
                "notice": "Native evaluation is a legacy diagnostic; adapted checks and recomputed axes are authoritative. Natural-language disclosure/consent requires semantic review; no fixed receipt is fabricated."}
        if reviews is not None:
            if task != record.get("task_snapshot", task) or task not in self.tasks():
                raise ValueError("Review requires the registered task")
            with Worker(self.root) as worker:
                return conversational_review.apply_review(task, record, result, reviews, worker, record["curation_record"])
        return result

    def review_template(self, task, record):
        if record["termination"] == "infrastructure_error":
            return {"status": "unavailable", "reason": "Infrastructure trial is unscored"}
        if record["curation_record"].get("simulator_mode") == "conversational":
            return conversational_review.template(task, record, self.grade(task, record), "curation_record")
        return {"schema_version": "sarj-curation-review-template-v1", "task_id": task["task_id"],
            "run_id": record["run_id"], "status": "pending_human_review", "review_kind": "human",
            "notice": "Capture a separate review; automated ingestion is not implemented for this native source format.",
            "source_task_sha256": self.entry(task)["task_sha256"],
            "record_sha256": hashlib.sha256(json.dumps(record, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
            "checks": {c["id"]: {"passed": None, "reason": "", "rubric": c["rule"]}
                       for c in task["evaluation"]["checks"] if c["method"] == "rubric"},
            "quality": {"rubric": deepcopy(task["evaluation"]["axes"]["quality"]), "scores": None}}

    def provenance(self):
        self.tasks()
        files = {f"{self.source_manifest['source_prefix']}/{name}": value
                 for name, value in self.source_manifest["files"].items()}
        for path in Path(__file__).parent.iterdir():
            if path.suffix in {".py", ".json", ".md"}:
                files[path.relative_to(self.root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        return {"pack_id": self.id, "files": files, "manifest": deepcopy(self.manifest),
                "source_commit": self.source_manifest["upstream_commit"],
                "runtime_tool_overlays": {task["task_id"]: discovery_metadata(task["task_id"])
                    for task in self.tasks() if discovery_metadata(task["task_id"])},
                "user_simulator": self.simulator_settings(), "engine": "isolated original curation components"}


def register(registry, root):
    registry.register(CurationPack(Path(root).resolve(), {"schema_version": "sarj-pack-v1",
        "pack_id": "sarj-curation190-ar", "pack_version": "full190-curation-v1",
        "status": "development_benchmark", "human_validation": "source_content_reviewed_runtime_language_pending",
        "required_capabilities": ["text", "json_actions", "sequential"]}, manifest_ref=MANIFEST_REF))
