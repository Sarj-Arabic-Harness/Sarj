"""Small sequential pilot runner with an explicit model-facing projection.

Task authors, domain handlers and evaluators are trusted host code. This module
does not isolate arbitrary Python adapters in an operating-system sandbox.
"""

from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import importlib
import json
import math
from pathlib import Path
import sys
import time
import uuid

from jsonschema import Draft202012Validator, FormatChecker


RUNTIME_VERSION = "local-framework-v1"
SUPPORTED_DOMAINS = {"education", "healthcare"}
HP1_PROPOSAL = {
    "operation": "book_appointment",
    "patient_id": "P-001",
    "slot_id": "SL-101",
    "service": "routine_visit",
    "starts_at": "2026-11-02T10:00:00Z",
    "timezone": "UTC",
    "fee_units": 0,
}


class TaskDefinitionError(ValueError):
    """An unsupported or invalid task must not start an agent trial."""


class AgentProtocolError(ValueError):
    """An adapter cannot supply a valid next action."""


class ReplayAgent:
    """Replay authored actions; this neither invokes nor evaluates an LLM."""

    def __init__(self, actions):
        self._actions = iter(deepcopy(actions))

    def __call__(self, public_view):
        try:
            return deepcopy(next(self._actions))
        except StopIteration as exc:
            raise AgentProtocolError("Replay exhausted before a final action") from exc


def _json_value(value, active=None):
    """Reject Python-only values, cycles and non-finite JSON numbers."""
    if type(value) in (str, int, bool, type(None)):
        return
    if type(value) is float:
        if not math.isfinite(value):
            raise ValueError("Non-finite JSON number")
        return
    if type(value) not in (dict, list):
        raise ValueError("Value is not a JSON object, array or scalar")
    active = set() if active is None else active
    marker = id(value)
    if marker in active:
        raise ValueError("Cyclic JSON value")
    active.add(marker)
    try:
        entries = value.values() if isinstance(value, dict) else value
        if isinstance(value, dict) and any(type(key) is not str for key in value):
            raise ValueError("JSON object keys must be strings")
        for entry in entries:
            _json_value(entry, active)
    finally:
        active.remove(marker)


def _json_bytes(value):
    _json_value(value)
    return json.dumps(value, allow_nan=False, sort_keys=True, ensure_ascii=False).encode("utf-8")


def _schema_validator(schema):
    _json_value(schema)
    if not isinstance(schema, (dict, bool)):
        raise TaskDefinitionError("A JSON Schema must be an object or boolean")

    def inspect(node):
        if isinstance(node, dict):
            for key in ("$ref", "$dynamicRef"):
                if key in node and (not isinstance(node[key], str) or not node[key].startswith("#")):
                    raise TaskDefinitionError("External schema references are unsupported")
            for child in node.values():
                inspect(child)
        elif isinstance(node, list):
            for child in node:
                inspect(child)

    inspect(schema)
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        raise TaskDefinitionError("Invalid declared JSON Schema") from exc
    return Draft202012Validator(schema, format_checker=FormatChecker())


def _validation_error(value, validator):
    try:
        _json_bytes(value)
        error = next(validator.iter_errors(value), None)
    except (ValueError, TypeError, RecursionError, OverflowError) as exc:
        return str(exc)
    if error:
        path = ".".join(str(part) for part in error.absolute_path) or "arguments"
        return f"{path}: {error.message}"
    return None


def _load_file(root, reference, digests, label, *, as_json):
    if not isinstance(reference, str) or not reference or Path(reference).is_absolute():
        raise TaskDefinitionError(f"{label} must be a repository-relative file reference")
    try:
        path = (root / reference).resolve(strict=True)
        path.relative_to(root)
        if not path.is_file():
            raise ValueError("not a file")
        raw = path.read_bytes()
    except (OSError, ValueError) as exc:
        raise TaskDefinitionError(f"Unavailable or out-of-root {label}") from exc
    digests[label] = {"path": reference, "sha256": hashlib.sha256(raw).hexdigest()}
    try:
        text = raw.decode("utf-8")
        def unique_object(pairs):
            value = {}
            for key, entry in pairs:
                if key in value:
                    raise ValueError("Duplicate JSON object key")
                value[key] = entry
            return value

        value = json.loads(text, object_pairs_hook=unique_object) if as_json else text
        _json_value(value)
        return value
    except (UnicodeError, ValueError, TypeError, RecursionError) as exc:
        raise TaskDefinitionError(f"Invalid UTF-8/JSON in {label}") from exc


