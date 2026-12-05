"""Replay the 13 historical Fanar draft failures through the real executor and standalone CLI."""

import argparse
from copy import deepcopy
import csv
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
import tempfile
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def roster(runs):
    with (runs / "fanar-matched-trace-audit-20261204/paired-traces.csv").open() as stream:
        selected = [
            r
            for r in csv.DictReader(stream)
            if r["domain"] == "education" and r["rejected_output"] == "native call with invalid arguments"
        ]
    if len(selected) != 13 or len({r["task_id"] for r in selected}) != 13:
        raise ValueError("Unexpected historical selection")
    return selected


def verify(runs, executable, output, data_root):
    # Use the provisioned pack and its matching runtime even when invoked from a different checkout.
    sys.path.insert(0, str(data_root))
    from runtime.standalone import StandaloneAgent
    from integrations.full500_core.pack import register
    from runtime.packs import PackRegistry

    registry = PackRegistry()
    register(registry, data_root)
    pack = registry.get("sarj-full500-core-ar")
    replies, seen = [], []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            seen.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps(replies.pop(0), ensure_ascii=False).encode())

    output.mkdir(parents=True, exist_ok=False)
    rows = []
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            for row in roster(runs):
                tid = row["task_id"]
                path = runs / row["standalone_attempt"]
                rec = json.loads((path / "record.json").read_bytes())
                turns = [
                    e["payload"]
                    for f in sorted(path.glob("harness-epoch-*.jsonl"))
                    for e in map(json.loads, f.read_text().splitlines())
                    if e["event"] == "model_response"
                ]
                old_calls = [t for t in rec["trace"] if t.get("type") == "tool_call"]
                if len(turns) != len(old_calls) + 1:
                    raise ValueError("Historical response count differs")
                probe = deepcopy(turns[0])
                (first,) = [p for p in probe["output"] if p["type"] == "function_call"]
                first["call_id"] = "engineering-read-after-rejection"
                replies[:] = [*turns, probe]
                seen.clear()
                (native,) = [p for p in turns[-1]["output"] if p["type"] == "function_call"]
                missing = "evidence_ids" if "ES2" in tid else "overall_rationale"
                assert missing not in json.loads(native["arguments"])
                folder = output / tid
                folder.mkdir()
                spec = {
                    "command": [
                        str(executable),
                        "--provider",
                        "responses",
                        "--model",
                        "QCRI/Fanar-2-27B-Instruct",
                        "--endpoint",
                        f"http://127.0.0.1:{server.server_port}/v1/responses",
                        "--allow-unauthenticated-loopback",
                        "--controller-language",
                        "en",
                        "--response-language",
                        "ar",
                        "--temperature",
                        "0.001",
                        "--max-output-tokens",
                        "4096",
                    ]
                }
                agent = StandaloneAgent(spec, cwd=data_root, folder=folder)
                session = pack.open_session(rec["task_snapshot"])
                try:
                    assert session.state == rec["initial_state"]
                    for expected in old_calls:
                        assert session.advance()
                        act = agent(session.public_view())
                        assert all(act[k] == expected[k] for k in ("name", "arguments", "call_id"))
                        session.step(act)
                        assert session.trace[-1]["observation"] == expected["observation"]
                    assert session.advance()
                    initial = deepcopy(session.state)
                    attempts = session.tool_attempts
                    act = agent(session.public_view())
                    assert (
                        act["arguments"] == json.loads(native["arguments"]) and act["name"] == native["name"]
                    )
                    session.step(act)
                    event = session.trace[-1]
                    error = event["observation"]["error"]
                    assert error["code"] == "INVALID_ARGUMENTS" and missing in error["message"]
                    assert error["commit_state"] == "not_committed" and event["committed"] is False
                    assert (
                        session.state == initial
                        and session.tool_attempts == attempts + 1
                        and session.advance()
                    )
                    probe_action = agent(session.public_view())
                    packet = seen[-1]["input"][-1]
                    receipt = json.loads(packet["output"])
                    delivered = dict(receipt["error"])
                    context = delivered.pop("public_context")
                    assert (
                        packet["call_id"] == native["call_id"]
                        and receipt["status"] == "rejected_no_effect"
                        and delivered == error
                    )
                    assert (
                        context["messages"][-1]["content"] == event["observation"]
                        and context["protocol"] == session.public_view()["protocol"]
                    )
                    assert (
                        probe_action["name"] == old_calls[0]["name"]
                        and probe_action["call_id"] != act["call_id"]
                    )
                    session.step(probe_action)
                    assert session.trace[-1]["observation"]["ok"] and not replies
                    rows.append(
                        {
                            "task": tid,
                            "case_sha256": sha256((path / "record.json").read_bytes()).hexdigest(),
                            "missing_field": missing,
                            "public_error": error,
                            "attempts_charged": 1,
                            "state_equal": True,
                            "correlated_error_received": True,
                            "subsequent_read_executed": True,
                        }
                    )
                finally:
                    agent.close()
                    session.close()
        finally:
            server.shutdown()
            worker.join()
    with (output / "results.json").open("x", encoding="utf-8") as f:
        json.dump({"kind": "engineering_replay", "rows": rows}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(len(rows), "archived draft rejections passed through the CLI and executor")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("runs", type=Path)
    ap.add_argument("harness", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--data-root", type=Path, default=ROOT)
    a = ap.parse_args()
    verify(a.runs.resolve(), a.harness.resolve(), a.output.resolve(), a.data_root.resolve())
