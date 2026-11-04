#!/usr/bin/env python3
"""Read original source artifacts for the 100-case expansion; never write EHRs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlsplit

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.curated_sources import CACHE, IMAGE


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:18081/fhir")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--all-demographics", action="store_true", help="Audit all source demographics, including patients without task records")
    args = parser.parse_args()
    out = args.output.resolve()
    if not out.is_relative_to(ROOT / "runs"):
        parser.error("Clinical source material must stay in ignored runs storage")
    out.mkdir(parents=True, exist_ok=False)
    base = args.base_url.rstrip("/")
    parsed = urlsplit(base)
    if parsed.hostname not in {"127.0.0.1", "localhost"}:
        parser.error("Use the pinned research image on loopback")
    def get_pages(resource, params):
        response = requests.get(base + "/" + resource, params=params, timeout=120)
        response.raise_for_status()
        pages = [response.json()]
        while next_links := [x["url"] for x in pages[-1].get("link", []) if x["relation"] == "next"]:
            target = urlsplit(next_links[0])
            if target.path.rstrip("/") != parsed.path and not target.path.startswith(parsed.path + "/"):
                raise ValueError("Source pagination escaped the FHIR path")
            response = requests.get(base + target.path[len(parsed.path):] + "?" + target.query, timeout=120)
            response.raise_for_status()
            pages.append(response.json())
            if len(pages) > 250:
                raise ValueError("Pagination bound exceeded")
        return pages
    patients = get_pages("Patient", {"_count": 200, "_total": "accurate"})
    entries = [e["resource"] for page in patients for e in page.get("entry", [])]
    if len({r["id"] for r in entries}) != len(entries):
        raise ValueError("Patient pagination has duplicates")
    (out / "patient-search.json").write_text(json.dumps({"pages": patients}, ensure_ascii=False) + "\n")
    if not args.all_demographics:
        benchmark_ids = {r['eval_MRN'] for r in json.loads((ROOT / 'source_bank/artifacts/medagent.json').read_text()) if r.get('eval_MRN')}
        entries = [r for r in entries if r['id'] in benchmark_ids]
    for name in ("patients", "observations"):
        (out / name).mkdir()
    prior = json.loads((CACHE / "manifest.json").read_text())
    if prior["image"] != IMAGE:
        raise ValueError("Existing source cache uses a different image")
    rows = []
    def acquire(patient):
        pid = patient["id"]
        path = out / "patients" / (pid + ".json")
        path.write_text(json.dumps({"resourceType": "Bundle", "entry": [{"resource": patient}]}, ensure_ascii=False) + "\n")
        records = {"patient_id": pid, "counts": {}, "reused": []}
        for label, params in [("GLU", {"code": "GLU"}), ("VS", {"category": "vital-signs"})]:
            cached = CACHE / "observations" / (pid + "-" + label + ".json")
            target = out / "observations" / cached.name
            ref = str(cached.relative_to(ROOT))
            if ref in prior["files"]:
                if digest(cached) != prior["files"][ref]:
                    raise ValueError("Existing source bytes changed")
                shutil.copyfile(cached, target)
                records["reused"].append(label)
            else:
                pages = get_pages("Observation", {"patient": pid, "_count": 5000, **params})
                target.write_text(json.dumps({"query": {"patient": pid, **params}, "pages": pages}, ensure_ascii=False) + "\n")
            resources = [e["resource"] for page in json.loads(target.read_text())["pages"] for e in page.get("entry", [])]
            if len({r["id"] for r in resources}) != len(resources):
                raise ValueError("Observation pages repeat source IDs")
            if any(r["subject"]["reference"] != "Patient/" + pid for r in resources):
                raise ValueError("Cross-patient source query result")
            records["counts"][label] = len(resources)
            if label == "VS":
                records["counts"]["BP"] = sum(r.get("code", {}).get("text") == "BP" for r in resources)
        return records
    with ThreadPoolExecutor(max_workers=3) as pool:
        for row in pool.map(acquire, sorted(entries, key=lambda r: r["id"])):
            rows.append(row)
            print(json.dumps({"patients_cached": len(rows), "total": len(entries), "counts": row["counts"]}), flush=True)
    # Original GSM8K arithmetic annotations independently check MathDial references.
    revision = "3101c7d5072418e28b9008a6636bde82a006892c"
    gsm = {}
    for filename in ("grade_school_math/data/train.jsonl", "LICENSE"):
        response = requests.get(f"https://raw.githubusercontent.com/openai/grade-school-math/{revision}/{filename}", timeout=60)
        response.raise_for_status()
        destination = out / ("gsm8k-train.jsonl" if filename.endswith("jsonl") else "gsm8k-LICENSE")
        destination.write_bytes(response.content)
        gsm[destination.name] = {"url": response.url, "revision": revision, "sha256": digest(destination)}
    manifest = {"schema_version": "sarj-expansion-source-cache-v1", "image": IMAGE,
                "patients": rows, "patient_count": len(rows), "gsm8k": gsm,
                "origin": prior["origin"], "terms": prior["terms"], "ehr_mutations": 0,
                "files": {str(p.relative_to(out)): digest(p) for p in sorted(out.rglob('*')) if p.is_file()}}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"complete": True, "patients": len(rows), "patients_with_glucose": sum(r["counts"]["GLU"] > 0 for r in rows),
                      "patients_with_BP": sum(r["counts"]["BP"] > 0 for r in rows), "ehr_mutations": 0}), flush=True)


if __name__ == "__main__":
    main()
