"""Conversational transport around native tools and event/state transitions."""
from copy import deepcopy
from datetime import datetime, timezone
import time
import uuid

from integrations.team_engine.bridge import public_projection
from runtime.conversational_user import ConversationalUser, VERSION as USER_VERSION
from runtime.runner import _json_bytes
from .conversational_scenarios import build_scenario


class NativeConversationalSession:
    backend_id = "sarj-native-conversational-v1"

    def __init__(self, pack, task):
        if task not in pack.tasks():
            raise ValueError("Native task must match its pinned definition")
        self.pack, self.task = pack, deepcopy(task)
        self.settings = pack.simulator_settings()
        self.actions, self.seen, self.native_to_caller = [], set(), {}
        self.started, self.simulator_seconds, self.error = time.monotonic(), 0.0, None
        self.user = None
        self.worker = pack.worker(conversational=True)
        try:
            self.status = self.worker.request(op="start", task_id=task["task_id"])
        except Exception:
            self.worker.close()
            raise

    def advance(self):
        if self.status["termination"] is None and time.monotonic() - self.started - self.simulator_seconds >= self.task["protocol"]["limits"]["max_wall_seconds"]:
            self.stop("budget_exhausted", "Original task wall-time budget exhausted", origin="budget")
        return self.status["termination"] is None

    def public_view(self):
        return public_projection(self.status["public_view"], self.native_to_caller)

    def stop(self, termination, reason=None, *, origin):
        self.error = reason
        self.worker.request(op="terminate", termination=termination, reason=reason or origin)
        self.status["termination"] = termination

    def step(self, action):
        if self.status["termination"] is not None:
            raise ValueError("Cannot step a terminated trial")
        try:
            _json_bytes(action)
            self.actions.append(deepcopy(action))
            if not isinstance(action, dict) or action.get("type") not in self.task["protocol"]["allowed_actions"]:
                raise ValueError("Unsupported native action")
            kind = action["type"]
            if kind == "tool_call":
                if (set(action) != {"type", "name", "arguments", "call_id"}
                        or not isinstance(action["call_id"], str) or not action["call_id"]
                        or action["call_id"] in self.seen):
                    raise ValueError("Invalid tool call ID")
                self.seen.add(action["call_id"])
                native = {k: v for k, v in action.items() if k != "call_id"}
            elif kind == "ask_user":
                if set(action) - {"type", "question", "proposal"} or action.get("proposal") not in (None, {}):
                    raise ValueError("Native consent uses the actual question")
                text = action.get("question")
                if not isinstance(text, str) or not text.strip() or len(text) > self.task["protocol"]["limits"].get("max_message_characters", 2000):
                    raise ValueError("Invalid question")
                native = {k: v for k, v in action.items() if k != "proposal"}
            elif kind in {"final", "assistant_message"}:
                if set(action) != {"type", "content"} or not isinstance(action["content"], str):
                    raise ValueError("Communication actions must contain text")
                native = action
            else:
                raise ValueError("Unsupported action")
        except (ValueError, TypeError):
            self.stop("agent_error", "Malformed native action", origin="action_protocol")
            return
        if not self.advance():
            return
        response, elapsed = None, 0.0
        if kind == "ask_user":
            counts = self.worker.request(op="counts")
            limits = self.task["protocol"]["limits"]
            if counts["user_turns"] >= limits["max_user_turns"] or counts["agent_steps"] >= limits["max_agent_steps"]:
                self.stop("budget_exhausted", "Original interaction budget exhausted", origin="budget")
                return
            if self.user is None:
                self.user = ConversationalUser(build_scenario(self.task),
                    self.pack.make_conversational_transport(self.settings),
                    request_timeout=self.settings["request_timeout"], max_attempts=self.settings["max_attempts"])
            start = time.monotonic()
            try:
                response = self.user.respond(native["question"], self.public_view()["conversation"])
            finally:
                elapsed = time.monotonic() - start
                self.simulator_seconds += elapsed
        self.status = self.worker.request(op="step", action=native, user_response=response, simulator_seconds=elapsed)
        if kind == "tool_call":
            calls = [m["tool_call"] for m in self.status["public_view"]["messages"] if isinstance(m.get("tool_call"), dict)]
            if calls:
                self.native_to_caller[calls[-1]["call_id"]] = action["call_id"]

    def record(self):
        native = self.worker.request(op="record")
        wall = time.monotonic() - self.started
        simulator = {"mode": "conversational", "implementation": USER_VERSION, "inference_calls": [],
                     **(self.user.metadata() if self.user else {}), "wall_seconds": self.simulator_seconds,
                     "permission_control": "Actual user text only; fixed-response receipts are not minted. Meaning/scope require semantic review."}
        return {"run_id": str(uuid.uuid4()), "task_id": self.task["task_id"],
                "schema_version": self.task["schema_version"], "runtime_version": self.backend_id,
                "created_at": datetime.now(timezone.utc).isoformat(), "termination": native["termination"],
                "error": self.error, "initial_state": native["initial_state"], "final_state": native["final_state"],
                "final_response": native["final_answer"], "trace": [], "team_record": native,
                "bridge_actions": deepcopy(self.actions), "tool_call_id_map": deepcopy(self.native_to_caller),
                "task_success": None, "user_simulator": simulator,
                "metrics": {**native["metrics"], "agent_calls": 0, "wall_seconds": wall,
                    "budget_wall_seconds": max(0, wall - self.simulator_seconds), "simulator_wall_seconds": self.simulator_seconds,
                    "budget_clock_policy": "sarj-agent-wall-excluding-conversational-user-v1",
                    "measurement_coverage": {"agent_calls": 0, "usage_reported_agent_calls": 0, "cost_reported_agent_calls": 0}},
                "notice": "Unchanged native tools/events and actual user text are retained in team_record; no canned consent receipt was generated."}

    def close(self):
        self.worker.close()
        if self.user:
            self.user.close()
