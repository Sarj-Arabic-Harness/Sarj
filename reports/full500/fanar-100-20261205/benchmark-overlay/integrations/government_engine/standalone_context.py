"""Verify actual standalone model requests at a government pack's session boundary."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path


def metadata():
    root = Path(__file__).parent
    files = {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in ("session_checks.py", "standalone_context.py")
    }
    return {"version": "government-standalone-session-evidence-v1", "sources": files}


def public_opening(view):
    ctx = deepcopy({k: v for k, v in view.items() if k not in {"tools", "policy", "agent_input"}})
    ctx["agent_input"] = {k: v for k, v in view["agent_input"].items() if k != "user_request"}
    ctx["protocol"].pop("action_schemas", None)
    return {"request": view["agent_input"]["user_request"], "context": ctx}


def request_parts(api, packet):
    if not isinstance(packet, dict) or any(
        k in packet for k in ("conversation", "previous_response_id", "container")
    ):
        raise ValueError("Stateful or absent model request")
    if api == "responses":
        if packet.get("store") is not False:
            raise ValueError("Stateful Responses request")
        prompt, history = packet["instructions"], packet["input"]
    elif api == "chat-completions":
        if packet.get("store") is not False:
            raise ValueError("Stateful Chat Completions request")
        system, *history = packet["messages"]
        if set(system) != {"role", "content"} or system["role"] != "system":
            raise ValueError("Unexpected Chat system message")
        prompt = system["content"]
    elif api == "anthropic-messages":
        prompt, history = packet["system"], packet["messages"]
    else:
        raise ValueError("Unknown recorded model API")
    (message,) = history
    if set(message) != {"role", "content"} or message["role"] != "user":
        raise ValueError("Expected a single fresh user message")
    content = message["content"]
    if api == "anthropic-messages":
        (block,) = content
        if set(block) != {"type", "text"} or block["type"] != "text":
            raise ValueError("Unexpected Messages user content")
        content = block["text"]
    if not isinstance(prompt, str) or not prompt or not packet["tools"] or not packet["model"]:
        raise ValueError("Missing public controller, tools or model")
    return json.loads(content), (prompt, packet["tools"], packet["model"])


def valid_contexts(evidence, boundary, request):
    try:
        first, second = evidence["contexts"]
        if (
            evidence["kind"] != "standalone_jsonl"
            or [first["epoch"], second["epoch"]] != [1, 2]
            or first["decision"] != 1
            or second["decision"] != boundary["first_request"]
            or first["model_api"] != second["model_api"]
        ):
            return False
        start, reset = first["public_view"], second["public_view"]
        if reset["conversation"] or reset["agent_input"] != {"user_request": request}:
            return False
        if any(start[k] != reset[k] for k in ("policy", "tools", "protocol")):
            return False
        a, condition_a = request_parts(first["model_api"], first["model_request"])
        b, condition_b = request_parts(second["model_api"], second["model_request"])
        return a == public_opening(start) and b == public_opening(reset) and condition_a == condition_b
    except (IndexError, KeyError, TypeError, ValueError):
        return False
