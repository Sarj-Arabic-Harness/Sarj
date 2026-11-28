#!/usr/bin/env python3
"""Serve the Sarj viewer on loopback with optional hash-verified local evidence.

    python3 scripts/serve_results_viewer.py

The default original packet directory is the adjacent sarj-main-500 checkout.
A different authorized packet directory may be supplied with --packets.
No original packet, full state snapshot, or provider request is served.
"""

import argparse
import csv
import hashlib
import json
import re
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = "offline-eval-combined-all-trials-20261126"
RELEASE = ROOT / "runs" / CAMPAIGN
VIEWER = ROOT / "results-viewer"
DEFAULT_PACKETS = ROOT.parent / "sarj-main-500" / "runs" / CAMPAIGN / "packets"
STATIC = {
    "/": ("index.html", "text/html"),
    "/index.html": ("index.html", "text/html"),
    "/app.js": ("app.js", "text/javascript"),
    "/styles.css": ("styles.css", "text/css"),
    "/data/index.json": ("data/index.json", "application/json"),
}
TASK = re.compile(r"/data/tasks/(commercial|education|government|healthcare|islamic)-[0-9]{1,3}\.json")
UUID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")


def packet_ledger():
    ledger = {}
    for name in ("clinical-packets.csv", "projected-packets.csv"):
        with (RELEASE / name).open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                ledger[row["run_id"]] = row["packet_sha256"]
    return ledger


def read_original(folder, run_id, digest):
    """Check both identity and exact bytes before using an original packet."""
    if not digest or not UUID.fullmatch(run_id):
        return None
    path = folder / (run_id + ".json")
    if path.is_symlink():
        return None
    try:
        raw = path.read_bytes()
    except OSError:
        return None
    if hashlib.sha256(raw).hexdigest() != digest:
        return None
    return json.loads(raw)


def as_text(value):
    if isinstance(value, str):
        return value
    if value is None:
        return ""
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


def expected_outcome(domain, value):
    """Return only the authored outcome; leave source records and annotations local."""
    if not isinstance(value, dict):
        return None
    if domain == "healthcare":
        if "answer" in value:
            return {key: value[key] for key in ("answer", "tolerance") if key in value}
        payload = value.get("payload")
        if isinstance(payload, dict):
            # Resource subject identifiers and source observations are not needed here.
            return {key: payload[key] for key in (
                "resourceType", "code", "effectiveDateTime", "status", "valueString"
            ) if key in payload}
    if domain == "education":
        if value.get("gold_prose_response"):
            return value["gold_prose_response"]
        if "answer" in value:
            return {key: value[key] for key in ("answer", "first_error", "reference_solution", "hint_en")
                    if value.get(key) is not None}
    return None


def clinic_text_filter(evidence):
    """Mask known source patient identifiers in displayed questions and replies."""
    ids = set()
    for entry in evidence.values():
        for attr in ("arguments", "proposal"):
            payload = entry.get(attr)
            if not isinstance(payload, dict):
                continue
            subject = payload.get("subject")
            references = [payload.get(key) for key in ("patient", "patient_id", "identifier")]
            if isinstance(subject, dict):
                references.append(subject.get("reference"))
            for item in references:
                if isinstance(item, str):
                    candidate = item.split("|")[-1].rsplit("/", 1)[-1]
                    if 3 <= len(candidate) <= 160:
                        ids.add(candidate)
    patterns = [re.escape(value) for value in sorted(ids, key=len, reverse=True)]
    pattern = re.compile(r"(?<![a-zA-Z0-9])(?:" + "|".join(patterns) + r")(?![a-zA-Z0-9])") if patterns else None

    def clean(value):
        text = as_text(value)
        return pattern.sub("[patient]", text) if pattern else text

    return clean


def local_clinical_conversation(trial, evidence):
    """Preserve delivered dialogue, numerical answers and tool status, never bulk FHIR results."""
    clean = clinic_text_filter(evidence)
    prompt = clean(evidence.get("initial", {}).get("user_request"))
    turns, calls = [], []
    if prompt:
        turns.append({"role": "user", "kind": "initial", "text": prompt, "evidence": "initial"})
    events = [(key, entry) for key, entry in evidence.items() if type(entry.get("seq")) is int]
    events.sort(key=lambda pair: (pair[1]["seq"], pair[1].get("kind") in ("tool_result", "user_reply")))
    by_seq = {}
    final = None
    for key, event in events:
        kind, seq = event.get("kind"), event["seq"]
        if event.get("visibility") not in ("agent_visible", "agent_action"):
            continue
        meta = {"seq": seq, "evidence": key}
        if kind in ("message", "assistant_message", "user_message", "user_reply", "ask_user", "final"):
            text = clean(event["question"] if kind == "ask_user" and "question" in event else event.get("content"))
            if not text or (seq == 0 and text == prompt):
                continue
            role = "user" if kind in ("user_message", "user_reply") or event.get("role") == "user" else "assistant"
            msg_kind = ("user_reply" if role == "user" else
                        {"ask_user": "question", "final": "final"}.get(kind, "assistant_message"))
            if event.get("delivered") is False:
                msg_kind = "attempt"
                meta["deliveryStatus"] = "budget_exhausted" if event.get("rejected_by_budget") else "undelivered"
            if msg_kind == "final":
                final = text
            turns.append({**meta, "kind": msg_kind, "role": role, "text": text})
        elif kind == "tool_call":
            name = event.get("name")
            if not isinstance(name, str):
                continue
            status = "error" if event.get("rejected_by_budget") else "unknown"
            call = {"seq": seq, "name": name, "status": status, "arguments": None, "result": None}
            calls.append(call)
            by_seq[seq] = call
            turns.append({**meta, "role": "assistant", "kind": "tool_call", "text": name,
                          "tool": name, "toolSeq": seq})
        elif kind == "tool_result" and seq in by_seq:
            call = by_seq[seq]
            obs = event.get("observation") or {}
            ok = obs.get("ok")
            status = "normal" if ok is True else "error" if ok is False else "unknown"
            call["status"] = status
            turns.append({**meta, "role": "tool", "kind": "tool_result", "text": status,
                          "tool": call["name"], "toolSeq": seq})
    if turns:
        trial.update(prompt=prompt, messages=turns, tools=calls, finalAnswer=final,
                     finalRecorded=final is not None, restricted=False,
                     traceStatus="Local dialogue and tool status. Patient identifiers and raw clinical tool payloads are withheld.")


