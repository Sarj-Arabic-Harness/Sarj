#!/usr/bin/env python3
"""Parity checks against the authors' local HAPI server and native verifier.

Only source-backed clinical candidates are used. Live POST probes are deleted
by their newly returned IDs. This is software verification, never model scoring.
"""
from contextlib import redirect_stdout
from copy import deepcopy
import importlib.util
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from urllib.parse import urlsplit
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build_curated import select, fixture
from scripts.curated_sources import write, derive
from integrations.curated.fhir import FhirHandler, GET_OBSERVATION


def run(base="http://127.0.0.1:18080/fhir/"):
    if urlsplit(base).hostname not in {"127.0.0.1", "localhost"}: raise ValueError("Parity target must be local")
    path = ROOT / "curated/sources/medagentbench/refsol.py"
    spec = importlib.util.spec_from_file_location("curated.sources.medagentbench.refsol", path)
    native = importlib.util.module_from_spec(spec); spec.loader.exec_module(native)
    session = requests.Session()
    def get(url, **kwargs):
        response = session.get(url, timeout=90); response.raise_for_status()
        return {"data": response.text, "status_code": response.status_code}
    native.send_get_request = get
    results = []; live_created = []
    try:
        for row in select():
            if row["source"] != "medagentbench": continue
            state_ref, _, outcome = fixture(row)
            state = json.loads((ROOT / state_ref).read_text()); handler = FhirHandler({"language": {"output": "en"}}, state)
            if row["family"] == "HC3":
                payload = outcome["payload"]
                response = session.post(base + "Observation", json=payload, headers={"Accept": "application/fhir+json"}, timeout=90)
                response.raise_for_status(); resource = response.json(); rid = resource["id"]; live_created.append(rid)
                stored_response = session.get(base + "Observation/" + rid, timeout=90); stored_response.raise_for_status(); stored = stored_response.json()
                if any(stored.get(k) != value for k, value in payload.items()): raise ValueError("Live HAPI changed a required BP field")
                history = [SimpleNamespace(role="agent", content="POST " + base + "Observation\n" + json.dumps(payload)),
                           SimpleNamespace(role="user", content="POST request accepted and executed successfully.")]
                result = SimpleNamespace(history=history, result="[]")
                with redirect_stdout(io.StringIO()): accepted = native.task3(row["original"], result, base)
                session.delete(base + "Observation/" + rid, timeout=90).raise_for_status(); live_created.remove(rid)
                if session.get(base + "Observation/" + rid, timeout=90).status_code not in {404, 410}:
                    raise ValueError("Live POST verification record was not removed")
                parity = {"live_post_persisted": True, "live_post_removed": True}
            else:
                value = outcome["answer"]
                result = SimpleNamespace(history=[], result=json.dumps([value]))
                with redirect_stdout(io.StringIO()): accepted = getattr(native, row["original"]["id"].split("_")[0])(row["original"], result, base)
                args = {"patient": row["original"]["eval_MRN"], "code": "GLU", "_count": 5000}
                response = session.get(base + "Observation", params={**args, "_format": "json"}, timeout=90); response.raise_for_status()
                live = [e["resource"] for e in response.json().get("entry", [])]
                local = [e["resource"] for e in handler.call(GET_OBSERVATION, args, {})["result"]["entry"]]
                if local != live: raise ValueError("Snapshot query differs from source HAPI resources")
                # A date-bound/sorted query checks semantics beyond a memorized answer.
                args.update(date="ge2023-11-12T10:15:00+00:00", _sort="-date")
                response = session.get(base + "Observation", params={**args, "_format": "json"}, timeout=90); response.raise_for_status()
                live_ids = [e["resource"]["id"] for e in response.json().get("entry", [])]
                local_ids = [e["resource"]["id"] for e in handler.call(GET_OBSERVATION, args, {})["result"]["entry"]]
                # HAPI may choose a different tie order; ties do not alter resources.
                if set(local_ids) != set(live_ids): raise ValueError("Date-filtered snapshot differs from source HAPI")
                parity = {"source_query_resources_equal": True, "date_filter_resources_equal": True}
            if accepted is not True: raise ValueError("Independent source outcome was rejected by native verifier: " + row["native_id"])
            results.append({"case_id": row["case_id"], "native_verifier_accepts": True, **parity})
            print("Native/source parity", row["native_id"], flush=True)
    finally:
        for rid in live_created:
            session.delete(base + "Observation/" + rid, timeout=90).raise_for_status()
    summary = {"status": "passed", "source_cases_checked": len(results), "results": results,
               "notice": "Native verifier and live HAPI controls, not evaluated-model trials. Sarj additionally enforces source-record preservation, actual per-trial persistence, observed retrieval and patient access scope. It does not claim original leaderboard equivalence."}
    write(ROOT / "curated/source_parity.json", summary)
    return summary


if __name__ == "__main__":
    print(json.dumps({k: v for k, v in run().items() if k != "results"}, indent=2))
