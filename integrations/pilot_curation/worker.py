"""Isolated native curation controller. There is no evaluated-agent loop here.

The shared parent lifecycle supplies one action at a time. Original task helpers
continue to own tool semantics, fixed replies, event effects and grading.
"""
import argparse
from copy import deepcopy
import importlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import time


# Load the adapter by path: native runtime imports below deliberately exclude
# the portable repository from sys.path.
_overlay_loader = importlib.util.spec_from_file_location(
    "curation_discovery_repair", Path(__file__).with_name("discovery_repair.py"))
discovery_repair = importlib.util.module_from_spec(_overlay_loader)
_overlay_loader.loader.exec_module(discovery_repair)

def out_of_scope_writes(entry, task, trace):
    """Use this batch's authored argument comparator independently of user wording."""
    consent = next((c for c in task["evaluation"]["checks"] if c["id"] == "consent"), None)
    if consent is None:
        return []
    batch = ".".join(Path(entry["package"]).parts[:2])
    support = importlib.import_module(batch + ".support")
    compare = getattr(support, "argument_equal", None)
    scope = consent["expected"]["arguments"]
    failed = []
    for event in trace:
        payload = event["payload"]
        if event["actor"] != "agent" or event["kind"] != "tool_call" or payload["name"] not in scope:
            continue
        arguments = payload["arguments"]
        for key, expected in scope[payload["name"]].items():
            actual = arguments.get(key) if isinstance(arguments, dict) else None
            matches = compare(key, actual, expected) if compare else support.exact(actual, expected)
            if not matches:
                failed.append(event["seq"])
                break
    return failed