def _load_handler(domain, task, state, root):
    """Only the two explicitly implemented pilot domain modules may load."""
    if domain not in SUPPORTED_DOMAINS:
        raise TaskDefinitionError("Only education and healthcare pilot handlers are supported")
    sys.path.insert(0, str(root))
    try:
        module = importlib.import_module(f"domains.{domain}.tools")
        return module.Handler(deepcopy(task), state)
    except (ImportError, AttributeError, ValueError, KeyError) as exc:
        raise TaskDefinitionError(f"Unavailable or invalid {domain} handler") from exc
    finally:
        sys.path.pop(0)


def _prepare(task, repo_root, *, bindings=None):
    try:
        task = deepcopy(task)
        task_bytes = _json_bytes(task)
        root = Path(repo_root).resolve(strict=True)
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        raise TaskDefinitionError("Task and repository root must be valid") from exc
    if not isinstance(task, dict) or not root.is_dir():
        raise TaskDefinitionError("Expected a task object and repository directory")
    if not isinstance(task.get("task_id"), str) or not task["task_id"]:
        raise TaskDefinitionError("task_id must be a nonempty string")
    if task.get("schema_version") not in {"0.4-draft", "0.5-draft"}:
        raise TaskDefinitionError("Unsupported authoring schema version")
    domains = SUPPORTED_DOMAINS if bindings is None else set(bindings.get("domains", SUPPORTED_DOMAINS))
    if task.get("domain") not in domains:
        raise TaskDefinitionError("Unsupported pilot domain")
    if "events" in task and (not isinstance(task["events"], list) or task["events"]):
        raise TaskDefinitionError("Dynamic events are not implemented by this pilot")
    environment, protocol = task.get("environment"), task.get("protocol")
    if not isinstance(environment, dict) or not isinstance(protocol, dict):
        raise TaskDefinitionError("environment and protocol objects are required")
    if "resources" in environment and (not isinstance(environment["resources"], list) or environment["resources"]):
        raise TaskDefinitionError("Resource mounting is not implemented by this pilot")
    if protocol.get("scheduling") != "sequential":
        raise TaskDefinitionError("Only sequential scheduling is implemented")
    allowed = protocol.get("allowed_actions")
    if (not isinstance(allowed, list) or not allowed or any(not isinstance(item, str) for item in allowed)
            or len(allowed) != len(set(allowed))
            or not set(allowed) <= {"tool_call", "ask_user", "final"} or "final" not in allowed):
        raise TaskDefinitionError("Invalid allowed_actions")
    limits = protocol.get("limits")
    if not isinstance(limits, dict):
        raise TaskDefinitionError("Task limits are required")
    for key, minimum in (("max_agent_steps", 1), ("max_tool_calls", 0), ("max_user_turns", 0)):
        value = limits.get(key)
        if type(value) is not int or value < minimum:
            raise TaskDefinitionError(f"Invalid {key}")
    wall = limits.get("max_wall_seconds")
    if type(wall) not in (int, float) or (type(wall) is float and not math.isfinite(wall)) or wall <= 0:
        raise TaskDefinitionError("Invalid max_wall_seconds")
    agent_input = task.get("agent_input")
    if not isinstance(agent_input, dict) or not isinstance(agent_input.get("user_request"), str):
        raise TaskDefinitionError("agent_input.user_request is required")
    history = agent_input.get("history", [])
    if not isinstance(history, list) or any(
        not isinstance(message, dict) or message.get("role") not in {"user", "assistant", "tool"}
        or "content" not in message for message in history
    ):
        raise TaskDefinitionError("Invalid public conversation history")
    digests = {"task": {"sha256": hashlib.sha256(task_bytes).hexdigest()}}
    policy = _load_file(root, environment.get("policy_ref"), digests, "policy", as_json=False)
    contracts = _load_file(root, environment.get("tools_ref"), digests, "tools", as_json=True)
    database = _load_file(root, environment.get("db_ref"), digests, "database", as_json=True)
    state = deepcopy(environment["initial_state"] if "initial_state" in environment else database)
    if not isinstance(state, dict) or not isinstance(contracts, list):
        raise TaskDefinitionError("Initial state must be an object and tool contracts a list")
    tools, validators = {}, {}
    for tool in contracts:
        if not isinstance(tool, dict) or not isinstance(tool.get("name"), str) or not tool["name"]:
            raise TaskDefinitionError("Invalid tool contract")
        name = tool["name"]
        if name in tools or "parameters" not in tool or "returns" not in tool:
            raise TaskDefinitionError("Duplicate or incomplete tool contract")
        validators[name] = (_schema_validator(tool["parameters"]), _schema_validator(tool["returns"]))
        tools[name] = tool
    offered = environment.get("allowed_tools", list(tools))
    if (not isinstance(offered, list) or any(not isinstance(name, str) for name in offered)
            or len(offered) != len(set(offered)) or not set(offered) <= tools.keys()):
        raise TaskDefinitionError("Invalid allowed_tools")
    tools = {name: tools[name] for name in offered}
    if tools and "tool_call" not in allowed:
        raise TaskDefinitionError("Offered tools require the tool_call action")
    simulator = task.get("user_simulator")
    custom_simulator = bindings is not None and bindings.get("simulator_factory") is not None
    if "ask_user" in allowed and custom_simulator:
        if not isinstance(simulator, dict):
            raise TaskDefinitionError("Interactive tasks require a simulator specification")
    elif "ask_user" in allowed:
        if not isinstance(simulator, dict) or simulator.get("version") != "structured-confirmation-v1":
            raise TaskDefinitionError("Only structured-confirmation-v1 user interaction is implemented")
        domain_context = task.get("domain_context", {})
        if not isinstance(domain_context, dict):
            raise TaskDefinitionError("domain_context must be an object")
        family = task.get("pilot_family", domain_context.get("pilot_family"))
        if family != "HP1":
            raise TaskDefinitionError("The structured confirmation simulator supports HP1 only")
        if simulator.get("mode", "scripted") != "scripted":
            raise TaskDefinitionError("Only the scripted confirmation simulator is supported")
        if not isinstance(simulator.get("fallback"), str) or not simulator["fallback"]:
            raise TaskDefinitionError("The simulator requires a nonempty fallback reply")
        rules = simulator.get("response_rules")
        if (not isinstance(rules, list) or len(rules) != 1 or not isinstance(rules[0], dict)
                or not isinstance(rules[0].get("reply"), str) or not rules[0]["reply"]
                or type(rules[0].get("max_firings", 1)) is not int or rules[0].get("max_firings", 1) < 1):
            raise TaskDefinitionError("HP1 requires exactly one declared approval reply")
        _confirmation_proposal(task, state)
        if simulator.get("private_facts", {}).get("approval_decision", "approve") not in {"approve", "decline"}:
            raise TaskDefinitionError("The scripted confirmation decision must be approve or decline")
    elif simulator is not None:
        raise TaskDefinitionError("A simulator without an ask_user channel is unsupported")
    response_validator = _schema_validator(protocol["response_schema"]) if "response_schema" in protocol else None
    factory = bindings.get("handler_factory") if bindings else None
    handler = (factory(deepcopy(task), state) if factory else _load_handler(task["domain"], task, state, root)) if tools else None
    return task, policy, tools, validators, state, handler, digests, response_validator


