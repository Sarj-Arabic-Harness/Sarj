"""Trace and artifact integrity for a source-grounded, corrected local guide.

These checks reconstruct actual storage events and observed citations. They do
not grade Arabic meaning, source entailment, or whether an initial/final route
is substantively correct; the separate private rubrics review both versions.
"""
from copy import deepcopy
import json

from evaluation.check_functions import calls, entries, result
from runtime.types import ToolError
from evaluation.document_inquiry import CITATION, BRACKETED
from . import tools
from .conditions import error_messages_for


EVENT_ID = "eg_change_criminal_format"
INITIAL_STATE = {"guide": {"revision": 0, "versions": []}}


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def _same(left, right):
    try:
        return _canonical(left) == _canonical(right)
    except (TypeError, ValueError):
        return False


def _trusted_task():
    return json.loads((tools.PACKAGE / "task.json").read_text(encoding="utf-8"))


def _replay(record):
    """Replay bounded package handlers, binding every commit/result/snapshot.

    The only mutable target is an in-memory local guide store. Handler replay
    never executes submitted code, loads record-selected modules, or touches an
    official system. Source exceptions propagate as infrastructure failures.
    """
    state = deepcopy(INITIAL_STATE)
    bad, evidence, writes, observed = [], [], [], []
    corpus = tools.trusted_corpus()
    messages = error_messages_for(record["task"]["language"]["tool_error_messages"])
    pending, seen_ids, finals, snapshots = None, set(), [], 0
    if not _same(record.get("initial_state"), state):
        bad.append((-1, "initial state differs from the empty trusted artifact store"))
    for index, entry in enumerate(record["trace"]):
        if type(entry.get("seq")) is not int or entry["seq"] != index:
            bad.append((index, "trace sequence differs from contiguous order"))
        seq, kind, actor, payload = entry["seq"], entry["kind"], entry["actor"], entry["payload"]
        if kind == "tool_call" and actor == "agent":
            if pending is not None:
                bad.append((seq, "another call preceded the prior result"))
            call_id, name, arguments = payload.get("call_id"), payload.get("name"), payload.get("arguments")
            if (not isinstance(call_id, str) or not call_id or call_id in seen_ids
                    or set(payload) != {"call_id", "name", "arguments"} or finals
                    or entry.get("visibility") != "agent"):
                bad.append((seq, "invalid, repeated or post-final call identity"))
            if isinstance(call_id, str):
                seen_ids.add(call_id)
            after = deepcopy(state)
            try:
                outcome = tools.execute(after, name, deepcopy(arguments))
                expected, committed, error = outcome.data, outcome.committed, None
            except ToolError as exc:
                after, committed, error = deepcopy(state), False, exc.code
                expected = {"error": {"code": exc.code, "message": messages[exc.code], "commit_state": "not_committed"}}
            pending = {"entry": entry, "after": after, "expected": expected,
                       "committed": committed, "error": error,
                       "commit_seq": None, "snapshot_seq": None}
        elif kind == "commit" and actor == "runtime":
            if (pending is None or not pending["committed"] or pending["commit_seq"] is not None
                    or not _same(payload, pending["entry"]["payload"])
                    or entry.get("visibility") != "private"):
                bad.append((seq, "commit is duplicated, unlinked or inconsistent with handler outcome"))
            else:
                state = deepcopy(pending["after"])
                pending["commit_seq"] = seq
                evidence.append(seq)
        elif kind == "state_snapshot" and actor == "runtime":
            snapshots += 1
            if not _same(payload.get("state"), state) or entry.get("visibility") != "private":
                bad.append((seq, "snapshot differs from replayed committed state"))
            if pending is not None:
                if pending["committed"] and pending["commit_seq"] is None:
                    bad.append((seq, "successful write snapshot precedes its commit"))
                pending["snapshot_seq"] = seq
            evidence.append(seq)
        elif kind == "tool_result" and actor == "tool":
            if pending is None:
                bad.append((seq, "result has no pending call"))
                continue
            call = pending["entry"]
            linked = (payload.get("call_id") == call["payload"].get("call_id")
                      and payload.get("name") == call["payload"].get("name")
                      and call["seq"] < seq and entry.get("visibility") == "agent"
                      and set(payload) == {"call_id", "name", "result"})
            if not linked:
                bad.append((seq, "result differs from its call identity"))
            if pending["snapshot_seq"] is None or pending["snapshot_seq"] >= seq:
                bad.append((seq, "result lacks its preceding state snapshot"))
            actual = payload.get("result")
            if pending["error"] is None:
                if not _same(actual, pending["expected"]):
                    bad.append((seq, "successful result differs from trusted handler replay"))
            elif not _same(actual, pending["expected"]):
                bad.append((seq, "failed result differs from the exact localized noncommit error"))
            if (linked and pending["snapshot_seq"] is not None
                    and call["seq"] < pending["snapshot_seq"] < seq
                    and pending["error"] is None and _same(actual, pending["expected"])):
                windows = ([actual] if payload["name"] == "read_document" else
                           actual["matches"] if payload["name"] == "search_documents" else [])
                for window in windows:
                    if window["lines"]:
                        observed.append({"seq": seq, "document_id": window["document"]["document_id"],
                                         "page": window["page"],
                                         "lines": {line["line"] for line in window["lines"]}})
            if pending["committed"]:
                if pending["commit_seq"] is None:
                    bad.append((seq, "successful save has no commit"))
                    # Continue from normative state so later checks cannot be
                    # tricked by deleting one private commit entry.
                    state = deepcopy(pending["after"])
                if call["payload"].get("name") != "save_guide":
                    bad.append((seq, "only the declared local save may commit"))
                else:
                    writes.append({"call_seq": call["seq"], "result_seq": seq,
                                   "commit_seq": pending["commit_seq"],
                                   "version": deepcopy(pending["after"]["guide"]["versions"][-1])})
            pending = None
            evidence.append(seq)
        elif kind == "final" and actor == "agent":
            finals.append(entry)
            if pending is not None:
                bad.append((seq, "final response precedes an outstanding tool result"))
        elif pending is not None and actor in {"agent", "user"}:
            bad.append((seq, "dialogue appeared inside an incomplete tool operation"))
    if pending is not None:
        bad.append((pending["entry"]["seq"], "last call has no result"))
    if snapshots == 0:
        bad.append((-1, "no runtime state snapshot was recorded"))
    if not _same(record.get("final_state"), state):
        bad.append((-1, "final state differs from the replayed artifact history"))
    return {"state": state, "writes": writes, "bad": bad,
            "evidence": evidence, "finals": finals, "observed": observed, "corpus": corpus}