def augment(trial, domain, private):
    if private.get("domain") != domain or not isinstance(private.get("evidence"), dict):
        return
    evidence = private["evidence"]
    supplied = {}
    assertions = None
    for record in evidence.values():
        if record.get("visibility") != "reviewer_only":
            continue
        kind = record.get("kind")
        if kind == "expected_check_value" and domain != "healthcare":
            supplied[record["check"]] = record["expected"]
        elif kind == "authored_response_checklist":
            trial["responseChecklist"] = record["requirements"]
        elif kind == "authored_reference":
            reference = record.get("content")
            if domain == "education" and isinstance(reference, dict):
                assertions = reference.get("assertions_en")
            answer = expected_outcome(domain, reference)
            if answer is not None:
                trial["groundTruth"] = answer
    if assertions:
        # Some education tasks have authored assertions without a canonical reply.
        trial["responseChecklist"] = {"Required information": trial.get("responseChecklist", []),
                                      "Authored assertions": assertions}
    rules = private.get("checks", {})
    expectations = {item["id"]: item for item in trial.get("expectations", [])}
    for cid, spec in rules.items():
        rule = spec.get("rule")
        if isinstance(rule, str) and rule.strip():
            item = expectations.setdefault(cid, {"id": cid})
            item["rule"] = rule
            if cid in supplied:
                item["expected"] = supplied[cid]
    trial["expectations"] = list(expectations.values())
    if domain == "healthcare":
        local_clinical_conversation(trial, evidence)
    trial["localEvidence"] = True


def task_payload(static_file, private, ledger):
    data = json.loads(static_file.read_bytes())
    for trial in data["trials"].values():
        rid = trial.get("runId")
        digest = ledger.get(rid)
        if not rid or not digest or (trial.get("packetDigest") and trial["packetDigest"] != digest):
            continue
        packet = read_original(private, rid, digest)
        if packet is not None:
            augment(trial, data["domain"], packet)
    return json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8")


class ViewerHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # HTTP request paths can identify clinical tasks. No access log is needed.

    def do_HEAD(self):
        self.handle_read(False)

    def do_GET(self):
        self.handle_read(True)

    def handle_read(self, send_body):
        port = self.server.server_port
        if self.headers.get("Host") not in (f"localhost:{port}", f"127.0.0.1:{port}"):
            self.send_error(403)
            return
        origin = self.headers.get("Origin")
        if origin and origin not in (f"http://localhost:{port}", f"http://127.0.0.1:{port}"):
            self.send_error(403)
            return
        if self.headers.get("Sec-Fetch-Site") == "cross-site":
            self.send_error(403)
            return
        target = urlsplit(self.path)
        if target.netloc or target.scheme:
            self.send_error(400)
            return
        path = target.path
        is_task = TASK.fullmatch(path)
        if not is_task and path not in STATIC:
            self.send_error(404)
            return
        filename, mime = (path.lstrip("/"), "application/json") if is_task else STATIC[path]
        source = VIEWER / filename
        try:
            if source.resolve().relative_to(VIEWER) != Path(filename) or not source.is_file():
                self.send_error(404)
                return
            if is_task:
                payload = task_payload(source, self.server.packets, self.server.ledger)
            else:
                payload = source.read_bytes()
        except (OSError, KeyError, ValueError):
            self.send_error(500, "Local data could not be verified")
            return
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; frame-ancestors 'none'; object-src 'none'; "
                         "base-uri 'none'; form-action 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        if send_body:
            try:
                self.wfile.write(payload)
            except (BrokenPipeError, ConnectionResetError):
                pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packets", type=Path, default=DEFAULT_PACKETS)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true", help="Open the local viewer in the default browser")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("Choose a port in 0–65535")
    if not (VIEWER / "data" / "index.json").is_file():
        parser.error("Build the viewer data with scripts/build_results_viewer_data.py first")
    folder = args.packets.resolve()
    if not folder.is_dir():
        parser.error("Original packet directory unavailable. Use --packets to specify it.")
    with ThreadingHTTPServer(("127.0.0.1", args.port), ViewerHandler) as server:
        server.ledger = packet_ledger()
        server.packets = folder
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Sarj local viewer: {url}", flush=True)
        if args.open:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
