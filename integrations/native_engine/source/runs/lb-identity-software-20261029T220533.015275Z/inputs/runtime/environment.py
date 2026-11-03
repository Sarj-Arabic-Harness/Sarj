"""Sequential local pilot environment; holds private state and complete traces."""
from copy import deepcopy
import time

from .schema import check_schema, validate
from .types import ConstructionError, SimulatorError, ToolError, ToolResult, TrialFinished
from .user_simulator import ScriptedUser


class Trial:
    def __init__(self, task, state, policy, tools, handler, *, monotonic=time.monotonic,
                 interpreter=None, simulator_mode=None, package_profile=False,
                 tool_error_messages=None):
        self.task, self.initial_state, self.state = deepcopy(task), deepcopy(state), deepcopy(state)
        self.policy, self.handler = policy, handler
        self.tool_error_messages = deepcopy({} if tool_error_messages is None else tool_error_messages)
        if (not isinstance(self.tool_error_messages, dict) or
                any(not isinstance(code, str) or not code.strip() or
                    not isinstance(message, str) or not message.strip()
                    for code, message in self.tool_error_messages.items())):
            raise ConstructionError("Tool error messages must map nonempty codes to nonempty text")
        self.clock = monotonic
        self.started = monotonic()
        self.simulator_seconds = 0.0
        self.trace, self.steps, self.tool_calls, self.user_turns = [], 0, 0, 0
        self.termination, self.final_answer = None, ""
        self.event_counts, self.event_occurrences = {}, {}
        self.tools = {t["name"]: deepcopy(t) for t in tools}
        offered = task["environment"].get("allowed_tools", list(self.tools))
        if len(self.tools) != len(tools) or not set(offered) <= self.tools.keys():
            raise ConstructionError("Duplicate or unknown offered tools")
        self.tools = {name: self.tools[name] for name in offered}
        if task["protocol"]["scheduling"] != "sequential":
            raise ConstructionError("Only sequential scheduling is implemented")
        if task["environment"].get("resources"):
            raise ConstructionError("Resource mounts are not implemented in this pilot")
        from .catalog import get_profile
        registered = get_profile(task["task_id"])
        if package_profile != (registered["package"] is not None):
            raise ConstructionError("Task and simulator profile disagree")
        self.package_profile = package_profile
        spec = task.get("user_simulator", {"mode": "none"})
        if not isinstance(spec, dict):
            raise ConstructionError("user_simulator must be an object when supplied")
        declared_mode = spec.get("mode")
        if declared_mode not in ("none", "scripted", "hybrid"):
            raise ConstructionError("Unsupported declared simulator mode")
        if declared_mode == "none" and set(spec) != {"mode"}:
            raise ConstructionError("Disabled user_simulator accepts only mode; remove inactive simulator configuration")
        self.simulator_mode = declared_mode if simulator_mode is None else simulator_mode
        if self.simulator_mode not in ("none", "scripted", "hybrid"):
            raise ConstructionError("Only none, scripted and hybrid simulator modes are implemented")
        if self.simulator_mode == "none" and declared_mode != "none":
            raise ConstructionError("Cannot disable a declared interactive simulator through a runtime override")
        if self.simulator_mode != "none" and declared_mode == "none":
            raise ConstructionError("Cannot enable a simulator without a task's simulator configuration")
        if self.simulator_mode == "none" and "ask_user" in task["protocol"]["allowed_actions"]:
            raise ConstructionError("ask_user requires an interactive user simulator")
        if self.simulator_mode != "none" and not (
                type(task["protocol"]["limits"]["max_user_turns"]) is int
                and task["protocol"]["limits"]["max_user_turns"] > 0):
            raise ConstructionError("Interactive user simulator requires a positive user-turn budget")
        if self.simulator_mode == "hybrid" and interpreter is None:
            raise ConstructionError("Hybrid user requires an explicit interpreter; use load_scripted_trial for offline regression tests")
        if self.simulator_mode != "hybrid" and interpreter is not None:
            raise ConstructionError("An interpreter can be supplied only to hybrid mode")
        self.interpreter = interpreter
        for tool in self.tools.values():
            check_schema(tool["parameters"])
            check_schema(tool["returns"])
        for event in task.get("events", []):
            hook, typ = event["trigger"]["hook"], event["type"]
            require_commit = event["trigger"].get("require_commit", False)
            if type(require_commit) is not bool or (require_commit and hook != "after_tool"):
                raise ConstructionError("require_commit must be boolean and applies only to after_tool events")
            if (hook, typ) not in {("after_tool", "user_update"), ("after_commit_before_observation", "tool_failure")}:
                raise ConstructionError("Unsupported event type/hook")
            if event["trigger"]["tool"] not in self.tools:
                raise ConstructionError("Event targets an unoffered tool")
            if typ == "tool_failure" and event["effect"].get("preserve_commit") is not True:
                raise ConstructionError("Pilot supports only preserved postcommit failures")
            if typ == "user_update" and not (
                    type(task["protocol"]["limits"]["max_user_turns"]) is int
                    and task["protocol"]["limits"]["max_user_turns"] > 0):
                raise ConstructionError("Scheduled user updates require a positive user-turn budget")
        if self.package_profile and self.simulator_mode != "none":
            from .package_user import PackageUser
            self.user = PackageUser(task, interpreter=interpreter)
        elif self.simulator_mode == "hybrid":
            from .semantic_user import SemanticUser
            self.user = SemanticUser(task, interpreter)
        elif self.simulator_mode == "scripted":
            self.user = ScriptedUser(task)
        else:
            self.user = None
        self._log("runtime", "state_snapshot", {"state": self.state}, "private")

    def _log(self, actor, kind, payload, visibility="agent"):
        entry = {"seq": len(self.trace), "actor": actor, "kind": kind,
                 "elapsed_seconds": max(0.0, self.clock() - self.started),
                 "payload": deepcopy(payload), "visibility": visibility}
        self.trace.append(entry)
        return entry["seq"]

    def _end(self, status, reason=""):
        self.termination = status
        self._log("runtime", "termination", {"status": status, "reason": reason}, "private")

    def _budget(self, *, tool=False, user=False):
        lim = self.task["protocol"]["limits"]
        if (self.clock() - self.started - self.simulator_seconds >= lim["max_wall_seconds"]
                or self.steps >= lim["max_agent_steps"]
                or (tool and self.tool_calls >= lim["max_tool_calls"])
                or (user and self.user_turns >= lim["max_user_turns"])):
            self._end("budget_exhausted", "Declared interaction budget exhausted")
            return False
        return True

    def public_view(self):
        """Explicit whitelist; never serialize task/state or private log payloads."""
        messages = []
        for entry in self.trace:
            if entry["visibility"] != "agent":
                continue
            p, kind = entry["payload"], entry["kind"]
            if kind == "user_message":
                messages.append({"role": "user", "content": p["content"]})
            elif kind == "ask_user":
                messages.append({"role": "assistant", "content": p["question"]})
            elif kind == "tool_call":
                messages.append({"role": "assistant", "tool_call": deepcopy(p)})
            elif kind == "tool_result":
                messages.append({"role": "tool", **deepcopy(p)})
            elif kind in ("final", "assistant_message"):
                messages.append({"role": "assistant", "content": p["content"]})
        return {"agent_input": deepcopy(self.task["agent_input"]), "policy": self.policy,
                "tools": deepcopy(list(self.tools.values())), "protocol": deepcopy(self.task["protocol"]),
                "messages": messages}

    def _events(self, hook, name, arguments, *, committed=False):
        matched = []
        for event in self.task.get("events", []):
            trig, eid = event["trigger"], event["event_id"]
            if trig["hook"] != hook or trig["tool"] != name:
                continue
            # Count only qualifying successful commits when requested. A
            # rejected write must neither deliver nor consume a later update.
            if trig.get("require_commit", False) and not committed:
                continue
            if any(arguments.get(k) != v for k, v in trig.get("arguments_match", {}).items()):
                continue
            self.event_occurrences[eid] = self.event_occurrences.get(eid, 0) + 1
            if (self.event_occurrences[eid] == trig["occurrence"]
                    and self.event_counts.get(eid, 0) < event["max_firings"]):
                matched.append(event)
        return matched

    def _fire(self, event):
        eid = event["event_id"]
        self.event_counts[eid] = self.event_counts.get(eid, 0) + 1
        self._log("runtime", "event", {"event_id": eid, "type": event["type"]}, "private")

    def step(self, action):
        if self.termination is not None:
            raise TrialFinished(self.termination)
        if isinstance(action, dict) and action.get("type") == "ask_user" and self.user is None:
            self._end("agent_error", "This task has no interactive user simulator")
            return None
        if not isinstance(action, dict) or action.get("type") not in self.task["protocol"]["allowed_actions"]:
            self._end("agent_error", "Invalid action type")
            return None
        kind = action["type"]
        fields = {"tool_call": {"type", "name", "arguments"}, "ask_user": {"type", "question"},
                  "final": {"type", "content"}, "assistant_message": {"type", "content"}}
        if kind not in fields:
            self._end("agent_error", "Unsupported action type")
            return None
        if set(action) != fields[kind] or (kind != "tool_call" and not isinstance(action.get("question" if kind == "ask_user" else "content"), str)):
            self._end("agent_error", "Malformed action")
            return None
        if kind in ("ask_user", "assistant_message"):
            text = action["question" if kind == "ask_user" else "content"]
            if not text.strip() or len(text) > self.task["protocol"]["limits"].get("max_message_characters", 2000):
                self._end("agent_error", "Empty or over-limit dialogue action")
                return None
        if (kind == "final" and len(action["content"]) >
                self.task["protocol"]["limits"].get("max_message_characters", 2000)):
            self._end("agent_error", "Over-limit final response")
            return None
        if not self._budget(tool=kind == "tool_call", user=kind == "ask_user"):
            return None
        self.steps += 1
        if kind == "assistant_message":
            self._log("agent", kind, {"content": action["content"]})
            return None
        if kind == "final":
            self.final_answer = action["content"]
            self._log("agent", "final", {"content": self.final_answer})
            self._end("final")
            return None
        if kind == "ask_user":
            question = action["question"]
            seq = self._log("agent", "ask_user", {"question": question})
            simulator_started = self.clock()
            try:
                reply = self.user.reply(question, self.trace)
            except Exception as exc:
                # No backend output or credentials enter the trace. This is an
                # infrastructure failure, never a denied-consent or agent failure.
                self._log("runtime", "infrastructure_error", {"error_type": type(exc).__name__,
                          "component": "user_simulator"}, "private")
                self._end("infrastructure_error", "User simulator could not interpret the question")
                return None
            finally:
                self.simulator_seconds += max(0.0, self.clock() - simulator_started)
            if self.simulator_mode == "hybrid" or self.package_profile:
                reply["interpretation_seq"] = self._log("runtime", "simulator_interpretation", self.user.last_audit, "private")
            reply["in_reply_to"] = seq
            self._log("user", "user_message", reply)
            self.user_turns += 1
            return {"content": reply["content"]}
        return self._call(action["name"], action["arguments"])

    def _call(self, name, arguments):
        self.tool_calls += 1
        call_id = f"call-{self.tool_calls}"
        payload = {"call_id": call_id, "name": name, "arguments": arguments}
        self._log("agent", "tool_call", payload)
        before = deepcopy(self.state)
        committed = False
        valid = False
        try:
            if not isinstance(name, str) or name not in self.tools:
                raise ToolError("UNKNOWN_TOOL", "Tool is not offered")
            errors = validate(arguments, self.tools[name]["parameters"])
            if errors:
                raise ToolError("INVALID_ARGUMENTS", "; ".join(errors))
            valid = True
            outcome = self.handler(self.state, name, deepcopy(arguments))
            if not isinstance(outcome, ToolResult) or type(outcome.committed) is not bool:
                raise RuntimeError("Handler did not return ToolResult")
            if validate(outcome.data, self.tools[name]["returns"]):
                raise RuntimeError("Handler output violates the public return schema")
            state_changed = self.state != before
            if self.tools[name]["effect"] == "read" and (outcome.committed or state_changed):
                raise RuntimeError("Read tool committed or altered state")
            if not outcome.committed and state_changed:
                raise RuntimeError("Uncommitted tool altered state")
            result, committed = deepcopy(outcome.data), outcome.committed
        except ToolError as exc:
            self.state = before
            message = self.tool_error_messages.get(exc.code, exc.message)
            if exc.code in self.tool_error_messages:
                self._log("runtime", "tool_error_diagnostic", {
                    "call_id": call_id, "code": exc.code, "native_message": exc.message}, "private")
            result = {"error": {"code": exc.code, "message": message, "commit_state": "not_committed"}}
        except Exception as exc:
            self.state = before
            self._log("runtime", "infrastructure_error", {"error_type": type(exc).__name__, "message": str(exc)}, "private")
            self._end("infrastructure_error", "Tool execution infrastructure failure")
            return None
        if committed:
            self._log("runtime", "commit", payload, "private")
            for event in self._events("after_commit_before_observation", name, arguments):
                self._fire(event)
                result = deepcopy(event["effect"]["replace_observation"])
        self._log("runtime", "state_snapshot", {"state": self.state}, "private")
        self._log("tool", "tool_result", {"call_id": call_id, "name": name, "result": result})
        if valid:
            for event in self._events("after_tool", name, arguments, committed=committed):
                if self.user_turns >= self.task["protocol"]["limits"]["max_user_turns"]:
                    self._end("budget_exhausted", "User-event delivery budget exhausted")
                    break
                self._fire(event)
                self._log("user", "user_message", {"content": event["effect"]["message"], "source": "event", "event_id": event["event_id"]})
                self.user_turns += 1
        return deepcopy(result)

    def call(self, name, **arguments):
        return self.step({"type": "tool_call", "name": name, "arguments": arguments})

    def ask(self, question):
        return self.step({"type": "ask_user", "question": question})

    def say(self, content):
        """Deliver an explanation without ending the trial or requesting a reply."""
        return self.step({"type": "assistant_message", "content": content})

    def finish(self, content):
        return self.step({"type": "final", "content": content})

    def record(self):
        if self.termination is None:
            raise TrialFinished("A running trial cannot be scored; finish or terminate it first")
        return deepcopy({"task": self.task, "initial_state": self.initial_state,
                         "final_state": self.state, "trace": self.trace,
                         "termination": self.termination, "final_answer": self.final_answer,
                         "run_type": "software_agent_with_hybrid_user" if self.simulator_mode == "hybrid" else "software_fixture", "model": None,
                         "simulator": {"mode": self.simulator_mode,
                                       "metadata": self.interpreter.metadata() if callable(getattr(self.interpreter, "metadata", None)) else {},
                                       "usage": getattr(self.interpreter, "usage", {}) if self.interpreter else {},
                                       "elapsed_seconds": self.simulator_seconds},
                         "metrics": {"tool_calls": self.tool_calls, "agent_steps": self.steps,
                                     "user_turns": self.user_turns, "input_tokens": None,
                                     "output_tokens": None, "total_tokens": None, "cost_usd": None,
                                     "measurement_status": "not_applicable_no_model",
                                     "agent_inference_attempts": 0}})
