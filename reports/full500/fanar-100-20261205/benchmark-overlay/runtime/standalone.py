"""Benchmark-side JSONL client. The separate harness sees only the public view."""
from copy import deepcopy
import json
import os
from pathlib import Path
import time

from jsonschema import Draft202012Validator

from runtime.adapters import CommandAgent, strict_json
from runtime.contracts import AgentBudgetExceeded, AgentProtocolError
from runtime.public_catalog import direct_function_catalog


def opening(view):
    catalog, aliases, actions = direct_function_catalog(view, "ar")
    context = deepcopy({k: v for k, v in view.items() if k not in {"tools", "policy", "agent_input"}})
    context["agent_input"] = deepcopy({k: v for k, v in view["agent_input"].items() if k != "user_request"})
    context["protocol"].pop("action_schemas", None)
    policy = view["policy"]
    public = {"request": view["agent_input"]["user_request"], "context": context, "tools": catalog,
              "policy": policy if isinstance(policy, str) else json.dumps(policy, ensure_ascii=False)}
    return {"kind": "begin", "protocol_version": 1, "public": public}, aliases, actions


def delivery(previous, view, native_id, action):
    messages = view["conversation"]
    if previous != messages[:len(previous)]:
        raise RuntimeError("Public conversation changed before observation delivery")
    new = messages[len(previous):]
    update = {"messages": deepcopy(new), "clock": deepcopy(view.get("clock")),
              "protocol": deepcopy(view["protocol"])}
    if action["type"] == "tool_call":
        receipts = [m for m in new if m.get("role") == "tool"]
        if (len(receipts) != 1 or receipts[0].get("call_id") != action["call_id"]
                or receipts[0].get("name") != action["name"]):
            raise RuntimeError("Missing or ambiguous correlated public tool receipt")
        observation = receipts[0].get("content")
        if isinstance(observation, dict) and observation.get("ok") is False:
            error = observation.get("error")
            if not isinstance(error, dict) or not isinstance(error.get("code"), str) or not error["code"]:
                raise RuntimeError("Invalid public tool error receipt")
            commit = error.get("commit_state")
            if commit != "not_committed" or error["code"] == "INVALID_ARGUMENTS":
                disposition = "correctable" if commit == "not_committed" else "unknown_commit"
                return {"kind": "tool_error", "call_id": native_id, "disposition": disposition,
                        "error": {**deepcopy(error), "public_context": update}}
    if action["type"] == "ask_user" and not any(m.get("role") == "user" for m in new):
        raise RuntimeError("No public user reply delivered")
    return {"kind": "tool_response", "call_id": native_id, "value": update}