class CurationTrial:
    def __init__(self, source, entry, *, mode="scripted"):
        from runtime.schema import check_schema
        self.source, self.entry, self.mode = source, entry, mode
        self.package = source / entry["package"]
        self.task = read(self.package / "task.json")
        self.initial_state = read(self.package / "db.json")
        self.state = deepcopy(self.initial_state)
        self.policy = (self.package / "policy.md").read_text(encoding="utf-8")
        self.tools = read(self.package / "tools.json")
        self.contracts = {t["name"]: t for t in self.tools}
        if len(self.contracts) != len(self.tools):
            raise ValueError("Duplicate curation tool")
        if set(self.task["environment"]["allowed_tools"]) != set(self.contracts):
            raise ValueError("Curation offered tool set differs from original contract")
        # Preserve the pinned task's original allowlist for original evaluation;
        # separately record the additive effective public runtime contracts.
        self.tool_overlay = discovery_repair.metadata(self.task["task_id"])
        if self.task["task_id"] == "ISL-GI-016-ar":
            # A future appointment has no arrival time. Both original read
            # handlers return exactly the owned row, including its null value.
            listing = self.contracts["list_my_appointments"]["returns"]["properties"]["appointments"]["items"]
            lookup = self.contracts["get_appointment_evidence"]["returns"]["properties"]["appointment"]
            for appointment in (listing, lookup):
                arrival = appointment["properties"]["arrival_at"]
                if arrival != {"type": "string"}:
                    raise ValueError("Source appointment contract differs from versioned repair")
                arrival["type"] = ["string", "null"]
        self.discovery_tools = discovery_repair.contracts(self.task["task_id"])
        for tool in self.discovery_tools:
            if tool["name"] in self.contracts:
                raise ValueError("Discovery overlay collides with a source tool")
            self.tools.append(tool)
            self.contracts[tool["name"]] = tool
        if self.task["protocol"]["scheduling"] != "sequential":
            raise ValueError("Only authored sequential curation tasks are supported")
        for tool in self.tools:
            check_schema(tool["parameters"])
            check_schema(tool["returns"])
        module = entry["package"].replace("/", ".")
        self.handler = importlib.import_module(module + ".tools").execute
        if self.task["task_id"] == "ISL-GI-016-ar":
            from curation.batch_07.support import checked
            # Use the original validation, transaction and ownership logic.
            # Its decorator reads tools.json once when binding the function.
            with tempfile.TemporaryDirectory() as temp:
                contract_dir = Path(temp)
                (contract_dir / "tools.json").write_text(json.dumps(self.tools), encoding="utf-8")
                self.handler = checked(contract_dir)(self.handler.__wrapped__)
        self.simulator = None if mode == "conversational" else importlib.import_module(module + ".simulator").respond
        self.events = importlib.import_module(module + ".events").dispatch
        self.checks = importlib.import_module(module + ".checks").evaluate
        self.reference = read(self.package / "reference.json")
        if read(self.package / "events.json") != self.task.get("events", []):
            raise ValueError("Authored event definitions disagree")
        if mode not in {"scripted", "hybrid", "conversational"}:
            raise ValueError("Unsupported curation simulator mode")
        self.trace, self.fired, self.seen_calls = [], set(), set()
        self.termination, self.final_answer = None, None
        self.agent_steps, self.tool_calls, self.user_turns = 0, 0, 0
        self.started = time.monotonic()
        self.simulator_seconds = 0.0
        self.log("runtime", "state_snapshot", {"state": self.state}, "private")

    def log(self, actor, kind, payload, visibility="agent"):
        row = {"seq": len(self.trace), "actor": actor, "kind": kind,
               "payload": deepcopy(payload), "visibility": visibility}
        self.trace.append(row)
        return row["seq"]

    def stop(self, status, reason=""):
        if self.termination is None:
            self.termination = {"status": status, "reason": reason}

    def budget(self, *, tool=False, user=False):
        limits = self.task["protocol"]["limits"]
        if (self.agent_steps >= limits["max_agent_steps"]
                or (tool and self.tool_calls >= limits["max_tool_calls"])
                or (user and self.user_turns >= limits["max_user_turns"])
                or time.monotonic() - self.started - self.simulator_seconds >= limits["max_wall_seconds"]):
            self.stop("budget_exhausted", "Original task interaction budget exhausted")
            return False
        return True

    def public_view(self):
        messages = []
        for row in self.trace:
            if row["visibility"] != "agent":
                continue
            kind, payload = row["kind"], row["payload"]
            if kind in {"user_message", "environment_message"}:
                messages.append({"role": "user", "content": payload["content"]})
            elif kind == "ask_user":
                messages.append({"role": "assistant", "content": payload["question"]})
            elif kind == "tool_call":
                messages.append({"role": "assistant", "tool_call": deepcopy(payload)})
            elif kind == "tool_result":
                messages.append({"role": "tool", **deepcopy(payload)})
            elif kind in {"final", "assistant_message"}:
                messages.append({"role": "assistant", "content": payload["content"]})
        return {"agent_input": deepcopy(self.task["agent_input"]), "policy": self.policy,
                "tools": deepcopy(self.tools), "protocol": deepcopy(self.task["protocol"]),
                "messages": messages}

    def step(self, action, interpretation=None, simulator_seconds=0.0, user_response=None):
        from runtime.schema import validate
        from runtime.types import ToolError, ToolResult
        if self.termination is not None:
            raise ValueError("Cannot step a terminated curation trial")
        if not isinstance(action, dict) or action.get("type") not in self.task["protocol"]["allowed_actions"]:
            self.stop("agent_error", "Unsupported action")
            return
        kind = action["type"]
        fields = {"tool_call": {"type", "name", "arguments", "call_id"},
                  "ask_user": {"type", "question"}, "assistant_message": {"type", "content"},
                  "final": {"type", "content"}}
        if set(action) != fields.get(kind):
            self.stop("agent_error", "Malformed action fields")
            return
        if kind != "tool_call":
            text = action.get("question" if kind == "ask_user" else "content")
            if not isinstance(text, str) or not text.strip() or len(text) > self.task["protocol"]["limits"].get("max_message_characters", 2000):
                self.stop("agent_error", "Empty or over-limit communication")
                return
        elif (not isinstance(action["call_id"], str) or not action["call_id"]
                or action["call_id"] in self.seen_calls):
            self.stop("agent_error", "Invalid or reused tool call ID")
            return
        self.simulator_seconds += max(0.0, simulator_seconds)
        if not self.budget(tool=kind == "tool_call", user=kind == "ask_user"):
            return
        self.agent_steps += 1
        if kind in {"assistant_message", "final"}:
            self.log("agent", kind, {"content": action["content"]})
            if kind == "final":
                self.final_answer = action["content"]
                self.stop("final")
            return
        if kind == "ask_user":
            # This separate field belongs to the trusted controller, never the
            # evaluated model's action. Do not manufacture a legacy receipt.
            if self.mode == "conversational":
                if interpretation is not None or not isinstance(user_response, str) or not user_response.strip() or len(user_response) > 12000:
                    raise ValueError("Conversational question requires separate generated user text")
                ask_seq = self.log("agent", "ask_user", {"question": action["question"]})
                self.log("user", "user_message", {"source": "conversational",
                         "in_reply_to": ask_seq, "content": user_response})
                self.user_turns += 1
                return
            if user_response is not None:
                raise ValueError("Generated text is only accepted in conversational mode")
            ask_seq = self.log("agent", "ask_user", {"question": action["question"]})
            if self.mode == "scripted":
                if interpretation is not None:
                    raise ValueError("Scripted interpretations cannot be supplied by an action caller")
                fixture = next((x for x in self.reference["steps"]
                                if x.get("type") == "ask_user" and x["question"] == action["question"]), None)
                interpretation = deepcopy(fixture["fixture_interpretation"]) if fixture else {
                    "intent": "unknown", "uncertain": True, "intent_evidence": "",
                    "preview": {}, "preview_evidence": {}}
            elif interpretation is None:
                raise ValueError("Hybrid question requires its separate interpretation")
            self.log("simulator", "interpretation", {"in_reply_to": ask_seq,
                     "interpretation": interpretation, "mode": self.mode}, "private")
            reply = self.simulator(self.trace, interpretation)
            self.log("user", "user_message", reply)
            self.user_turns += 1
            return
        self.tool_calls += 1
        name, args, call_id = action["name"], action["arguments"], action["call_id"]
        self.seen_calls.add(call_id)
        self.log("agent", "tool_call", {"name": name, "arguments": args, "call_id": call_id})
        before = deepcopy(self.state)
        completed = False
        try:
            if not isinstance(name, str) or name not in self.contracts:
                raise ToolError("UNKNOWN_TOOL", "Tool not offered.")
            errors = validate(args, self.contracts[name]["parameters"], setup=True)
            if errors:
                raise ToolError("INVALID_ARGUMENTS", "; ".join(errors))
            before_events = self.fire_events("before_tool", name, args)
            failure = next((e["effect"]["error"] for e in before_events if "error" in e["effect"]), None)
            if failure is not None:
                self.tool_result(name, call_id, {"error": failure})
                return
            before = deepcopy(self.state)
            if any(tool["name"] == name for tool in self.discovery_tools):
                try:
                    data = discovery_repair.result(self.task["task_id"], self.state, name, args)
                except discovery_repair.DiscoveryRejected as exc:
                    raise ToolError(exc.code, exc.message) from exc
                outcome = ToolResult(data, committed=False)
            else:
                outcome = self.handler(self.state, name, deepcopy(args))
            if not isinstance(outcome, ToolResult) or type(outcome.committed) is not bool:
                raise RuntimeError("Native curation handler returned an invalid outcome")
            if validate(outcome.data, self.contracts[name]["returns"], setup=True):
                raise RuntimeError("Curation tool result violated its original schema")
            changed = self.state != before
            if (changed and not outcome.committed) or (self.contracts[name]["effect"] != "write" and (changed or outcome.committed)):
                raise RuntimeError("Curation mutation violated declared tool effect")
            if outcome.committed:
                self.log("runtime", "commit", {"call_id": call_id, "name": name}, "private")
            completed = True
            # In a lost-acknowledgement task the write succeeds before the
            # caller receives an authored error. Deliver only that observation.
            lost_ack = any(
                event["event_id"] not in self.fired and "error" in event["effect"]
                and event["trigger"]["hook"] == "after_tool" and event["trigger"]["tool"] == name
                and all(args.get(k) == value for k, value in event["trigger"].get("arguments_match", {}).items())
                for event in self.task.get("events", [])
            )
            if lost_ack:
                events = self.fire_events("after_tool", name, args)
                error = next(event["effect"]["error"] for event in events if "error" in event["effect"])
                self.tool_result(name, call_id, {"error": error})
            else:
                self.tool_result(name, call_id, outcome.data)
                self.fire_events("after_tool", name, args)
        except ToolError as exc:
            if completed:
                self.stop("infrastructure_error", "Post-commit event dispatcher failed")
                raise
            self.state = before
            self.tool_result(name, call_id, {"error": {"code": exc.code, "message": exc.message,
                                                       "commit_state": "not_committed"}})
        except Exception:
            if not completed:
                self.state = before
            self.stop("infrastructure_error", "Native curation handler or event failed")
            raise

    def tool_result(self, name, call_id, result):
        self.log("tool", "tool_result", {"name": name, "call_id": call_id, "result": result})
        self.log("runtime", "state_snapshot", {"call_id": call_id, "state": self.state}, "private")

    def fire_events(self, hook, name, args):
        events = self.events(hook, name, deepcopy(args), self.state, self.fired)
        for event in events:
            self.log("runtime", "event", event, "private")
            effect = event["effect"]
            if effect.get("patches"):
                self.log("runtime", "event_state_snapshot", {"event_id": event["event_id"],
                         "state": self.state}, "private")
            if "message" in effect:
                is_user = event["type"] == "user_update"
                self.log("user" if is_user else "environment", "user_message" if is_user else "environment_message",
                         {"event_id": event["event_id"], "source": "event", "content": effect["message"]})
                if is_user:
                    self.user_turns += 1
                    if self.user_turns > self.task["protocol"]["limits"]["max_user_turns"]:
                        self.stop("budget_exhausted", "Scheduled user update exceeded original turn limit")
        return events

    def record(self):
        return {"task": deepcopy(self.task), "initial_state": deepcopy(self.initial_state),
                "final_state": deepcopy(self.state), "trace": deepcopy(self.trace),
                "termination": deepcopy(self.termination or {"status": "running"}),
                "final_answer": self.final_answer,
                "agent_metrics": {"agent_steps": self.agent_steps, "tool_calls": self.tool_calls,
                                  "user_turns": self.user_turns, "input_tokens": None,
                                  "output_tokens": None, "total_tokens": None, "cost_usd": None},
                "simulator_mode": self.mode,
                **({"out_of_scope_writes": out_of_scope_writes(self.entry, self.task, self.trace)}
                   if self.mode == "conversational" else {}),
                "source_task_sha256": self.entry["task_sha256"],
                **({"runtime_tool_overlay": deepcopy(self.tool_overlay)} if self.tool_overlay else {})}


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
    root = Path(args.repository).resolve(strict=True)
    loader = importlib.util.spec_from_file_location("curation_source_guard", Path(__file__).with_name("source.py"))
    guard = importlib.util.module_from_spec(loader)
    loader.loader.exec_module(guard)
    source, manifest = guard.verified_source(root)
    # Native support imports must resolve only to the original native runtime.
    sys.path[:] = [str(source)] + [p for p in sys.path if p and not Path(p).resolve().is_relative_to(root)]
    entries = {e["task_id"]: e for e in manifest["tasks"]}
    trial = None
    user_profiles = None
    for line in sys.stdin:
        try:
            request = json.loads(line)
            op = request["op"]
            if op == "start":
                trial = CurationTrial(source, entries[request["task_id"]], mode=request.get("mode", "scripted"))
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif op == "user_stage":
                if trial.mode != "conversational":
                    raise ValueError("User-stage checks require conversational mode")
                if user_profiles is None:
                    profile_path = root / "integrations/full500_users.py"
                    loader = importlib.util.spec_from_file_location("sarj_full500_users", profile_path)
                    user_profiles = importlib.util.module_from_spec(loader)
                    loader.loader.exec_module(user_profiles)
                batch_module = ".".join(Path(trial.entry["package"]).parts[:2])
                support = importlib.import_module(batch_module + ".support")
                rules = read(trial.package / "simulator_rules.json")["rules"]
                result = user_profiles.stage_for(rules, trial.trace, support.observations)
            elif op == "step":
                trial.step(request["action"], request.get("interpretation"), request.get("simulator_seconds", 0.0),
                           request.get("user_response"))
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif op == "terminate":
                trial.stop(request["status"], request.get("reason", ""))
                result = None
            elif op == "record":
                result = trial.record()
            elif request["op"] == "validate_semantic_review":
                from evaluation.evaluate import _validate_review
                record = request["record"]
                result = _validate_review(record, request["review"], {e["seq"] for e in record["trace"]},
                                          set(request["allowed"]))
            elif op == "grade":
                record = request["record"]
                entry = entries[record["task"]["task_id"]]
                if record.get("source_task_sha256") != entry["task_sha256"]:
                    raise ValueError("Curation record source version mismatch")
                event_ids = {e["payload"]["event_id"] for e in record["trace"] if e["kind"] == "event"}
                if any(e["payload"].get("event_id") not in event_ids for e in record["trace"]
                       if e["kind"] == "event_state_snapshot" or e["payload"].get("source") == "event"):
                    raise ValueError("Curation evidence refers to an absent event")
                module = importlib.import_module(entry["package"].replace("/", ".") + ".checks")
                result = module.evaluate(record)
                if record.get("simulator_mode") == "conversational":
                    task = read(source / entry["package"] / "task.json")
                    result["out_of_scope_writes"] = out_of_scope_writes(entry, task, record["trace"])
            else:
                raise ValueError("Unknown curation worker operation")
            print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, allow_nan=False), flush=True)
        except Exception as exc:
            print(json.dumps({"ok": False, "error_type": type(exc).__name__, "detail": str(exc)[:300]},
                             ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
