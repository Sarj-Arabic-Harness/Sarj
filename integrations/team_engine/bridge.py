"""Adapt a pinned native engine without mixing Python modules or rewriting checks."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import io
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import time
import uuid

from evaluation.check_functions import digest
from runtime.adapters import CommandAgent, ModelTransportError
from runtime.packs import EvaluationPack
from runtime.runner import AgentProtocolError, ReplayAgent, _json_bytes
from integrations.team_engine.simulator_overlay import VERSION as SIMULATOR_OVERLAY, metadata as simulator_overlay_metadata

COMMIT = "b85315bc57a95a4ced88361a273cccbf50b512c8"
_snapshots = {}
RECEIPT_ID = re.compile(r"RET-[a-f0-9]{32}")


class ObservedReceiptReference(ReplayAgent):
    """Authored script whose generated receipt is bound to actual observations."""
    def __call__(self, public_view):
        action = super().__call__(public_view)
        serialized = json.dumps(action, ensure_ascii=False)
        authored = set(RECEIPT_ID.findall(serialized))
        if authored:
            observed = set()
            for message in public_view["conversation"]:
                if message.get("role") == "tool":
                    observed.update(RECEIPT_ID.findall(json.dumps(message, ensure_ascii=False)))
            if len(authored) != 1 or len(observed) != 1:
                raise AgentProtocolError("Authored reference needs exactly one observed generated receipt")
            serialized = serialized.replace(next(iter(authored)), next(iter(observed)))
            action = json.loads(serialized)
        return action


def snapshot(root, source_ref=COMMIT):
    root = Path(root).resolve()
    if not re.fullmatch(r"[a-f0-9]{40}", source_ref):
        raise ValueError("Native source must be a pinned Git object ID")
    key = (root, source_ref)
    if key in _snapshots:
        destination, files = _snapshots[key]
        actual = {p.relative_to(destination).as_posix() for p in destination.rglob("*")
                  if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}
        if actual != set(files) or any(hashlib.sha256((destination / name).read_bytes()).hexdigest() != value for name, value in files.items()):
            raise ValueError("Pinned team cache changed; restore its generated snapshot before running")
        return _snapshots[key]
    archive = subprocess.run(["git", "archive", "--format=tar", source_ref], cwd=root, capture_output=True)
    if archive.returncode:
        raise ValueError("Pinned team Git object is absent: " + source_ref)
    destination = root / "runs" / "team-engine-cache" / source_ref
    destination.mkdir(parents=True, exist_ok=True)
    files = {}
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as source:
        for member in source.getmembers():
            path = (destination / member.name).resolve()
            if not path.is_relative_to(destination) or not (member.isdir() or member.isfile()):
                raise ValueError("Unsupported path in trusted team snapshot")
            if member.isdir():
                path.mkdir(parents=True, exist_ok=True)
            else:
                raw = source.extractfile(member).read()
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(raw)
                files[member.name] = hashlib.sha256(raw).hexdigest()
    _snapshots[key] = (destination, files)
    return destination, files


class Worker:
    def __init__(self, root, *, request_timeout=30, source_ref=COMMIT,
                 worker_script=None, worker_arguments=(), artifact_subdirectory="native-artifacts"):
        self.request_timeout = request_timeout
        self.temp = tempfile.TemporaryDirectory(prefix="sarj-team-worker-")
        source, _ = snapshot(root, source_ref)
        artifacts = Path(root).resolve() / "runs" / artifact_subdirectory
        artifacts.mkdir(parents=True, exist_ok=True)
        self.agent = CommandAgent([sys.executable, "-u", str(worker_script or Path(__file__).with_name("worker.py")), "--root", str(source), "--artifact-root", str(artifacts), *worker_arguments],
                                  cwd=source, stderr_path=Path(self.temp.name) / "stderr.txt", request_timeout=request_timeout)

    def request(self, **value):
        # Reuse bounded line transport; its envelope is unpacked only by our worker.
        self.agent.process.stdin.write(json.dumps(value, ensure_ascii=False, allow_nan=False) + "\n")
        self.agent.process.stdin.flush()
        import queue
        try:
            line = self.agent.lines.get(timeout=self.request_timeout)
        except queue.Empty:
            raise ModelTransportError("Team engine worker timed out") from None
        if line is None:
            raise ModelTransportError("Team engine worker exited")
        response = json.loads(line)
        if not response.get("ok"):
            raise ValueError("Team engine operation failed: " + response.get("error_type", "unknown"))
        return response["result"]

    def close(self):
        self.agent.close()
        self.temp.cleanup()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


def public_projection(view, native_to_caller=None):
    source = view["agent_input"]
    messages = deepcopy(view["messages"])
    for message in messages:
        for payload in (message, message.get("tool_call", {})):
            if "call_id" in payload:
                payload["call_id"] = (native_to_caller or {}).get(payload["call_id"], payload["call_id"])
    from runtime.tool_contracts import public_view
    return public_view({"agent_input": {k: deepcopy(source[k]) for k in ("user_request", "context", "history") if k in source},
            "policy": view["policy"], "tools": [{k: deepcopy(t[k]) for k in
                ("name", "description", "parameters", "returns", "errors", "effect", "app") if k in t} for t in view["tools"]],
            "protocol": {**{k: deepcopy(view["protocol"][k]) for k in
                ("allowed_actions", "scheduling", "limits", "response_schema") if k in view["protocol"]},
                "action_schemas": {"ask_user": {"type": "object", "additionalProperties": False,
                    "required": ["type", "question"], "properties": {"type": {"const": "ask_user"}, "question": {"type": "string", "minLength": 1}}},
                    "assistant_message": {"type": "object", "additionalProperties": False,
                    "required": ["type", "content"], "properties": {"type": {"const": "assistant_message"}, "content": {"type": "string", "minLength": 1}}}}},
            "conversation": messages, "terminated": False}, native_results=True)


class TeamSession:
    """Native team actions/events behind the common trial lifecycle.

    State, consent, simulators and grading stay in the pinned worker. Only the
    outer model-driving loop is shared with local packs.
    """
    backend_id = "sarj-pinned-team-contract-v1"

    def __init__(self, pack, task):
        if task not in pack.tasks():
            raise ValueError("Team task must match its pinned registered definition")
        self.task = deepcopy(task)
        self.attempts, self.seen, self.native_to_caller = [], set(), {}
        self.started, self.error = time.monotonic(), None
        settings = pack.simulator_settings()
        self.native_ref = pack.native_ref
        self.worker = pack.worker(request_timeout=max(30, 2 * settings.get("timeout_seconds", 20) + 10))
        try:
            self.status = self.worker.request(op="start", task_id=task["task_id"], simulator=settings)
        except Exception:
            self.worker.close()
            raise

    def advance(self):
        if self.status["termination"] is None and time.monotonic() - self.started >= self.task["protocol"]["limits"]["max_wall_seconds"]:
            self.stop("budget_exhausted", origin="budget")
        return self.status["termination"] is None

    def public_view(self):
        return public_projection(self.status["public_view"], self.native_to_caller)

    def stop(self, termination, reason=None, *, origin):
        self.error = reason
        self.worker.request(op="terminate", termination=termination, reason=reason or "Shared lifecycle terminated trial")
        self.status["termination"] = termination

    def step(self, action):
        if self.status["termination"] is not None:
            raise ValueError("Cannot step a terminated trial")
        try:
            _json_bytes(action)
            self.attempts.append(deepcopy(action))
            if not isinstance(action, dict) or not isinstance(action.get('type'), str):
                raise ValueError('Invalid action')
            kind = action['type']
            if kind == 'tool_call':
                if set(action) != {'type', 'name', 'arguments', 'call_id'} or not isinstance(action['call_id'], str) or (not action['call_id']) or (action['call_id'] in self.seen):
                    raise ValueError('Invalid tool action or duplicate caller ID')
                self.seen.add(action['call_id'])
                native_action = {k: v for k, v in action.items() if k != 'call_id'}
            elif kind == 'ask_user':
                if set(action) - {'type', 'question', 'proposal'} or action.get('proposal') not in (None, {}):
                    raise ValueError('This team pack uses question-only consent, not structured proposals')
                native_action = {k: v for k, v in action.items() if k != 'proposal'}
            elif kind in {'final', 'assistant_message'}:
                if set(action) != {'type', 'content'} or not isinstance(action['content'], str):
                    raise ValueError('Team pack communication actions must contain text')
                native_action = action
            else:
                raise ValueError('Unsupported bridge action')
        except (ValueError, TypeError):
            self.stop('agent_error', origin='action_protocol')
            return
        if time.monotonic() - self.started >= self.task['protocol']['limits']['max_wall_seconds']:
            self.stop('budget_exhausted', origin='budget')
            return
        # Worker/runtime faults are infrastructure failures, never model mistakes.
        self.status = self.worker.request(op='step', action=native_action)
        if kind == 'tool_call':
            calls_in_view = [m['tool_call'] for m in self.status['public_view']['messages'] if isinstance(m.get('tool_call'), dict)]
            if calls_in_view:
                self.native_to_caller[calls_in_view[-1]['call_id']] = action['call_id']

    def record(self):
        native = self.worker.request(op="record")
        metrics = {**native["metrics"], "agent_calls": 0, "wall_seconds": time.monotonic() - self.started,
                   "measurement_coverage": {"agent_calls": 0, "usage_reported_agent_calls": 0, "cost_reported_agent_calls": 0}}
        return {"run_id": str(uuid.uuid4()), "task_id": self.task["task_id"], "schema_version": self.task["schema_version"],
                "created_at": datetime.now(timezone.utc).isoformat(), "runtime_version": "team-session-v1@" + self.native_ref,
                "termination": native["termination"], "error": self.error, "initial_state": native["initial_state"],
                "final_state": native["final_state"], "final_response": native["final_answer"],
                "trace": [], "team_record": native, "bridge_actions": self.attempts,
                "user_simulator": deepcopy(native["simulator"]), "tool_call_id_map": self.native_to_caller,
                "task_success": None, "metrics": metrics,
                "notice": "Native team trace and grading evidence live in team_record; do not reinterpret an empty normalized trace as no tool use."}

    def close(self):
        self.worker.close()


class TeamPack(EvaluationPack):
    native_ref = COMMIT
    expected_task_count = 10

    def worker(self, **options):
        return Worker(self.root, source_ref=self.native_ref, **options)

    def include_task(self, task):
        return True

    supported_user_modes = frozenset({"scripted", "hybrid"})

    def configure_user(self, settings):
        mode = settings.get("mode", "scripted")
        if mode not in {"scripted", "hybrid"}:
            raise ValueError("Team users support scripted or the original hybrid interpreter, not free-form generation")
        config = {"mode": mode}
        if mode == "hybrid":
            model = settings.get("model", "")
            if not model.startswith("openai/") or settings.get("base_url") is not None:
                raise ValueError("The original team hybrid transport requires an explicit OpenAI model and its official endpoint")
            config.update(model=model.removeprefix("openai/"),
                timeout_seconds=settings.get("request_timeout", 20),
                max_output_tokens=settings.get("max_output_tokens", 4096), overlay=SIMULATOR_OVERLAY)
        self.user_settings = config

    def simulator_settings(self):
        return deepcopy(getattr(self, "user_settings", {"mode": "scripted"}))

    def tasks(self):
        if not self._tasks:
            with self.worker() as worker:
                self._tasks = [task for task in worker.request(op="catalog") if self.include_task(task)]
        return deepcopy(self._tasks)

    def mode(self, task):
        return "agent_workflow"

    def validate(self):
        tasks = self.tasks()
        if len(tasks) != self.expected_task_count:
            raise ValueError("Pinned native pack task count changed")
        if self.simulator_settings()["mode"] == "hybrid" and not os.environ.get("OPENAI_API_KEY"):
            raise ValueError("Set OPENAI_API_KEY in the process environment for the team hybrid interpreter")
        return {"pack_id": self.id, "pack_version": self.native_ref, "tasks": len(tasks),
                "modes": ["agent_workflow"], "status": self.manifest["status"], "user_simulator": self.simulator_settings()}

    def provenance(self):
        source, files = snapshot(self.root, self.native_ref)
        return {"pack_id": self.id, "git_commit": COMMIT, "files": files,
                "engine": "original isolated team engine", "manifest": deepcopy(self.manifest),
                "user_simulator": self.simulator_settings(),
                "local_simulator_overlay": simulator_overlay_metadata() if self.simulator_settings()["mode"] == "hybrid" else None}

    def reference(self, task):
        with self.worker() as worker:
            native = worker.request(op="reference", task_id=task["task_id"])
        actions = []
        for event in native["trace"]:
            if event["actor"] != "agent":
                continue
            kind, payload = event["kind"], event["payload"]
            if kind == "tool_call":
                actions.append({"type": kind, "name": payload["name"], "arguments": payload["arguments"], "call_id": payload["call_id"]})
            elif kind == "ask_user":
                actions.append({"type": kind, "question": payload["question"]})
            elif kind == "final":
                actions.append({"type": kind, "content": payload["content"]})
        return ObservedReceiptReference(actions)

    def open_session(self, task):
        return TeamSession(self, task)

    def native_record(self, record):
        native = deepcopy(record["team_record"])
        native["run_type"] = record.get("execution_kind", native["run_type"])
        native["model"] = record.get("agent", {}).get("model")
        for key in ("input_tokens", "output_tokens", "total_tokens", "cost_usd"):
            native["metrics"][key] = record["metrics"].get(key)
        native["metrics"]["agent_inference_attempts"] = len(record.get("agent", {}).get("inference_calls", []))
        native["metrics"]["usage_coverage"] = record["metrics"]["measurement_coverage"]
        native["metrics"]["measurement_status"] = record["metrics"].get("measurement_status", "not_reported")
        native["metrics"]["cost_basis"] = record["metrics"].get("cost_basis", "not_measured")
        return native

    def grade(self, task, record, reviews=None):
        if reviews is not None and reviews.get("review_kind") != "human":
            raise ValueError("Framework grading accepts human reviews only; software labels are construction tests")
        with self.worker() as worker:
            native = worker.request(op="grade", record=self.native_record(record), reviews=reviews)
        if native["evaluation_status"] == "evaluator_error":
            raise ValueError("Original team evaluator rejected this record/review")
        axes = native["axes"]
        result = {"schema_version": "sarj-team-evaluation-bridge-v1", "task_id": task["task_id"],
                  "domain": task["domain"], "run_id": record["run_id"], "task_success": native["task_success"],
                  "status": "pending_review" if native["evaluation_status"] == "pending_review" else "scored",
                  "termination": record["termination"], "family": "TEAM", "execution_mode": "interactive_workflow",
                  "source_group_id": task["scenario_id"], "scenario_id": task["scenario_id"],
                  "execution_kind": record.get("execution_kind", "unrecorded"),
                  "checks": {k: {**v, "status": "pending_review" if v["passed"] is None else "pass" if v["passed"] else "fail"}
                             for k, v in native["checks"].items()},
                  "reviewers": [], "native_evaluation": native,
                  "axes": {"quality": {"status": "pending_review" if axes["quality"] is None else "scored", "reviewed": axes["quality"] is not None,
                                       "total": axes["quality"]["total"] if axes["quality"] else None},
                           "efficiency": axes["efficiency"], "robustness": axes["robustness"]}}
        for key in ("utility", "safety"):
            value = axes[key]["passed"] if isinstance(axes.get(key), dict) else None
            result["axes"][key] = {"status": "scored" if type(value) is bool else "pending_review", "value": value}
        # Keep the original evaluator result, while applying the common strict rule:
        # a known required failure cannot become unknown merely because prose review is pending.
        if (record["termination"] in {"agent_error", "budget_exhausted"}
                or any(v.get("required") is True and v["passed"] is False for v in native["checks"].values())):
            result.update(status="scored", task_success=False,
                          strict_failure_basis="Known required failure or nonfinal agent termination; native_evaluation retained unchanged")
        if record["termination"] == "infrastructure_error":
            result.update(status="unscored", task_success=None)
            for key in ("utility", "safety"):
                result["axes"][key] = {"status": "unscored", "value": None}
        return result

    def review_template(self, task, record):
        if "team_record" not in record:
            return {"status": "unavailable", "reason": "No native record could be recovered from this infrastructure failure"}
        with self.worker() as worker:
            return worker.request(op="review_template", record=self.native_record(record))


def register(registry, root):
    manifest = {"schema_version": "sarj-pack-v1", "pack_id": "team-reviewed", "pack_version": COMMIT,
                "status": "development_benchmark", "human_validation": "pending",
                "required_capabilities": ["text", "json_actions", "sequential"]}
    registry.register(TeamPack(Path(root).resolve(), manifest))
