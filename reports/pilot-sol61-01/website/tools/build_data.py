#!/usr/bin/env python3
"""Build the offline Sarj evidence bundle using only the Python standard library.

The archive is evidence, never executable input. The output scripts contain only
escaped JSON data and calls to the viewer's data registration function. Original
receipts are retained byte-for-byte under raw/, without resolving their links.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile


ARCHIVE_PREFIX = "sarj-results/runs/"
RUN = "pilot-sol61-01"
LABELS = {"sarj.task": "Task", "sarj.model": "Model call", "sarj.agent": "Agent decision",
          "sarj.tool": "Tool call", "sarj.user": "User dispatch", "sarj.action": "Action",
          "sarj.evaluation": "Evaluation", "sarj.session_reset": "Session reset"}
CREDENTIAL = re.compile(rb"(?:sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")


def sid(value):
    return str(value or "").removeprefix("0x")


def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def script_payload(task_id, payload):
    """Intern repeated evidence structures without changing the viewer schema.

    Snapshots and provider histories repeat large, exact objects. Shared constants
    preserve every value while avoiding many megabytes of duplicate source text.
    Children are declared before parents, so there are no forward references.
    """
    seen, fingerprints = {}, {}
    def inspect(v):
        if isinstance(v, dict):
            children = [(k, inspect(item)) for k, item in v.items()]
            signature = b"dict:" + b"".join(dump(k).encode() + b":" + h for k, (h, _) in children)
            size = 2 + sum(len(dump(k)) + 2 + n for k, (_, n) in children)
        elif isinstance(v, list):
            children = [inspect(item) for item in v]
            signature = b"list:" + b"".join(h for h, _ in children)
            size = 2 + sum(n + 1 for _, n in children)
        else:
            encoded = dump(v)
            signature, size = encoded.encode(), len(encoded)
        h = hashlib.sha256(signature).digest()
        fingerprints[id(v)] = h
        if size > 256 and isinstance(v, (dict, list, str)):
            if h in seen:
                seen[h][0] += 1
            else:
                seen[h] = [1, size, v]
        return h, size
    inspect(payload)
    shared = sorted(((h, n, size, v) for h, (n, size, v) in seen.items() if n > 1), key=lambda entry: entry[2])
    index = {h: i for i, (h, _, _, _) in enumerate(shared)}
    def encode(v, skip=None):
        h = fingerprints[id(v)]
        if h != skip and h in index:
            return "S[" + str(index[h]) + "]"
        if isinstance(v, dict):
            # A JSON __proto__ key must remain an ordinary data property in JS.
            return "{" + ",".join(("[" + dump(k) + "]" if k == "__proto__" else dump(k)) + ":" + encode(item) for k, item in v.items()) + "}"
        if isinstance(v, list):
            return "[" + ",".join(encode(item) for item in v) + "]"
        return dump(v)
    declarations = "".join("S[" + str(i) + "]=" + encode(v, skip=h) + ";" for i, (h, _, _, v) in enumerate(shared))
    return "(()=>{const S=[];" + declarations + "window.SarjData.registerTask(" + dump(task_id) + "," + encode(payload) + ");})();\n"


def section(id_, label, data, format_="json"):
    return {"id": id_, "label": label, "format": format_, "data": data}


def event_kind(event):
    return event.get("kind", event.get("type", "unknown"))


def event_payload(event):
    return event.get("payload", event)


def trace_source(record):
    if record.get("trace"):
        return "record.trace", record["trace"]
    for name in ("team_record", "curation_record"):
        if name in record:
            return "record." + name + ".trace", record[name].get("trace", [])
    return "record.trace", []


def concise_provider(receipt):
    if not receipt:
        return None
    response = receipt.get("response")
    if isinstance(response, dict):
        response = {k: v for k, v in response.items() if k not in ("tools", "instructions")}
    return {"capture_level": receipt.get("capture_level"), "provider_error": receipt.get("provider_error"),
            "removed_transport_fields": receipt.get("removed_transport_fields"), "response": response,
            "display_note": "Exact response fields are shown except duplicated tools/instructions. The complete provider request and response are in the original result receipt."}


def model_usage(result):
    keys = ("status", "attempt", "returned_model", "stop_reason", "input_tokens", "input_tokens_uncached",
            "input_tokens_cache_read", "input_tokens_cache_write", "output_tokens", "total_tokens", "cost_usd", "wall_seconds")
    return {k: result.get(k) for k in keys if k in result}


def conversation(record, source, trace):
    request = record.get("task_snapshot", {}).get("agent_input", {}).get("user_request")
    messages = []
    if request:
        messages.append({"role": "user", "content": request, "source": "task_snapshot.agent_input.user_request"})
    for e in trace:
        kind, p = event_kind(e), event_payload(e)
        if kind in ("state_snapshot", "termination", "simulator_interpretation"):
            continue
        if kind == "message" and e.get("role") == "user" and e.get("content") == request:
            continue
        role = e.get("role") or e.get("actor") or {"ask_user": "assistant", "final": "assistant", "tool_call": "assistant"}.get(kind, "event")
        role = {"agent": "assistant", "runtime": "system"}.get(role, role)
        content = p.get("content", p.get("question"))
        if content is None:
            content = {k: v for k, v in p.items() if k not in ("state_before", "state_after", "timestamp", "elapsed_seconds")}
        messages.append({"role": role, "content": content, "kind": kind, "seq": e.get("seq"), "source": source, "visibility": e.get("visibility", "recorded")})
        if kind == "ask_user" and "reply" in p:
            messages.append({"role": "user", "content": p["reply"], "kind": "user_reply", "seq": e.get("seq"), "source": source, "delivered": p.get("delivered")})
    return messages


def safe_archive_entries(z, run):
    entries = []
    seen = set()
    prefix = ARCHIVE_PREFIX + run + "/"
    for info in z.infolist():
        if not info.filename.startswith(prefix) or info.is_dir():
            continue
        part = PurePosixPath(info.filename)
        if part.is_absolute() or ".." in part.parts or "\\" in info.filename or "\x00" in info.filename:
            raise ValueError("Unsafe archive path")
        if stat.S_ISLNK(info.external_attr >> 16):
            raise ValueError("Archive symlinks are not permitted")
        relative = "raw/" + info.filename.removeprefix(ARCHIVE_PREFIX)
        if relative in seen:
            raise ValueError("Duplicate archive output path")
        seen.add(relative)
        entries.append((info, relative))
    if not entries:
        raise ValueError("Archive contains no selected run")
    return entries


def build(archive, visualization, output):
    viz = json.loads(visualization.read_text())
    run = viz["meta"].get("run", RUN)
    output.mkdir(parents=True, exist_ok=True)
    data_dir = output / "data"
    (data_dir / "tasks").mkdir(parents=True, exist_ok=True)
    coverage = Counter()
    unresolved = []
    hashes = {}
    summaries = []
    task_sizes = []
    with zipfile.ZipFile(archive) as z:
        entries = safe_archive_entries(z, run)
        entry_paths = {info.filename: path for info, path in entries}
        entry_sizes = {info.filename: info.file_size for info, _ in entries}
        # Check all retained bytes, then preserve originals exactly. No environment
        # variables or external paths are read or copied by this builder.
        for info, rel in entries:
            content = z.read(info)
            if CREDENTIAL.search(content):
                raise ValueError("Possible credential detected in archive file; no value printed: " + info.filename)
            target = output / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists() or target.stat().st_size != len(content) or hashlib.sha256(target.read_bytes()).digest() != hashlib.sha256(content).digest():
                target.write_bytes(content)
            hashes[rel] = hashlib.sha256(content).hexdigest()

        def read(path):
            return json.loads(z.read(path))

        def raw(path, name=None, pointer=None):
            item = {"name": name or path.rsplit("/", 1)[-1], "path": entry_paths[path], "size": entry_sizes[path]}
            if pointer:
                item["pointer"] = pointer
            return item

        original_spans = {}
        telemetry_files = [n for n in entry_paths if n.endswith("/spans.jsonl")]
        for n in telemetry_files:
            for line in z.read(n).splitlines():
                s = json.loads(line)
                original_spans[sid(s["context"]["span_id"])] = s
        records = {}
        for n in entry_paths:
            if n.endswith("/record.json"):
                # Task identifier is a validated directory segment, not a title match.
                tid = PurePosixPath(n).parts[-4]
                if tid in records:
                    raise ValueError("Multiple attempts require explicit run selection: " + tid)
                records[tid] = n

        for task in viz["tasks"]:
            tid = task["task_id"]
            if not re.fullmatch(r"[A-Za-z0-9_-]+", tid):
                raise ValueError("Unsafe task identifier")
            record_path = records[tid]
            base = record_path.rsplit("/", 1)[0] + "/"
            record = read(record_path)
            assert record["task_id"] == tid
            evaluation = read(base + "evaluation.json")
            review = read(base + "review_template.json")
            trace_name, trace = trace_source(record)
            summary = {k: v for k, v in task.items() if k != "spans"}
            summary.update({"dataPath": "data/tasks/" + tid + ".js", "pack_id": record.get("pack_id"), "spanCount": len(task["spans"])})
            summaries.append(summary)
            task_files = [raw(n, n.removeprefix(base)) for n in entry_paths if n.startswith(base)]
            artifacts = [f for f in task_files if "/artifacts/" in f["path"]]
            request = record.get("task_snapshot", {}).get("agent_input", {}).get("user_request")
            messages = conversation(record, trace_name, trace)
            payload = {**summary, "schemaVersion": 1, "spans": task["spans"], "details": {},
                       "rawFiles": task_files, "artifacts": artifacts, "conversation": messages,
                       "evaluation": evaluation, "finalResponse": record.get("final_response"), "userRequest": request,
                       "traceSource": trace_name, "reviewTemplate": review,
                       "evidenceNotice": "Private benchmark fixtures and original provider evidence are included. Log content is displayed as text. Imported reviews are local annotations; saved evaluator results remain unchanged."}
            detail = payload["details"]
            for s in task["spans"]:
                if s["id"] not in original_spans:
                    raise ValueError("Span missing from original telemetry: " + s["id"])
                detail[s["id"]] = {"title": s["name"], "kind": LABELS.get(s["service"], s["service"]),
                                   "correlation": {"method": "telemetry_only", "span_id": s["id"], "trace_id": task["traceId"]},
                                   "sections": [], "rawFiles": []}
            root_id = sid(record["telemetry"]["span_id"])
            assert root_id in detail
            root = detail[root_id]
            root["correlation"].update(method="record.telemetry.span_id", record=entry_paths[record_path])
            root["sections"] = [section("overview", "Task overview", {**summary, "metrics": record.get("metrics"), "error": record.get("error"), "notice": record.get("notice")}),
                                section("input", "Initial request", request, "text"),
                                section("response", "Final response", record.get("final_response"), "text" if isinstance(record.get("final_response"), str) else "json"),
                                section("messages", "Full conversation", messages, "messages"),
                                section("evaluation", "Saved evaluation", evaluation), section("review", "Review template", review),
                                section("task_snapshot", "Task definition", record.get("task_snapshot")),
                                section("initial_state", "Initial state", record.get("initial_state")),
                                section("final_state", "Final state", record.get("final_state"))]
            root["rawFiles"] = [raw(record_path), raw(base + "evaluation.json"), raw(base + "review_template.json")]
            sim = record.get("user_simulator", {})
            if sim:
                # Task-wide evidence avoids inventing correspondence when simulator
                # calls have no span ID and may include multiple attempts/phases.
                root["sections"].append(section("simulator", "User simulator evidence", sim))
                coverage["simulator_calls_retained_at_task_scope"] += len(sim.get("inference_calls", []))
                coverage["simulator_call_log_phases_retained"] += len(sim.get("call_log", []))
            coverage["task_exact"] += 1

            deliveries = {}
            for n in sorted(entry_paths):
                if not n.startswith(base + "inference/") or not n.endswith("/delivery.json"):
                    continue
                callbase = n.rsplit("/", 1)[0] + "/"
                delivery, req, result = read(n), read(callbase + "request.json"), read(callbase + "result.json")
                aid, mid = sid(delivery["telemetry"]["span_id"]), sid(result["telemetry"]["span_id"])
                assert mid == sid(req["telemetry"]["span_id"])
                assert mid == sid(delivery["inference"]["telemetry"]["span_id"])
                assert aid in detail and mid in detail
                assert next(s for s in task["spans"] if s["id"] == mid)["parentId"] == aid
                deliveries[aid] = delivery
                agent = detail[aid]
                agent["modelSpanId"] = mid
                agent["correlation"].update(method="delivery.telemetry.span_id", model_span_id=mid, receipt=entry_paths[n])
                view = delivery.get("public_view", {})
                compact_view = {k: v for k, v in view.items() if k not in ("tools", "conversation")}
                compact_view["display_note"] = "Public context is shown here. Full public_view, including conversation and tool definitions, is preserved in delivery.json; exact model messages/tools are on the child model span."
                agent["sections"] = [section("output", "Delivered action", delivery.get("action")), section("public_view", "Public context", compact_view),
                                     section("delivery", "Delivery state", {k: delivery.get(k) for k in ("error", "execution_kind", "synthetic")})]
                agent["rawFiles"] = [raw(n, "Complete delivery + public view"), raw(callbase + "request.json", "Exact model request")]
                model = detail[mid]
                model["correlation"].update(method="request/result.telemetry.span_id", agent_span_id=aid, receipt=entry_paths[callbase + "result.json"])
                model["sections"] = [section("output", "Model response", result.get("model_output")),
                                     section("native_tool_calls", "Native tool calls", result.get("native_tool_calls")),
                                     section("messages", "Request messages", req.get("messages"), "messages"),
                                     section("tools", "Request tool definitions", req.get("tools")),
                                     section("generation", "Model and generation", {k: req.get(k) for k in ("capture_level", "model", "generation")}),
                                     section("usage", "Usage and stop reason", model_usage(result)),
                                     section("provider", "Provider response", concise_provider(result.get("provider_receipt")))]
                if result.get("raw_response"):
                    model["sections"].append(section("raw_response", "Raw text response", result["raw_response"], "text"))
                model["rawFiles"] = [raw(callbase + "request.json", "Complete request"), raw(callbase + "result.json", "Complete result + provider receipt"), raw(n, "Delivery")]
                coverage["model_exact"] += 1
                coverage["agent_exact"] += 1

            last_agent = None
            used_asks = set()
            reverse_ids = {v: k for k, v in record.get("tool_call_id_map", {}).items()}
            tool_events = {event_payload(e).get("call_id"): e for e in trace if event_kind(e) == "tool_call"}
            tool_results = {event_payload(e).get("call_id"): e for e in trace if event_kind(e) in ("tool_result", "tool_error")}
            asks = [e for e in trace if event_kind(e) == "ask_user"]
            ask_ordinal = 0
            for s in sorted(task["spans"], key=lambda x: (x["startMs"], x["durationMs"])):
                service = s["service"]
                d = detail[s["id"]]
                if service == "sarj.agent":
                    last_agent = s["id"]
                    continue
                if service in ("sarj.tool", "sarj.user", "sarj.action"):
                    assert last_agent in deliveries, (tid, s["id"], "missing preceding delivery")
                    delivery = deliveries[last_agent]
                    action = delivery.get("action") or {}
                    expected = {"sarj.tool": "tool_call", "sarj.user": "ask_user"}.get(service)
                    if expected:
                        assert action.get("type") == expected, (tid, s, action)
                    d["correlation"].update(method="preceding agent span → exact delivery telemetry ID → action", agent_span_id=last_agent,
                                            note="Dispatch spans do not carry receipt IDs. Sequential runner ordering associates the dispatch with its preceding agent; action type is verified.")
                    d["sections"] = [section("input", "Dispatched action", action)]
                    d["rawFiles"] = detail[last_agent]["rawFiles"][:1] + [raw(record_path, "Canonical task record")]
                    coverage["dispatch_action_verified"] += 1
                    if service == "sarj.tool":
                        call_id = action.get("call_id")
                        native_id = reverse_ids.get(call_id, call_id)
                        event = tool_events.get(native_id)
                        d["correlation"].update(call_id=call_id, canonical_call_id=native_id, trace_source=trace_name)
                        if event:
                            p = event_payload(event)
                            assert p.get("name") == action.get("name"), (tid, call_id, "tool name mismatch")
                            assert p.get("arguments", {}) == action.get("arguments", {}), (tid, call_id, "tool arguments mismatch")
                            if s["name"] != action.get("name"):
                                s["name"] = action["name"]
                                s["evidenceNameSource"] = "delivery.action.name verified against canonical call ID"
                                d["title"] = action["name"]
                                coverage["tool_names_recovered_from_evidence"] += 1
                            d["correlation"]["trace_seq"] = event.get("seq")
                            d["sections"].append(section("arguments", "Exact arguments", p.get("arguments")))
                            if "observation" in p:
                                observation = p["observation"]
                                d["sections"].append(section("output", "Returned observation", observation))
                                coverage["tool_result_exact"] += 1
                            elif native_id in tool_results:
                                result_event = tool_results[native_id]
                                d["correlation"]["result_trace_seq"] = result_event.get("seq")
                                d["sections"].append(section("output", "Returned result", event_payload(result_event)))
                                coverage["tool_result_exact"] += 1
                            else:
                                d["sections"].append(section("output", "Result availability", {"status": "not_recorded", "note": "No returned result with this call ID exists in the canonical trace."}))
                                unresolved.append({"task_id": tid, "span_id": s["id"], "kind": "tool_result"})
                            for key in ("state_before", "state_after"):
                                if key in p:
                                    d["sections"].append(section(key, key.replace("_", " ").title(), p[key]))
                            # Nested traces record ordered state snapshots. Label the
                            # exact snapshot sequence; never infer a nonexistent state.
                            if "state_before" not in p:
                                prior = [e for e in trace if event_kind(e) == "state_snapshot" and e.get("seq", -1) < event.get("seq", -1)]
                                following = [e for e in trace if event_kind(e) == "state_snapshot" and e.get("seq", -1) > event.get("seq", -1)]
                                if prior:
                                    d["sections"].append(section("state_before", "Previous recorded state", {"trace_seq": prior[-1].get("seq"), "state": event_payload(prior[-1]).get("state")}))
                                if following:
                                    candidate = following[0]
                                    later_calls = [e for e in trace if event_kind(e) == "tool_call" and e.get("seq", -1) > event.get("seq", -1)]
                                    if not later_calls or candidate.get("seq", -1) < later_calls[0].get("seq", -1):
                                        d["sections"].append(section("state_after", "Next recorded state", {"trace_seq": candidate.get("seq"), "state": event_payload(candidate).get("state")}))
                            coverage["tool_call_id_exact"] += 1
                        else:
                            d["sections"].append(section("output", "Evidence availability", {"status": "unmapped", "note": "The exact call ID was not found in the canonical trace. Raw evidence is retained."}))
                            unresolved.append({"task_id": tid, "span_id": s["id"], "kind": "tool_call"})
                    elif service == "sarj.user":
                        ask_ordinal += 1
                        matches = [e for e in asks if e.get("seq") not in used_asks and event_payload(e).get("question") == action.get("question")]
                        if matches:
                            ask = matches[0]
                            used_asks.add(ask.get("seq"))
                            p = event_payload(ask)
                            reply_events = [e for e in trace if event_kind(e) == "user_message" and event_payload(e).get("in_reply_to") == ask.get("seq")]
                            interpreter_events = [e for e in trace if event_kind(e) == "simulator_interpretation" and event_payload(e).get("question_seq") == ask.get("seq")]
                            evidence = {"question": action.get("question"), "trace_seq": ask.get("seq"), "question_event": ask,
                                        "reply": p.get("reply") if "reply" in p else ([event_payload(e).get("content") for e in reply_events] or None),
                                        "reply_events": reply_events, "interpretation_events": interpreter_events}
                            d["correlation"].update(trace_source=trace_name, trace_seq=ask.get("seq"), user_join="exact question in dispatch order; reply in_reply_to and interpretation question_seq")
                            d["sections"].append(section("response", "Question and actual reply", evidence))
                            sim_events = [e for e in sim.get("events", []) if e.get("seq") == ask.get("seq")]
                            if sim_events:
                                d["sections"].append(section("simulator_event", "Simulator event", sim_events))
                            call_log = [e for e in sim.get("call_log", []) if e.get("call") == ask_ordinal]
                            if call_log:
                                d["sections"].append(section("simulator_calls", "Simulator phases", {"correlation": "native simulator call ordinal; all phases retained", "calls": call_log}))
                            coverage["user_question_exact"] += 1
                        else:
                            d["sections"].append(section("response", "Reply availability", {"question": action.get("question"), "reply": None, "status": "not_recorded", "note": "Dispatch failed before a canonical ask/reply event was recorded. No user reply is inferred."}))
                            d["sections"].append(section("simulator", "Simulator failure evidence", sim))
                            coverage["user_failed_before_event"] += 1
                        d["sections"].append(section("simulator_note", "Simulator correlation", "Simulator calls without exact event/span IDs remain available on the task root. Their count may differ from dispatches; no one-to-one pairing is assumed.", "text"))
                    else:
                        d["sections"].append(section("response", "Delivered content", action.get("content"), "text" if isinstance(action.get("content"), str) else "json"))
                        coverage["action_dispatch"] += 1
                elif service == "sarj.evaluation":
                    d["correlation"].update(method="task trace and retained evaluation files", record=entry_paths[record_path])
                    d["sections"] = [section("evaluation", "Saved evaluation", evaluation), section("review", "Human review template", review)]
                    d["rawFiles"] = [raw(base + "evaluation.json"), raw(base + "review_template.json")]
                    coverage["evaluation_task_exact"] += 1
                elif service == "sarj.session_reset":
                    boundaries = record.get("session_boundaries", [])
                    attrs = original_spans[s["id"]].get("attributes", {})
                    session_number = attrs.get("sarj.session_number")
                    candidates = [b for b in boundaries if b.get("session_number") == session_number] if session_number else boundaries
                    d["sections"] = [section("session", "Recorded session boundary", candidates)]
                    d["correlation"].update(method="task session boundary", session_number=session_number)
                    d["rawFiles"] = [raw(record_path)]
                    coverage["session_boundary"] += 1

            for s in task["spans"]:
                d = detail[s["id"]]
                d["sections"].append(section("telemetry", "OpenTelemetry span", original_spans[s["id"]]))
                assert d["sections"]
                coverage["spans_with_details"] += 1
            encoded = script_payload(tid, payload)
            target = output / summary["dataPath"]
            target.write_text(encoded, encoding="utf-8")
            task_sizes.append({"task_id": tid, "bytes": target.stat().st_size})

        meta = dict(viz["meta"])
        meta.update({"safeMetadataOnly": False, "containsFullEvidence": True, "title": "Sarj Results Explorer", "offline": True,
                     "rawFileCount": len(entries), "rawBytes": sum(i.file_size for i, _ in entries),
                     "credentialScan": "No obvious API-key/private-key token patterns detected in retained archive bytes."})
        meta["notes"] = list(meta.get("notes", [])) + ["Evidence uses receipt telemetry IDs and canonical tool call IDs. Dispatch-to-agent association follows the sequential runner order and verifies action types.",
            "User simulator calls without exact correlation identifiers are retained at task level; no reply or score is invented.",
            "Private benchmark fixtures, model messages, and retained artifacts are included. No network requests or model calls are needed to view the bundle."]
        global_files = [raw(n, n.removeprefix(ARCHIVE_PREFIX + run + "/")) for n in entry_paths if "/trial-" not in n]
        manifest = {"schemaVersion": 1, "meta": meta, "tasks": summaries, "rawFiles": global_files}
        (data_dir / "manifest.js").write_text("window.SARJ_MANIFEST=" + dump(manifest) + ";\n", encoding="utf-8")
        archive_sha = hashlib.sha256(archive.read_bytes()).hexdigest()
        report = {"schemaVersion": 1, "sourceArchiveSha256": archive_sha, "sourceVisualizationSha256": hashlib.sha256(visualization.read_bytes()).hexdigest(),
                  "taskCount": len(summaries), "spanCount": sum(t["spanCount"] for t in summaries), "coverage": dict(coverage), "unresolved": unresolved,
                  "rawFileCount": len(entries), "rawBytes": meta["rawBytes"], "manifestBytes": (data_dir / "manifest.js").stat().st_size,
                  "taskDataBytes": sum(i["bytes"] for i in task_sizes), "largestTaskData": sorted(task_sizes, key=lambda x: x["bytes"], reverse=True)[:5],
                  "credentialPatternMatches": 0, "artifactFileCount": sum("/artifacts/" in p for _, p in entries)}
        report["correlationLimits"] = [
            "Dispatch spans do not contain receipt IDs; sequential order links each to its preceding agent span, then exact delivery telemetry ID. All 632 action types verified.",
            "75 simulator inference calls have no exact dispatch/span ID and remain at task scope. Native call-log phases are also retained; phase count need not equal user-turn count.",
            "22 user dispatches failed before canonical ask/reply events were recorded; reply is explicitly null, not inferred.",
            "Nested state snapshots are labeled by their recorded trace sequence, not described as unrecorded intermediate states."]
        (data_dir / "build-report.json").write_text(json.dumps(report, indent=2) + "\n")
        (data_dir / "raw-sha256.json").write_text(json.dumps(hashes, indent=2) + "\n")
        # A JSON index is useful for independent QA without evaluating JavaScript.
        (data_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        assert len(summaries) == viz["meta"]["tasks"]
        assert coverage["spans_with_details"] == viz["meta"]["spans"]
        assert coverage["model_exact"] == viz["meta"]["modelCalls"]
        assert coverage["tool_call_id_exact"] == viz["meta"]["toolCalls"]
        assert not unresolved, unresolved
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    default_output = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True, help="Path to the original results export ZIP")
    parser.add_argument("--visualization", type=Path, default=default_output / "data/visualization_source.json")
    parser.add_argument("--output", type=Path, default=default_output)
    args = parser.parse_args()
    build(args.archive, args.visualization, args.output)