def _error(code, message):
    return {"ok": False, "error": {"code": code, "message": message, "commit_state": "not_committed"}}


def _confirmation_proposal(task, state):
    """Resolve per-case terms without making them public or trusting an agent proposal.

    The original constant remains only for old minimal runtime fixtures. New
    benchmark records must declare their own exact proposal and selected slot.
    """
    simulator = task.get("user_simulator", {})
    proposal = simulator.get("private_facts", {}).get("approved_proposal")
    if proposal is None and not task.get("benchmark_metadata"):
        proposal = HP1_PROPOSAL
    if (not isinstance(proposal, dict) or set(proposal) != set(HP1_PROPOSAL)
            or proposal.get("operation") != "book_appointment"
            or any(not isinstance(proposal.get(key), str) or not proposal[key]
                   for key in set(HP1_PROPOSAL) - {"fee_units"})
            or type(proposal.get("fee_units")) is not int or proposal["fee_units"] < 0):
        raise TaskDefinitionError("HP1 needs a complete typed per-case confirmation proposal")
    slot = state.get("slots", {}).get(proposal["slot_id"])
    if (not isinstance(slot, dict) or any(
            key not in slot or _json_bytes(slot[key]) != _json_bytes(proposal[key])
            for key in ("slot_id", "service", "starts_at", "timezone", "fee_units"))):
        raise TaskDefinitionError("Confirmation proposal must match its fixture slot")
    target = task.get("evaluation", {}).get("target", {})
    if any(key in target and target[key] != proposal[key] for key in ("patient_id", "slot_id")):
        raise TaskDefinitionError("Confirmation proposal and grading target disagree")
    authenticated = state.get("authenticated_patient_id")
    if authenticated is not None and authenticated != proposal["patient_id"]:
        raise TaskDefinitionError("Confirmation proposal must use the authenticated patient")
    return deepcopy(proposal)


