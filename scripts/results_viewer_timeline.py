"""Build a viewer transcript from a released trajectory and its public packet projection."""

from __future__ import annotations

import json


def _text(value):
    if isinstance(value, str):
        return value
    if value is None:
        return None
    return json.dumps(value, ensure_ascii=False, indent=2)


def _public_value(value):
    # Limited infrastructure exports may preserve just a digest, or a digest and
    # a surface status. Neither is the original argument or observation value.
    if isinstance(value, dict) and "value_sha256" in value:
        return {k: v for k, v in value.items() if k != "value_sha256"} or None
    return value


def _flag_status(flag):
    if type(flag) is bool:
        return "normal" if flag else "error"
    return "unknown"


def _result_status(result):
    if not isinstance(result, dict):
        return "unknown"
    if "error" in result:
        return "error" if result["error"] else "unknown"
    if "value_sha256" in result:
        return "unknown"
    return "normal"


def _terminal_attempt(trace):
    """An unaccepted proposal is useful evidence, but never a delivered reply."""
    turns = trace.get("model_turns")
    if not turns or trace.get("termination") == "final":
        return None
    turn = turns[-1]
    status = turn.get("status")
    if status not in {"invalid_action", "budget_exhausted"}:
        return None
    output = turn.get("output") or {}
    parts = [p for p in output.get("visible_text_parts", []) if isinstance(p, str) and p.strip()]
    proposals = [
        {"function": call["function"], "arguments": _public_value(call.get("arguments"))}
        for call in output.get("attempted_tool_calls", [])
        if isinstance(call, dict) and isinstance(call.get("function"), str)
    ]
    if proposals:
        parts.append(_text(proposals))
    if not parts:
        return None
    return {"role": "assistant", "kind": "attempt", "deliveryStatus": status,
            "text": "\n\n".join(parts)}


def dialogue(trace, packet=None):
    """Preserve source order; join native call/result pairs using their call IDs.

    The core runtime embeds a result in the call. Other packs emit separate
    events. Chat tool entries reference the inspection record by toolSeq so bulky
    arguments/documents occur once in a task payload.
    """
    restricted = trace.get("domain") == "healthcare" or bool(trace.get("clinical_payloads_withheld"))
    turns = trace.get("model_turns")
    final_recorded = trace.get("termination") == "final" and trace.get("final_response") is not None
    result = dict(prompt=None, context=None, instructions=None, finalAnswer=None,
                  finalRecorded=final_recorded, restricted=restricted,
                  traceStatus=trace.get("ordered_trace_status"), turnsAvailable=isinstance(turns, list),
                  messages=[], tools=[])
    events = [e for e in trace.get("events", []) if e.get("visibility") in (None, "agent")]
    if restricted:
        for event in events:
            if event.get("kind") == "tool_call":
                value = event["payload"]
                result["tools"].append(dict(name=value.get("name"), seq=event["seq"], result=None,
                                            arguments=None, status=_flag_status(value.get("observation_ok"))))
        return result

    evidence = (packet or {}).get("evidence", {})
    initial = evidence.get("initial", {})
    if initial.get("visibility") != "public_at_start":
        initial = {}
    start = trace.get("initial_user_context")
    if isinstance(start, str):
        start = {"user_request": start}
    start = start or {}
    prompt = start.get("user_request") or initial.get("user_request")
    result.update(prompt=prompt, context=start.get("context") or initial.get("context"),
                  instructions=initial.get("policy"),
                  finalAnswer=_text(trace.get("final_response")) if final_recorded else None)
    messages = result["messages"]
    tools = result["tools"]

    def add(role, kind, content, seq=None, ref=None, **extra):
        if content is None:
            return
        msg = {"role": role, "kind": kind, "text": _text(content), **extra}
        if seq is not None:
            msg["seq"] = seq
        if ref and ref in evidence and evidence[ref].get("visibility") in {
            "public_at_start", "agent_visible", "agent_action"
        }:
            msg["evidence"] = ref
        messages.append(msg)

    if prompt:
        add("user", "initial", prompt, ref="initial")
    by_call = {}
    seen_user_event = False
    for e in events:
        k, seq, value = e["kind"], e["seq"], e["payload"]
        ref = f"event-{seq}"
        if k == "message":
            role = value.get("role")
            content = value.get("content")
            if role == "user":
                if seen_user_event or content != prompt:
                    add("user", "user_reply", content, seq, ref)
                seen_user_event = True
            elif role == "assistant" and value.get("delivered") is not False:
                add("assistant", "assistant_message", content, seq, ref)
        elif k == "ask_user" and value.get("delivered") is not False:
            add("assistant", "question", value.get("question"), seq, ref)
            # A native core conversation can record both speakers in one event.
            if value.get("delivered") is True:
                add("user", "user_reply", value.get("reply"), seq, ref+"-reply")
        elif k == "user_message":
            add("user", "user_reply", value.get("content"), seq, ref)
        elif k == "assistant_message":
            add("assistant", "assistant_message", value.get("content"), seq, ref)
        elif k == "environment_message":
            add("system", "environment_message", value.get("content"), seq, ref)
        elif k == "final" and value.get("delivered") is not False:
            add("assistant", "final", value.get("content"), seq, ref)
        elif k == "tool_call":
            name = value["name"]
            tool = dict(name=name, seq=seq, arguments=_public_value(value.get("arguments")),
                        result=None, status="unknown")
            tools.append(tool)
            add("assistant", "tool_call", name, seq, ref, tool=name, toolSeq=seq)
            if "observation" in value:
                observation = value["observation"]
                tool.update(result=_public_value(observation), status=_flag_status(observation.get("ok")))
                add("tool", "tool_result", name, seq, ref+"-result", tool=name, toolSeq=seq)
            else:
                key = (value.get("call_id"), name)
                if key in by_call:
                    raise ValueError("Duplicate released tool-call identifier")
                by_call[key] = tool
        elif k == "tool_result":
            name = value["name"]
            key = (value.get("call_id"), name)
            tool = by_call.pop(key, None)
            if tool is None:
                raise ValueError("Released result has no preceding matching tool call")
            returned = value.get("result")
            tool.update(result=_public_value(returned), status=_result_status(returned))
            add("tool", "tool_result", name, seq, ref, tool=name, toolSeq=tool["seq"])
    attempt = _terminal_attempt(trace)
    if attempt:
        messages.append(attempt)
    if result["finalRecorded"] and not any(m["kind"] == "final" for m in messages):
        add("assistant", "final", result["finalAnswer"])
    return result
