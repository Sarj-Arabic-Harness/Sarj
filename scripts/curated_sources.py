#!/usr/bin/env python3
"""Acquire and audit real MedAgentBench FHIR records; never seed from answers.

The caller starts the pinned source Docker image on loopback. This module only
reads source records. It writes private, content-hashed caches under runs/.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "runs/curated-fhir"
IMAGE = "jyxsu6/medagentbench@sha256:3fb83d7ed71c5476f9eb6212bd440a909ef7505922bbc757dc488a8fc0701966"
CLOCK = "2023-11-13T10:15:00+00:00"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def sha(value): return hashlib.sha256(value).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def fetch(base):
    import requests
    parsed = urlsplit(base)
    if parsed.scheme != "http" or parsed.hostname not in {"127.0.0.1", "localhost", "::1"} or parsed.query or parsed.fragment:
        raise ValueError("Read only from an explicitly local source FHIR server")
    rows = json.loads((ROOT / "source_bank/artifacts/medagent.json").read_text())
    rows = [r for r in rows if r["id"].split("_")[0] in {"task3", "task6", "task7"}]
    session = requests.Session()
    def query(path, params):
        response = session.get(base.rstrip("/") + "/" + path, params={**params, "_format": "json"}, timeout=90)
        response.raise_for_status()
        return response.json()
    metadata = query("metadata", {})
    write(CACHE / "metadata.json", metadata)
    files = {}; audits = []
    codes = {}
    for row in rows: codes.setdefault(row["eval_MRN"], set()).add("VS" if row["id"].startswith("task3_") else "GLU")
    for patient, code_set in sorted(codes.items()):
        p = CACHE / "patients" / (patient + ".json")
        if not p.exists(): write(p, query("Patient", {"identifier": patient}))
        patient_bundle = json.loads(p.read_text())
        if patient_bundle.get("total") != 1 or patient_bundle["entry"][0]["resource"]["id"] != patient:
            raise ValueError("Source patient identity is missing or ambiguous: " + patient)
        files[p.relative_to(ROOT).as_posix()] = sha(p.read_bytes())
        for code in sorted(code_set):
            path = CACHE / "observations" / (patient + "-" + code + ".json")
            if not path.exists():
                search = {"patient": patient, "_count": "5000", **({"category": "vital-signs"} if code == "VS" else {"code": code})}
                pages = [query("Observation", search)]
                while any(x["relation"] == "next" for x in pages[-1].get("link", [])):
                    link = next(x["url"] for x in pages[-1]["link"] if x["relation"] == "next")
                    # The HAPI response may advertise its container-internal host.
                    target = urlsplit(link)
                    source_path = parsed.path.rstrip("/")
                    if target.path.rstrip("/") != source_path and not target.path.startswith(source_path + "/"):
                        raise ValueError("Unexpected source pagination path")
                    local_path = target.path[len(source_path):]
                    response = session.get(base.rstrip("/") + local_path + ("?" + target.query if target.query else ""), timeout=90)
                    response.raise_for_status(); pages.append(response.json())
                    if len(pages) > 100: raise ValueError("Pagination bound exceeded")
                write(path, {"query": search, "pages": pages})
            files[path.relative_to(ROOT).as_posix()] = sha(path.read_bytes())
            print("Source records cached", patient, code, flush=True)
    for row in rows:
        patient = row["eval_MRN"]; family = {"task3": "HC3", "task6": "HC2", "task7": "HC1"}[row["id"].split("_")[0]]
        code = "VS" if family == "HC3" else "GLU"
        pages = json.loads((CACHE / "observations" / (patient + "-" + code + ".json")).read_text())["pages"]
        resources = [e["resource"] for page in pages for e in page.get("entry", [])]
        if len({r["id"] for r in resources}) != len(resources): raise ValueError("Source pagination repeated records")
        public = {"id": row["id"], "family": family, "patient_group": "medagentbench:patient:" + patient,
                  "source_records": len(resources), "pages": len(pages), "defects": []}
        if family != "HC3":
            try:
                for r in resources:
                    if r["subject"]["reference"] != "Patient/" + patient: raise ValueError("Cross-patient record")
                    if r["valueQuantity"]["unit"] != "mg/dL": raise ValueError("Unverified source unit conversion")
                    if not isinstance(r["valueQuantity"]["value"], (int, float)): raise ValueError("Non-numeric source value")
                chosen, value = derive(family, resources)
                first, native_value = derive(family, [e["resource"] for e in pages[0].get("entry", [])], native=True)
                if abs(value - native_value) >= Decimal("0.00000001"):
                    public["defects"].append("Full-data/window answer disagrees with native first-page/no-upper-bound reference")
                if family == "HC1" and chosen:
                    latest = max(datetime.fromisoformat(r["effectiveDateTime"]) for r in resources)
                    values = {str(r["valueQuantity"]["value"]) for r in resources if datetime.fromisoformat(r["effectiveDateTime"]) == latest}
                    if len(values) > 1: public["defects"].append("Latest timestamp has conflicting values")
                public.update(evidence_ids=[r["id"] for r in chosen], derived_answer=float(value), native_answer=float(native_value))
            except (KeyError, ValueError, TypeError) as error: public["defects"].append(str(error))
        audits.append(public)
    result = {"schema_version": "sarj-medagent-source-audit-v1", "image": IMAGE, "clock": CLOCK,
              "fhir_base_for_acquisition": base, "retrieved_at": datetime.now(timezone.utc).isoformat(),
              "origin": "Deidentified, patient-time-jittered STARR clinical records; demographics synthesized upstream, not an entirely synthetic EHR.",
              "terms": "Official authors' research Docker distribution. Repository code/tasks MIT; no separate blanket patient-data redistribution grant established. Raw records remain private local caches.",
              "files": files, "cases": audits, "candidate_counts": dict(Counter(a["family"] for a in audits)),
              "qualifying_counts": dict(Counter(a["family"] for a in audits if not a["defects"]))}
    write(CACHE / "manifest.json", result)
    return result


def derive(family, resources, native=False):
    cutoff = datetime.fromisoformat(CLOCK)
    chosen = [r for r in resources if family == "HC1" or
              cutoff - timedelta(hours=24) <= datetime.fromisoformat(r["effectiveDateTime"]) and
              (native or datetime.fromisoformat(r["effectiveDateTime"]) <= cutoff)]
    if not chosen: return [], Decimal(-1)
    if family == "HC1":
        latest = max(chosen, key=lambda r: datetime.fromisoformat(r["effectiveDateTime"]))
        return [latest], Decimal(str(latest["valueQuantity"]["value"]))
    return chosen, sum(Decimal(str(r["valueQuantity"]["value"])) for r in chosen) / len(chosen)


def audit_integrity():
    """Offline source identity/date/category checks over all selected real records."""
    cases = []
    for row in json.loads((ROOT / "source_bank/artifacts/medagent.json").read_text()):
        family = {"task3": "HC3", "task6": "HC2", "task7": "HC1"}.get(row["id"].split("_")[0])
        if not family: continue
        patient = row["eval_MRN"]
        path = CACHE / "observations" / (patient + ("-VS.json" if family == "HC3" else "-GLU.json"))
        resources = [entry["resource"] for page in json.loads(path.read_text())["pages"] for entry in page.get("entry", [])]
        for resource in resources:
            if resource["resourceType"] != "Observation" or resource["subject"]["reference"] != "Patient/" + patient:
                raise ValueError("Source resource is out of patient scope")
            if datetime.fromisoformat(resource["effectiveDateTime"]).tzinfo is None: raise ValueError("Source time lacks timezone")
            if family != "HC3" and (not any(code.get("code") == "GLU" for code in resource["code"].get("coding", [])) or resource["valueQuantity"]["unit"] != "mg/dL" or type(resource["valueQuantity"]["value"]) not in {int,float}):
                raise ValueError("Source GLU measurement/code/unit mismatch")
            if family == "HC3" and not any(code.get("code") == "vital-signs" for group in resource.get("category", []) for code in group.get("coding", [])):
                raise ValueError("Source vital category mismatch")
        if len(resources) != len({r["id"] for r in resources}): raise ValueError("Duplicate source resource IDs")
        cases.append({"source_id": row["id"], "family": family, "resources_checked": len(resources), "patient_scope_verified": True,
                      "source_ids_unique": True, "timezone_aware_dates": True, "source_vital_category_verified": True if family == "HC3" else None})
    result = {"status": "passed", "cases": cases,
              "notice": "Actual source resource assertions, including the entire preserved vital history; no invented EHR rows or gold-key-derived state."}
    write(ROOT / "curated/clinical_integrity.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:18080/fhir/")
    parser.add_argument("--offline-audit", action="store_true")
    args = parser.parse_args()
    if args.offline_audit:
        result = audit_integrity()
        print(json.dumps({"status": result["status"], "cases_checked": len(result["cases"])}))
    else:
        result = fetch(args.base_url)
        audit_integrity()
        print(json.dumps({k: result[k] for k in ["candidate_counts", "qualifying_counts"]}, indent=2))