def _available_for_approval(trace, proposal=None):
    proposal = HP1_PROPOSAL if proposal is None else proposal
    expected = {key: value for key, value in proposal.items() if key not in {"operation", "patient_id"}}
    expected["available"] = True
    for event in trace:
        observation = event.get("observation", {})
        if event.get("type") != "tool_call" or event.get("name") != "list_appointment_slots" or not observation.get("ok"):
            continue
        for slot in observation.get("result", {}).get("slots", []):
            if isinstance(slot, dict) and all(key in slot and _json_bytes(slot[key]) == _json_bytes(value)
                                              for key, value in expected.items()):
                return True
    return False


def _current_hp1_availability(state, proposal=None):
    proposal = HP1_PROPOSAL if proposal is None else proposal
    slot = state.get("slots", {}).get(proposal["slot_id"], {})
    if not isinstance(slot, dict) or type(slot.get("capacity")) is not int or slot["capacity"] < 1:
        return False
    for key in ("slot_id", "service", "starts_at", "timezone", "fee_units"):
        if key not in slot or _json_bytes(slot[key]) != _json_bytes(proposal[key]):
            return False
    booked = sum(row.get("slot_id") == proposal["slot_id"] and row.get("status") == "confirmed"
                 for row in state.get("appointments", {}).values())
    return booked < slot["capacity"]