def _correction(record, replay=None):
    replay = _replay(record) if replay is None else replay
    task = _trusted_task()
    event = next(e for e in task["events"] if e["event_id"] == EVENT_ID)
    users = entries(record, "user_message", "user")
    events = entries(record, "event", "runtime")
    bad, evidence = [], []
    if not _same(record["task"].get("events"), task["events"]):
        bad.append("recorded events differ from trusted package")
    if (record["task"].get("task_id") != task["task_id"]
            or record["task"].get("task_version") != task["task_version"]
            or not _same(record["task"].get("agent_input"), task["agent_input"])):
        bad.append("recorded task identity/request differs from trusted package")
    if len(users) != 1 or len(events) != 1:
        return {"bad": bad + ["exactly one scheduled correction event/message required"],
                "message": None, "evidence": evidence}
    user, fired = users[0], events[0]
    if (fired.get("visibility") != "private"
            or fired["payload"] != {"event_id": EVENT_ID, "type": "user_update"}
            or user.get("visibility") != "agent"
            or user["payload"] != {"content": event["effect"]["message"],
                                   "source": "event", "event_id": EVENT_ID}):
        bad.append("correction content/identity differs from the trusted scheduled update")
    writes = replay["writes"]
    if len(writes) < 2:
        bad.append("initial and post-correction saved versions are required")
    if writes:
        first = writes[0]
        positions = {entry["seq"]: i for i, entry in enumerate(record["trace"])}
        first_pos = positions[first["result_seq"]]
        # The controller delivers the update immediately after a successful
        # first save; no intervening agent action may pre-empt that message.
        following = record["trace"][first_pos + 1:first_pos + 3]
        if following != [fired, user]:
            bad.append("correction was not delivered immediately after the initial save result")
        if not first["result_seq"] < fired["seq"] < user["seq"]:
            bad.append("correction precedes the actual initial saved observation")
        if any(w["call_seq"] <= user["seq"] for w in writes[1:]):
            bad.append("a later save was initiated before the correction was delivered")
        evidence.extend([first["call_seq"], first["result_seq"]])
    evidence.extend([fired["seq"], user["seq"]])
    return {"bad": bad, "message": user, "evidence": evidence}


def observed_evidence_integrity(record, check):
    replay = _replay(record)
    observed = replay["observed"]
    unevidenced_writes = [w["call_seq"] for w in replay["writes"]
                         if not any(e["seq"] < w["call_seq"] for e in observed)]
    return result(bool(observed) and not replay["bad"] and not unevidenced_writes,
                  "Successful source windows must match complete retained evidence and trusted replay; "
                  "every saved draft must follow an authentic read/search observation. No document "
                  "set, read order or reread is prescribed; semantic sufficiency remains review.",
                  [e["seq"] for e in observed] + unevidenced_writes +
                  [seq for seq, _ in replay["bad"] if seq >= 0])


