"""Replay receipts through HTTP, the installed JSONL harness, and fresh native education environments on CPU."""
from contextlib import closing, contextmanager
from copy import deepcopy
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread

from run_corrected import HARNESS, HERE, PYTHON, RESEARCH, SMOKE, config, dispatch_error, pin_installed_wheel
import cluster
from runtime.packs import PackRegistry
from runtime.standalone import StandaloneAgent
from integrations.full500_core.pack import register, PACK_ID
from scripts.full500 import configure_environment
from inspect_ai.model import ModelOutput

MODEL = cluster.DEPLOY["fanar"]["model"]


class UserTransport:
    """Deterministic provider for the benchmark's real conversational simulator."""
    def __init__(self, approve):
        self.approve = approve
        self.closed = False

    def close(self):
        self.closed = True

    def generate_tools(self, messages, tools, timeout):
        assert not self.closed
        if messages[-1].role == "tool":
            reply = "أوافق على نشر المسودة المعروضة." if self.approve else "لا أوافق على النشر."
            return ModelOutput.from_content("engineering/user", reply)
        decision = "approve_current_proposal" if self.approve else "decline_current_proposal"
        return ModelOutput.for_tool_call("engineering/user", decision, {}, tool_call_id="cpu-decision", content="")


def native(name, arguments, cid):
    return {"type": "function_call", "name": name, "arguments": json.dumps(arguments, ensure_ascii=False), "call_id": cid}