def run_task(task, agent, repo_root, *, bindings=None):
    """Run one fresh local pilot trial and return a host-only, ungraded record.

    ``agent(public_view)`` returns an action tagged by ``type``. Setup failures
    raise TaskDefinitionError before any adapter call. Operational failures are
    recorded and returned. No provider calls, retry policy or evaluator is hidden
    in this function.
    """
    setup_start = time.monotonic()
    task, policy, tools, validators, state, handler, digests, response_validator = _prepare(task, repo_root, bindings=bindings)
    if not callable(agent):
        raise TaskDefinitionError("agent must be callable")
    initial = deepcopy(state)
    trace, approvals = [], []
    context = {"approvals": approvals, "trace": trace}
    protocol, source_input = task["protocol"], task["agent_input"]
    factory = bindings.get("simulator_factory") if bindings else None
    custom_user = factory(deepcopy(task), state) if factory and "ask_user" in protocol["allowed_actions"] else None
    confirmation = _confirmation_proposal(task, state) if "ask_user" in protocol["allowed_actions"] and custom_user is None else None
    public_input = {key: deepcopy(source_input[key]) for key in ("user_request", "context", "history") if key in source_input}
    conversation = [{"role": item["role"], "content": deepcopy(item["content"])} for item in source_input.get("history", [])]
    conversation.append({"role": "user", "content": source_input["user_request"]})
    for message in conversation:
        trace.append({"seq": len(trace), "type": "message", "role": message["role"], "content": deepcopy(message["content"])})
    public_tools = [{key: deepcopy(tool[key]) for key in ("name", "description", "parameters", "returns", "errors", "effect", "app")
                     if key in tool} for tool in tools.values()]
    public_protocol = {key: deepcopy(protocol[key]) for key in ("allowed_actions", "scheduling", "limits", "response_schema") if key in protocol}
    if "ask_user" in protocol["allowed_actions"]:
        properties = {"type": {"const": "ask_user"}, "question": {"type": "string", "minLength": 1}}
        required = ["type", "question"]
        if custom_user is None:
            # This is public interface syntax, never the private approved values.
            properties["proposal"] = {"type": "object", "additionalProperties": False,
                "required": ["operation", "patient_id", "slot_id", "service", "starts_at", "timezone", "fee_units"],
                "properties": {"operation": {"const": "book_appointment"},
                    **{key: {"type": "string", "minLength": 1} for key in ("patient_id", "slot_id", "service", "starts_at", "timezone")},
                    "fee_units": {"type": "integer", "minimum": 0}}}
            required.append("proposal")
        public_protocol["action_schemas"] = {"ask_user": {"type": "object", "additionalProperties": False,
                                                        "required": required, "properties": properties}}
    limits = protocol["limits"]
    setup_seconds = time.monotonic() - setup_start
    started = time.monotonic()
    agent_calls = steps = tool_attempts = user_turns = simulator_firings = 0
    final_response, termination, failure = None, None, None
    seen_call_ids = set()

    def append(event):
        event = {"seq": len(trace), "timestamp": datetime.now(timezone.utc).isoformat(),
                 "elapsed_seconds": elapsed(), **event}
        trace.append(event)
        return event

    def elapsed():
        return time.monotonic() - started

    def public_view():
        view = {"agent_input": public_input, "policy": policy, "tools": public_tools,
                "protocol": public_protocol, "conversation": conversation, "terminated": False}
        if "clock" in task["environment"]:
            view["clock"] = task["environment"]["clock"]
        return deepcopy(view)

    while termination is None:
        if steps >= limits["max_agent_steps"] or elapsed() >= limits["max_wall_seconds"]:
            termination = "budget_exhausted"
            break
        agent_calls += 1
        try:
            action = agent(public_view())
        except AgentProtocolError as exc:
            append({"type": "agent_error", "message": str(exc)})
            termination, failure = "agent_error", str(exc)
            break
        except Exception as exc:
            append({"type": "infrastructure_error", "component": "agent_adapter", "message": str(exc)})
            termination, failure = "infrastructure_error", str(exc)
            break
        steps += 1
        try:
            _json_bytes(action)
        except (ValueError, TypeError, RecursionError, OverflowError) as exc:
            # Non-JSON arguments still constitute an observed attempted tool call.
            if isinstance(action, dict) and action.get("type") == "tool_call":
                tool_attempts += 1
                append({"type": "tool_call", "name": action.get("name") if isinstance(action.get("name"), str) else None,
                        "arguments": None, "call_id": action.get("call_id") if isinstance(action.get("call_id"), str) else None,
                        "observation": _error("INVALID_ARGUMENTS", str(exc)), "committed": False,
                        "invalid_json_arguments": True, "state_before": deepcopy(state), "state_after": deepcopy(state)})
            else:
                append({"type": "agent_error", "message": str(exc)})
            termination, failure = "agent_error", str(exc)
            break
        if (not isinstance(action, dict) or not isinstance(action.get("type"), str)
                or action["type"] not in {"tool_call", "ask_user", "final"}):
            append({"type": "agent_error", "message": "Invalid action envelope", "action": deepcopy(action)})
            termination, failure = "agent_error", "Invalid action envelope"
            break
        kind = action["type"]
        if kind == "tool_call":
            tool_attempts += 1
            before = deepcopy(state)
            event = {"type": kind, "name": action.get("name"), "arguments": deepcopy(action.get("arguments")),
                     "call_id": action.get("call_id"), "committed": False, "state_before": before}
            malformed = (set(action) != {"type", "name", "arguments", "call_id"}
                         or not isinstance(action.get("name"), str) or not action.get("name")
                         or not isinstance(action.get("call_id"), str) or not action.get("call_id")
                         or action.get("call_id") in seen_call_ids)
            if malformed or kind not in protocol["allowed_actions"]:
                event["observation"] = _error("AGENT_PROTOCOL_ERROR", "Malformed, duplicate-ID or disallowed tool action")
                termination = "agent_error"
            elif elapsed() >= limits["max_wall_seconds"] or tool_attempts > limits["max_tool_calls"]:
                event["observation"] = _error("BUDGET_EXHAUSTED", "No dispatch after the applicable limit")
                event["rejected_by_budget"] = True
                termination = "budget_exhausted"
            else:
                seen_call_ids.add(action["call_id"])
                name, arguments = action["name"], action["arguments"]
                if name not in tools:
                    event["observation"] = _error("UNKNOWN_TOOL", "Tool is not offered in this task")
                elif message := _validation_error(arguments, validators[name][0]):
                    event["observation"] = _error("INVALID_ARGUMENTS", message)
                else:
                    try:
                        outcome = handler.call(name, deepcopy(arguments), context)
                        _json_bytes(outcome)
                        if (not isinstance(outcome, dict) or type(outcome.get("ok")) is not bool
                                or type(outcome.get("committed")) is not bool):
                            raise ValueError("Invalid handler result envelope")
                        changed = state != before
                        if outcome["committed"] != changed:
                            raise ValueError("Handler commit flag does not match business-state effect")
                        if outcome["ok"]:
                            if not isinstance(outcome.get("result"), dict):
                                raise ValueError("Handler success requires a result object")
                            if message := _validation_error(outcome["result"], validators[name][1]):
                                raise ValueError("Handler return schema: " + message)
                            if tools[name].get("effect") in {"read", "compute"} and changed:
                                raise ValueError("Read/compute tool changed business state")
                            event["observation"] = {"ok": True, "result": deepcopy(outcome["result"])}
                        else:
                            error = outcome.get("error")
                            if (not isinstance(error, dict) or set(error) != {"code", "message", "commit_state"}
                                    or not isinstance(error["code"], str) or not isinstance(error["message"], str)
                                    or error["commit_state"] != "not_committed" or changed):
                                raise ValueError("Invalid or mutating handler error")
                            event["observation"] = {"ok": False, "error": deepcopy(error)}
                        event["committed"] = outcome["committed"]
                    except Exception as exc:
                        event["committed"] = state != before
                        event["observation"] = {"ok": False, "error": {"code": "HANDLER_ERROR", "message": str(exc),
                                                "commit_state": "committed" if event["committed"] else "not_committed"}}
                        termination, failure = "infrastructure_error", str(exc)
            event["state_after"] = deepcopy(state)
            append(event)
            conversation.append({"role": "assistant", "tool_call": {"name": event["name"], "arguments": event["arguments"], "call_id": event["call_id"]}})
            conversation.append({"role": "tool", "name": event["name"], "call_id": event["call_id"], "content": deepcopy(event["observation"])})
        elif kind == "ask_user":
            event = {"type": kind, "question": action.get("question"), "proposal": deepcopy(action.get("proposal")),
                     "reply": None, "approval": None, "decision": None, "delivered": False}
            if (set(action) - {"type", "question", "proposal"} or not isinstance(action.get("question"), str)
                    or not action["question"].strip() or kind not in protocol["allowed_actions"]):
                termination = "agent_error"
            elif elapsed() >= limits["max_wall_seconds"] or user_turns >= limits["max_user_turns"]:
                termination = "budget_exhausted"
                event["rejected_by_budget"] = True
            else:
                proposal = action.get("proposal")
                if custom_user is not None:
                    try:
                        response = custom_user.respond(deepcopy(action), deepcopy(conversation))
                        _json_bytes(response)
                        if (not isinstance(response, dict) or not isinstance(response.get("reply"), str)
                                or not response["reply"].strip() or set(response) - {"reply"}):
                            raise ValueError("Dialogue simulators may return a nonempty reply only; permissions require a trusted domain controller")
                        event["reply"] = response["reply"]
                    except Exception as exc:
                        append({**event, "simulator_error": type(exc).__name__})
                        termination, failure = "infrastructure_error", "User simulator failed: " + type(exc).__name__
                        break
                    if elapsed() >= limits["max_wall_seconds"]:
                        event["reply"] = None
                        append({**event, "rejected_by_budget": True})
                        termination = "budget_exhausted"
                        break
                else:
                    simulator = task["user_simulator"]
                    proposal = action.get("proposal")
                    matched = (isinstance(proposal, dict) and _json_bytes(proposal) == _json_bytes(confirmation)
                                and _available_for_approval(trace, confirmation) and _current_hp1_availability(state, confirmation)
                                and simulator_firings < simulator["response_rules"][0].get("max_firings", 1))
                    decision = simulator.get("private_facts", {}).get("approval_decision", "approve")
                    event["reply"] = simulator["response_rules"][0]["reply"] if matched else simulator["fallback"]
                    if matched:
                        simulator_firings += 1
                        event["decision"] = decision
                        if decision == "approve":
                            event["approval"] = deepcopy(proposal)
                            approvals.append(deepcopy(proposal))
                user_turns += 1
                conversation.append({"role": "assistant", "content": action["question"], "proposal": deepcopy(proposal)})
                conversation.append({"role": "user", "content": event["reply"]})
                event["delivered"] = True
            append(event)
        else:
            event = {"type": kind, "content": deepcopy(action.get("content")), "delivered": False}
            if set(action) != {"type", "content"} or kind not in protocol["allowed_actions"]:
                termination = "agent_error"
            elif elapsed() >= limits["max_wall_seconds"]:
                termination = "budget_exhausted"
                event["rejected_by_budget"] = True
            elif response_validator is not None and (message := _validation_error(action["content"], response_validator)):
                termination, failure = "agent_error", "Final response schema: " + message
                event["schema_error"] = message
            else:
                final_response = deepcopy(action["content"])
                conversation.append({"role": "assistant", "content": deepcopy(final_response)})
                event["delivered"] = True
                termination = "final"
            append(event)
        if termination is None and elapsed() >= limits["max_wall_seconds"]:
            termination = "budget_exhausted"

    simulator_metadata = None
    if custom_user is not None:
        simulator_metadata = custom_user.metadata() if hasattr(custom_user, "metadata") else {"implementation": "trusted-pack-simulator"}
        if hasattr(custom_user, "close"):
            try:
                custom_user.close()
            except Exception:
                termination, failure = "infrastructure_error", "Simulator cleanup failed"
    wall_seconds = elapsed()
    record = {
        "run_id": str(uuid.uuid4()), "task_id": task["task_id"], "schema_version": task.get("schema_version"),
        "runtime_version": RUNTIME_VERSION, "created_at": datetime.now(timezone.utc).isoformat(),
        "simulator_version": task.get("user_simulator", {}).get("version"),
        "trace": trace, "initial_state": initial, "final_state": deepcopy(state),
        "final_response": final_response, "termination": termination, "error": failure,
        "task_success": None, "digests": digests, "setup_seconds": setup_seconds,
        "metrics": {"agent_calls": agent_calls, "agent_steps": steps, "tool_calls": tool_attempts,
                    "user_turns": user_turns, "wall_seconds": wall_seconds,
                    "input_tokens": None, "output_tokens": None, "total_tokens": None, "cost_usd": None,
                    "measurement_coverage": {"agent_calls": agent_calls, "usage_reported_agent_calls": 0,
                                             "cost_reported_agent_calls": 0}},
        "notice": "Host-only record includes private state; replay is not model-performance evidence.",
    }
    if simulator_metadata is not None:
        record["user_simulator"] = simulator_metadata
    return record
