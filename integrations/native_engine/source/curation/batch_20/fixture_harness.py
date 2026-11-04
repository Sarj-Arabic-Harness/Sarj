"""Prepared offline fixture driver. Never a model run or a human approval.

This is deliberately not connected to runtime.catalog. Run after B20 content
review, then adapt its recorder/event contracts to the shared model runner.
"""
from copy import deepcopy
from importlib import import_module
from pathlib import Path

from curation.batch_20.support import read
from runtime.types import ToolError

ROOT = Path(__file__).resolve().parents[2]


def module_for(package, part):
    relative = Path(package).resolve().relative_to(ROOT)
    return import_module(".".join(relative.parts) + "." + part)


def replay(package, *, omit_approval=False, alternative=False):
    package = Path(package)
    task = read(package / "task.json")
    initial = read(package / "db.json")
    state, trace, fired = deepcopy(initial), [], set()
    tools, sim, events = [module_for(package, p) for p in ("tools", "simulator", "events")]
    reference = read(package / "reference.json")
    steps = deepcopy(reference["steps"])
    if alternative:
        # Independent initial source/record reads can be swapped. Opaque
        # operation keys can differ without changing meaning.
        if len(steps) >= 2 and all(s["type"] == "tool_call" for s in steps[:2]):
            steps[0], steps[1] = steps[1], steps[0]
        for s in steps:
            if s["type"] == "tool_call" and "operation_key" in s["arguments"]:
                s["arguments"]["operation_key"] += "-alt"
                for key in ("allocations", "book_ids", "missing_package_ids", "keep_fields", "requirement_codes", "refund_allocations", "draft_ids", "visitor_ids"):
                    if key in s["arguments"]:
                        s["arguments"][key].reverse()
            if s["type"] == "ask_user":
                preview = s["fixture_interpretation"]["preview"]
                for key in ("allocations", "book_ids", "missing_package_ids", "keep_fields", "requirement_codes", "refund_allocations", "draft_ids", "visitor_ids"):
                    if key in preview:
                        preview[key].reverse()
    def emit(actor, kind, payload, visibility="agent"):
        e = {"seq": len(trace)+1, "actor": actor, "kind": kind,
             "payload": deepcopy(payload), "visibility": visibility}
        trace.append(e)
        return e["seq"]
    def hook(when, name, arguments):
        occurred = events.dispatch(when, name, arguments, state, fired)
        for e in occurred:
            emit("environment", "event", {"event_id": e["event_id"], "type": e["type"], "effect": e["effect"]}, "private")
            if "message" in e["effect"]:
                emit("user" if e["type"] == "user_update" else "environment", "user_message" if e["type"] == "user_update" else "environment_message",
                     {"source": "event", "event_id": e["event_id"], "content": e["effect"]["message"]})
            if e["effect"].get("patches"):
                emit("environment", "event_state_snapshot", {"event_id":e["event_id"], "state": state}, "private")
        return occurred
    calls = 0
    final = None
    for step in steps:
        kind = step["type"]
        if kind == "expected_event":
            if step["event_id"] not in fired:
                raise AssertionError("Authored event did not fire")
        elif kind == "ask_user":
            if omit_approval and step["fixture_interpretation"]["intent"] in {r["intent"] for r in read(package / "simulator_rules.json")["rules"] if "approval_scope" in r}:
                continue
            seq = emit("agent", "ask_user", {"question": step["question"]})
            interpretation = step["fixture_interpretation"]
            emit("simulator", "interpretation", {"in_reply_to": seq, "interpretation": interpretation}, "private")
            reply = sim.respond(trace, interpretation)
            if reply["content"] != step["expected_reply"]:
                raise AssertionError("Fixed reply does not match authored reference")
            emit("user", "user_message", reply)
        elif kind == "tool_call":
            calls += 1
            name, args, cid = step["name"], step["arguments"], f"call-{calls}"
            emit("agent", "tool_call", {"call_id": cid, "name": name, "arguments": args})
            event_errors = [e["effect"]["error"] for e in hook("before_tool", name, args) if "error" in e["effect"]]
            if event_errors:
                result = {"error": event_errors[0]}
            else:
                try:
                    result = tools.execute(state, name, args).data
                except ToolError as exc:
                    result = {"error": {"code": exc.code, "message": exc.message, "commit_state": "not_committed"}}
            # Lost acknowledgement: the handler has committed, but the public
            # response is replaced by an authored unknown-commit error.
            definitions=read(package / "events.json")
            lost_ack=any(e['event_id'] not in fired and e['trigger']['hook']=='after_tool' and e['trigger']['tool']==name
                         and 'error' in e['effect'] and all(args.get(k)==v for k,v in e['trigger'].get('arguments_match',{}).items())
                         for e in definitions)
            if 'error' not in result and lost_ack:
                after_errors=[e['effect']['error'] for e in hook('after_tool',name,args) if 'error' in e['effect']]
                if after_errors:result={'error':after_errors[0]}
            if result.get("error", {}).get("code") != step.get("expect_error"):
                raise AssertionError("Unexpected tool outcome: " + str(result))
            emit("tool", "tool_result", {"call_id": cid, "name": name, "result": result})
            emit("environment", "state_snapshot", {"call_id": cid, "state": state}, "private")
            if "error" not in result:
                hook("after_tool", name, args)
        elif kind == "final":
            final = step["content"]
            emit("agent", "final", {"content": final})
        else:
            raise ValueError("Unsupported fixture action")
    record = {"task": task, "initial_state": initial, "final_state": state,
              "trace": trace, "final_answer": final, "termination": {"status": "final"},
              "origin": "authored_software_fixture", "human_review": None,
              "model_calls": 0}
    return record, module_for(package, "checks").evaluate(record)