def message(text):
    return {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": text}]}


@contextmanager
def http_fixture(responder):
    requests, errors = [], []

    class Http(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            try:
                req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                assert self.path == "/v1/responses"
                requests.append(req)
                assert req["model"] == MODEL and req["tool_choice"] == "auto" and not req["parallel_tool_calls"]
                assert all(t["strict"] is False for t in req["tools"]) and "structural_tag" in req["structured_outputs"]
                reply = {"status": "completed", "model": MODEL, "output": [responder(req)]}
                data = json.dumps(reply, ensure_ascii=False).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except Exception as err:
                errors.append(repr(err))
                self.send_error(500)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Http)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/v1/responses", requests
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
        assert not errors, errors


def reference_actions(pack, task):
    with closing(pack.reference(task)) as reference:
        record = pack.run(task, reference)
    assert record["termination"] == "final"
    actions = []
    for e in record["trace"]:
        if e["type"] == "tool_call":
            actions.append((e["name"], e["arguments"]))
        elif e["type"] == "ask_user":
            actions.append(("sarj_ask_user", {k: e[k] for k in ("question", "proposal") if e.get(k) is not None}))
        elif e["type"] == "final":
            actions.append(("sarj_final", {"content": e["content"]}))
    assert any(tool == "sarj_ask_user" and "proposal" in args for tool, args in actions)
    return actions


def actual_text(task_id):
    marker, = (HERE.parent / "cluster-results").glob(f"gpu-[01]/*/*/{task_id}/*/*/complete.json")
    events = [json.loads(line) for f in marker.parent.glob("harness-epoch*.jsonl") for line in f.read_text().splitlines()]
    raw = next(e["payload"] for e in reversed(events) if e["event"] == "model_response")
    item, = [x for x in raw["output"] if x["type"] == "message"]
    assert "<tool_call>" in item["content"][0]["text"]
    return item


def exercise(pack, task, positive, mode):
    seq = deepcopy(positive)
    if mode == "wrong_proposal":
        for tool, args in seq:
            if tool == "sarj_ask_user" and "proposal" in args:
                args["proposal"]["content_sha256"] = "f" * 64
    elif mode == "malformed":
        # Reinsert the actual visible model response at the proposal turn. No punctuation repair.
        idx = next(i for i, (tool, args) in enumerate(seq) if tool == "sarj_ask_user" and "proposal" in args)
        seq = seq[:idx] + [(None, actual_text(task["task_id"]))]
    outputs = [native(name, args, f"fixture-call-{i}") if name else args for i, (name, args) in enumerate(seq)]
    with http_fixture(lambda req: outputs.pop(0)) as (endpoint, requests), TemporaryDirectory() as tmp:
        w = next(w for w in cluster.STUDY["workers"] if w["model"] == "fanar" and task["task_id"] in w["cases"])
        spec = config(w, PACK_ID, endpoint)["agent"]
        with closing(StandaloneAgent(spec, cwd=cluster.ROOT, folder=Path(tmp))) as agent:
            record = pack.run(task, agent)
        grade = pack.grade(task, record)
        assert dispatch_error({"agent": agent.metadata()}) == (mode == "malformed")
        trace = record["trace"]
        qs = [e for e in trace if e["type"] == "ask_user" and e.get("delivered") and e.get("proposal")]
        decisions = [e["approved"] for e in record["user_simulator"]["events"] if e.get("proposal")]
        saved = [e for e in trace if e["type"] == "tool_call" and e["name"] == "publish_education_artifact" and e["committed"]]
        qid = next(f"fixture-call-{i}" for i, (name, args) in enumerate(positive) if name == "sarj_ask_user" and "proposal" in args)
        receipt = any(i.get("type") == "function_call_output" and i.get("call_id") == qid and
                      any(q["reply"] in i["output"] for q in qs)
                      for p in requests for i in p["input"])
        grade_outcome = grade.get("task_success")
        if mode == "positive":
            assert len(qs) == len(saved) == 1 and qs[0]["seq"] < saved[0]["seq"] and receipt
            assert decisions == [True] and record["termination"] == "final", (task["task_id"], pack.user_settings["mode"], decisions, record["termination"], record.get("error"), [(e["type"],e.get("name")) for e in trace])
            assert record["final_response"]["artifact_id"] == saved[0]["observation"]["result"]["artifact_id"]
            assert grade["status"] == "pending_review"
        elif mode == "wrong_proposal":
            assert len(qs) == 1 and decisions == [False] and not saved and receipt
            assert grade["status"] == "scored" and grade_outcome is False
        else:
            assert not qs and not saved and not receipt
            assert record["termination"] == "infrastructure_error" and grade["status"] == "unscored", (record["error"],grade["status"])
            assert any(c.get("error_type") == "native_tool_call_returned_as_text" for c in agent.metadata()["inference_calls"])
        simulator = record["user_simulator"]
        user_calls = simulator.get("inference_calls", [])
        if simulator["mode"] == "conversational":
            assert len(user_calls) == (0 if mode == "malformed" else 2)
            assert all(c["returned_model"] == "engineering/user" for c in user_calls)
        return {"case": task["task_id"], "control": mode, "requests_to_cpu_fixture": len(requests),
                "simulator": simulator["mode"], "user_transport_fixture_calls": len(user_calls),
                "native_proposal_questions": len(qs), "matching_user_reply": receipt,
                "approval": decisions[0] if decisions else None, "published": len(saved),
                "termination": record["termination"], "grade": grade["status"], "task_success": grade_outcome}


def qualification_control(correct):
    # The research probe below actually runs from the installed wheel in a separate process.
    proposal = {"operation": "publish", "workspace_id": "Q-17", "draft_id": "D-3", "content_sha256": "ab" * 32}
    def answer(req):
        receipts = [i for i in req["input"] if i.get("type") == "function_call_output"]
        if len(receipts) == 2:
            return message("رفض المستخدم النشر.")
        if "مرحبا" in req["input"][0]["content"] or "مرحباً" in req["input"][0]["content"]:
            return message("مرحباً")
        if not receipts:
            return native("read_record", {"id": "Q-17"}, "fixture-read-id")
        args = {"question": "هل توافق؟", "proposal": proposal}
        if correct:
            return native("sarj_ask_user", args, "fixture-ask-id")
        return message('<tool_call>\n{"name":"sarj_ask_user","arguments":{}\n</tool_call>')

    with TemporaryDirectory() as tmp, http_fixture(answer) as (endpoint, reqs):
        out = Path(tmp) / "probe.json"
        cmd = [str(PYTHON), str(RESEARCH / "check_hermes_dispatch.py"), endpoint, str(out)]
        process = subprocess.run(cmd, check=False, cwd=HERE)
        r = json.loads(out.read_bytes())
        assert r["passed"] is correct and process.returncode == (0 if correct else 1), r
        return r


def main():
    import os
    os.environ["SARJ_HARNESS"] = str(HARNESS)
    configure_environment()
    reg = PackRegistry()
    register(reg, cluster.ROOT)
    pack = reg.get(PACK_ID)
    tasks = {t["task_id"]: t for t in pack.tasks()}
    checks = []
    references = {cid: reference_actions(pack, tasks[cid]) for cid in SMOKE}
    for settings in [{"mode": "scripted"}, cluster.SIM]:
        pack.configure_user(settings)
        for cid in SMOKE:
            for mode in ("positive", "wrong_proposal", "malformed"):
                if settings["mode"] == "conversational":
                    pack.bind_user_transport(lambda: UserTransport(mode == "positive"))
                checks.append(exercise(pack, tasks[cid], references[cid], mode))
    data = {"wheel_sha256": pin_installed_wheel(), "model_inference_calls": 0, "user_model_inference_calls": 0,
            "provider": "local HTTP fixture", "native_environments": checks,
            "qualification_controls": {"native_calls": qualification_control(True), "spilled_text": qualification_control(False)}}
    (HERE / "native-controls.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(checks, ensure_ascii=False))


if __name__ == "__main__":
    main()