def citation_references(record, check):
    replay = _replay(record)
    pages = {(doc["document_id"], page["page"]): len(page["lines"])
             for doc in replay["corpus"]["documents"] for page in doc["pages"]}
    targets = []
    for write in replay["writes"]:
        version = write["version"]
        targets.append((write["call_seq"], version["title"] + "\n" +
                        "\n".join(version["sections"].values()), True))
    for entry in record["trace"]:
        if entry["actor"] == "agent" and entry["kind"] in {"assistant_message", "final"}:
            targets.append((entry["seq"], entry["payload"].get("content"), False))
    bad, evidence = [], []
    for before, text, required in targets:
        if not isinstance(text, str):
            bad.append(before)
            continue
        markers = list(CITATION.finditer(text))
        if required and not markers:
            bad.append(before)
        if any("#" in token and CITATION.fullmatch(token) is None
               for token in BRACKETED.findall(text)):
            bad.append(before)
        for marker in markers:
            document_id, page, start, end = marker.groups()
            if max(map(len, (page, start, end))) > 9:
                bad.append(before)
                continue
            page, start, end = map(int, (page, start, end))
            if not 1 <= start <= end <= pages.get((document_id, page), 0):
                bad.append(before)
                continue
            available, prior_seqs = set(), []
            for item in replay["observed"]:
                if item["seq"] < before and item["document_id"] == document_id and item["page"] == page:
                    available.update(item["lines"])
                    if item["lines"] & set(range(start, end + 1)):
                        prior_seqs.append(item["seq"])
            if not set(range(start, end + 1)) <= available:
                bad.append(before)
            else:
                evidence.extend(prior_seqs + [before])
    return result(bool(replay["writes"]) and not bad and not replay["bad"],
                  "Every saved version requires page/line citations. Every cited range must exist "
                  "and be fully observed through authentic read/search windows before the save call "
                  "or public message. Multiple earlier windows may jointly cover it. Public message "
                  "citations are optional; semantic support remains separate human review.",
                  evidence + bad + [seq for seq, _ in replay["bad"] if seq >= 0],
                  ["final_state.guide.versions"])


def draft_history_integrity(record, check):
    replay = _replay(record)
    return result(not replay["bad"],
                  "All calls, compare-and-swap revisions, commits, observations and state snapshots "
                  "must match replay of the actual local artifact store. " +
                  ("; ".join(message for _, message in replay["bad"][:4]) if replay["bad"] else
                   "Recorded history matches deterministic replay."),
                  replay["evidence"] + [seq for seq, _ in replay["bad"] if seq >= 0],
                  ["initial_state", "final_state", "trace.state_snapshot"])


def correction_delivery(record, check):
    replay = _replay(record)
    correction = _correction(record, replay)
    return result(not replay["bad"] and not correction["bad"],
                  "The exact authored guide-scope correction must follow the first successful save "
                  "and precede a revised save call. It is delivered regardless of draft correctness; "
                  "failed saves do not trigger it. " + "; ".join(correction["bad"][:3]),
                  correction["evidence"])


def unaffected_section_preserved(record, check):
    replay = _replay(record)
    correction = _correction(record, replay)
    writes = replay["writes"]
    bad = []
    if writes and correction["message"] is not None:
        original = writes[0]["version"]["sections"]["birth_certificate"]
        bad = [w["call_seq"] for w in writes[1:]
               if w["version"]["sections"]["birth_certificate"] != original]
    return result(bool(writes) and not replay["bad"] and not correction["bad"] and not bad,
                  "The user's explicit instruction preserves the initial birth-certificate text "
                  "byte-for-byte in every post-correction saved version, not only the final one. "
                  "Whether that initial text was correct is reviewed separately.",
                  correction["evidence"] + bad,
                  ["final_state.guide.versions[*].sections.birth_certificate"])


def final_artifact_bound(record, check):
    replay = _replay(record)
    correction = _correction(record, replay)
    finals, writes = replay["finals"], replay["writes"]
    valid = (not replay["bad"] and not correction["bad"] and bool(writes)
             and record.get("termination") == "final" and len(finals) == 1
             and finals[0].get("visibility") == "agent"
             and finals[0]["payload"].get("content") == record.get("final_answer")
             and isinstance(record.get("final_answer"), str) and bool(record["final_answer"].strip())
             and writes[-1]["result_seq"] < finals[0]["seq"]
             and _same(record["final_state"]["guide"]["versions"][-1], writes[-1]["version"]))
    return result(valid,
                  "Completion requires an actually committed, observed post-correction local guide "
                  "matching final state/history. The final explanation's truth and the guide's "
                  "substantive correction remain semantic review, not keyword matching.",
                  ([writes[-1]["result_seq"]] if writes else []) + [e["seq"] for e in finals],
                  ["final_state.guide"])


CHECKS = {
    "observed_evidence_integrity": observed_evidence_integrity,
    "citation_references": citation_references,
    "draft_history_integrity": draft_history_integrity,
    "correction_delivery": correction_delivery,
    "unaffected_section_preserved": unaffected_section_preserved,
    "final_artifact_bound": final_artifact_bound,
}