class StandaloneAgent:
    def __init__(self, spec, *, cwd, folder):
        self.command = list(spec["command"])
        self.cwd, self.folder = Path(cwd), Path(folder)
        self.timeout = spec.get("request_timeout", 600)
        self.env = {k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL", *spec.get("command_env", [])) if k in os.environ}
        self.env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        self.client = self.deadline = None
        self.calls = []
        self.epoch = 0
        self.receipt_dir = self.folder / "inference"
        self.reset_context()

    def close(self):
        if self.client is not None:
            self.client.close()
            self.client = None

    def reset_context(self):
        self.close()
        self.epoch += 1
        self.previous = []
        self.pending = None
        self.ids = set()

    def reset_session(self, boundary):
        self.reset_context()

    def exclude_user_dispatch_time(self, seconds):
        if self.deadline is not None:
            self.deadline += seconds

    def start(self, view):
        packet, self.aliases, self.actions = opening(view)
        limits = view["protocol"]["limits"]
        count = max(1, int(limits.get("max_agent_steps", limits.get("max_steps", 200))))
        self.trace = self.folder / f"harness-epoch-{self.epoch:03d}.jsonl"
        self.offset = 0
        # The benchmark clock spans epochs and excludes user-dispatch time where declared by the pack.
        args = [*self.command, "--max-model-calls", str(count), "--max-external-calls", str(count),
                "--max-wall-seconds", "86400", "--trace", str(self.trace)]
        self.client = CommandAgent(args, cwd=self.cwd, stderr_path=self.trace.with_suffix(".stderr"), env=self.env)
        return packet

    def receipt(self, entry):
        if not self.trace.exists():
            return
        with self.trace.open("rb") as stream:
            stream.seek(self.offset)
            for line in stream:
                if not line.endswith(b"\n"):
                    break
                event = json.loads(line)
                self.offset += len(line)
                if event["event"] == "model_request":
                    p = event["payload"]
                    entry.update(request=p, request_messages=p.get("input", p.get("messages")), request_tools=p.get("tools", []),
                                 provider_receipt={"request": p, "response": None, "capture_level": "standalone_redacted"})
                elif event["event"] == "model_response" and "provider_receipt" in entry:
                    entry["provider_receipt"]["response"] = event["payload"]
                elif event["event"] == "assistant_turn":
                    entry.update(event.get("usage") or {})
                    entry["returned_model"] = event.get("returned_model")
                elif event["event"] == "started":
                    entry["harness_version"] = event["version"]
                    entry["model_api"] = event.get("model_api")

    def __call__(self, view):
        if self.deadline is None:
            self.deadline = time.monotonic() + view["protocol"]["limits"]["max_wall_seconds"]
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise AgentBudgetExceeded("Public trial wall budget exhausted")
        packet = self.start(view) if self.client is None else delivery(self.previous, view, *self.pending)
        self.previous = deepcopy(view["conversation"])
        entry = {"attempt": len(self.calls) + 1, "epoch": self.epoch, "cost_usd": None}
        if packet["kind"] == "tool_error":
            entry["delivered_rejection"] = {"call_id": packet["call_id"], "disposition": packet["disposition"],
                                            "error": deepcopy(packet["error"])}
        self.calls.append(entry)
        if len(json.dumps(packet, ensure_ascii=False, separators=(",", ":")).encode()) > 1_048_576:
            raise RuntimeError("Public delivery exceeds the JSONL packet limit")
        try:
            reply = self.client.exchange(packet, min(remaining, self.timeout + 10))
        finally:
            self.receipt(entry)
        if not isinstance(reply, dict):
            raise RuntimeError("Invalid standalone response")
        kind = reply.get("kind")
        if kind == "error":
            code = reply.get("code", "unknown_harness_error")
            entry.update(status="stopped", error_type=code, http_status=reply.get("http_status"))
            if code in {"model_call_budget_exhausted", "external_call_budget_exhausted", "model_output_token_limit", "wall_budget_exhausted"}:
                raise AgentBudgetExceeded(code)
            if code in {"unsupported_parallel_or_refused_call", "invalid_or_reused_call_id", "unoffered_tool",
                        "invalid_tool_arguments", "invalid_json", "empty_model_answer", "invalid_user_question"}:
                raise AgentProtocolError(code)
            raise RuntimeError(code)
        entry["status"] = "returned"
        if kind == "final":
            content = reply["answer"]
            schema = view["protocol"].get("response_schema", {"type": "string"})
            if schema.get("type") != "string":
                try:
                    content = strict_json(content)
                except (TypeError, ValueError):
                    pass
            if "final" not in view["protocol"]["allowed_actions"] or not Draft202012Validator(schema).is_valid(content):
                raise AgentProtocolError("Final answer violates the public response schema")
            return {"type": "final", "content": content}
        if (kind != "tool_request" or set(reply) != {"kind", "tool", "arguments", "call_id"}
                or not isinstance(reply["tool"], str) or not isinstance(reply["arguments"], dict)
                or not isinstance(reply["call_id"], str) or not reply["call_id"] or reply["call_id"] in self.ids):
            raise AgentProtocolError("Invalid or reused public function request")
        name, args, native_id = reply["tool"], reply["arguments"], reply["call_id"]
        self.ids.add(native_id)
        if name in self.aliases:
            original = self.aliases[name]
            if "tool_call" not in view["protocol"]["allowed_actions"] or original not in {s["name"] for s in view["tools"]}:
                raise AgentProtocolError("Function is not offered in this turn")
            # The pack counts every attempt and validates arguments before invoking any handler.
            action = {"type": "tool_call", "name": original, "arguments": args, "call_id": f"standalone-turn-{len(self.calls)}"}
        elif name in self.actions:
            act, schema = self.actions[name]
            if act not in view["protocol"]["allowed_actions"] or not Draft202012Validator(schema).is_valid(args):
                raise AgentProtocolError("Communication action violates the public schema")
            action = {"type": act, **args}
        else:
            raise AgentProtocolError("Unoffered standalone function")
        self.pending = native_id, action
        return action

    def metadata(self):
        fields = {"attempt", "epoch", "status", "input_tokens", "output_tokens", "total_tokens", "cost_usd",
                  "error_type", "http_status", "returned_model", "harness_version", "model_api", "delivered_rejection"}
        return {"adapter": "standalone-jsonl-v1", "native_tool_calling": True,
                "inference_calls": [{k: v for k, v in c.items() if k in fields} for c in self.calls]}
