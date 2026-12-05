"""Replay the seven archived government argument rejections using only their public native calls."""

import argparse
from copy import deepcopy
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread


def read(path):
    return json.loads(path.read_bytes())


def verify(root, archives, roster, executable, output):
    sys.path.insert(0, str(root))
    from runtime.experiments import registry_for
    from runtime.standalone import StandaloneAgent
    from scripts.full500 import configure_environment

    configure_environment()
    scope = read(roster)
    if isinstance(scope, dict):
        scope = [r for r in scope["affected"] if r["domain"] == "government"]
    if len({(r["model"], r["id"]) for r in scope}) != len(scope) or len(scope) != 7:
        raise ValueError("Unexpected historical government population")
    config = {"plugins": ["integrations.full500_government:register"], "user_simulator": {"mode": "scripted"}}
    registry = registry_for(config, root)
    pack = registry.get("government-100-tools-ar")
    queue, requests = [], []

    class Endpoint(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            requests.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps(queue.pop(0), ensure_ascii=False).encode())

    output.mkdir(parents=True, exist_ok=False)
    rows = []
    with ThreadingHTTPServer(("127.0.0.1", 0), Endpoint) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            for selected in scope:
                folder = archives / selected["archive_path"]
                source = read(folder / "record.json")
                turns = [
                    json.loads(line)
                    for f in sorted(folder.glob("harness-epoch-*.jsonl"))
                    for line in f.read_text().splitlines()
                ]
                calls = []
                for e in turns:
                    if e["event"] == "model_response":
                        (native,) = [c for c in e["payload"]["output"] if c.get("type") == "function_call"]
                        calls.append(
                            {
                                "status": "completed",
                                "model": e["payload"].get("model"),
                                "output": [deepcopy(native)],
                            }
                        )
                if len(calls) != len(source["bridge_actions"]) + 1:
                    raise ValueError("Historical call count differs")
                failed = calls[-1]["output"][0]
                probe = deepcopy(calls[-1])
                probe["output"][0]["call_id"] = "engineering-after-rejection"
                queue[:] = [*calls, probe]
                requests.clear()
                run = output / (selected["model"] + "-" + selected["id"])
                run.mkdir()
                spec = {
                    "command": [
                        str(executable),
                        "--model",
                        calls[0]["model"],
                        "--provider",
                        "responses",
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
                        "4096" if selected["model"] == "fanar" else "8192",
                    ]
                }
                agent = StandaloneAgent(spec, cwd=root, folder=run)
                session = pack.open_session(source["task_snapshot"])
                try:
                    for action in source["bridge_actions"]:
                        assert session.advance()
                        observed = agent(session.public_view())
                        assert observed == action, (observed, action)
                        session.step(observed)
                    assert session.advance()
                    bad = agent(session.public_view())
                    assert bad["arguments"] == json.loads(failed["arguments"])
                    session.step(bad)
                    assert session.advance()
                    unused = agent(session.public_view())
                    assert unused["name"] == bad["name"] and not queue
                    associated = requests[-1]["input"][-1]
                    assert (
                        associated["type"] == "function_call_output"
                        and associated["call_id"] == failed["call_id"]
                    )
                    rejection = json.loads(associated["output"])
                    assert rejection["status"] == "rejected_no_effect"
                    error = rejection["error"]
                    assert error["code"] == "INVALID_ARGUMENTS" and error["commit_state"] == "not_committed"
                    session.stop("budget_exhausted", origin="budget")
                    session.retain_agent_evidence(agent)
                    result = session.record()
                    trace = result["team_record"]["trace"]
                    invalid_index = max(i for i, e in enumerate(trace) if e["kind"] == "tool_call")
                    before = [e for e in trace[:invalid_index] if e["kind"] == "state_snapshot"][-1]
                    after = [e for e in trace[invalid_index:] if e["kind"] == "state_snapshot"][-1]
                    assert before["payload"]["state"] == after["payload"]["state"]
                    assert (
                        len([e for e in trace if e["kind"] == "tool_call"])
                        == len(source["bridge_actions"]) + 1
                    )
                    assert not any(e["kind"] == "commit" for e in trace[invalid_index:])
                    rows.append(
                        {
                            "model": selected["model"],
                            "task": selected["id"],
                            "tool": bad["name"],
                            "public_code": error["code"],
                            "explicit_no_commit": True,
                            "charged": 1,
                            "same_state": True,
                            "correlated_error_reached_model": True,
                        }
                    )
                finally:
                    agent.close()
                    session.close()
        finally:
            server.shutdown()
            thread.join()
    (output / "results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    print(len(rows), "government native draft/read rejections verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("data_root", "archives", "roster", "executable", "output"):
        parser.add_argument(name, type=Path)
    a = parser.parse_args()
    verify(*(p.resolve() for p in (a.data_root, a.archives, a.roster, a.executable, a.output)))
