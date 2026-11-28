"""Read the four-model evidence export and verify its selected trials and assets."""
import csv
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import zipfile


SALMAN_REVISION = "c847358dd01882b192890dabeacbbee3f82e12f7"
EXPORT_ROOT = "reports/full500/2026-11-24-local4"
# The evidence hashes are published in the export README at SALMAN_REVISION.
SOURCE_HASHES = {
    "trials.csv": "1ba06125b501d950b6efc63aafa7a341d4ab49854a1a66e36e91b8df386092d7",
    "evidence/trial-diagnostics.jsonl.gz": "10f5218bb10e4b3b28d6c64766a7e95aead6a859c40c2243da1489dc0de90290",
    "evidence/pending-review.zip": "f6bc838077503ec4f5a19c16b7a8e0bad06b6409af82cdaaf66a67f133be0600",
    "evidence/failed-final-368.zip": "f340fab9a7931445be1bfb6330d3ee70d4c655914604aa67070ce9f002294e45",
    "evidence/failed-other-1214.zip": "00786ea400d259a3c558d978ded52749d17f0eb45e011c935c9bae89b71eaa3f",
}
ARCHIVES = {
    "evidence/pending-review.zip": (396, "pending_review", {"final"}),
    "evidence/failed-final-368.zip": (368, "failed", {"final"}),
    "evidence/failed-other-1214.zip": (1214, "failed", {"agent_error", "budget_exhausted"}),
}
IDENTITY_FIELDS = ("model", "pack_id", "task_id", "trial_index", "attempt_index",
                   "run_id", "termination", "outcome")


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _blob(repo, relative):
    result = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "blob", f"{SALMAN_REVISION}:{EXPORT_ROOT}/{relative}"],
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
        capture_output=True, check=False,
    )
    if result.returncode:
        raise ValueError(f"Salman export blob {relative} unavailable locally at {SALMAN_REVISION}")
    _require(hashlib.sha256(result.stdout).hexdigest() == SOURCE_HASHES[relative],
             f"SHA-256 mismatch in Salman export {relative}")
    return result.stdout


def read_salman_source(repo: Path):
    """Return diagnostics, packets, a verified asset reader, and export provenance.

    No files are extracted. The asset reader accepts (run_id, file_reference) and
    only exposes files declared by the requested packet.
    """
    rows = list(csv.DictReader(io.StringIO(_blob(repo, "trials.csv").decode("utf-8"))))
    index = {row["run_id"]: row for row in rows}
    diagnostics = {}
    for line in gzip.decompress(_blob(repo, "evidence/trial-diagnostics.jsonl.gz")).splitlines():
        diagnostic = json.loads(line)
        run_id = diagnostic["run_id"]
        _require(run_id in index and run_id not in diagnostics, "Unexpected Salman diagnostic identity")
        _require(all(str(diagnostic[key]) == index[run_id][key] for key in IDENTITY_FIELDS),
                 "Diagnostic differs from selected Salman trial")
        diagnostics[run_id] = diagnostic
    _require(len(index) == len(rows) == 2000 and index.keys() == diagnostics.keys(),
             "Incomplete Salman diagnostic or duplicate trial index")

    packets = {}
    assets = {}
    allowed_assets = {}
    for relative, (count, outcome, endings) in ARCHIVES.items():
        with zipfile.ZipFile(io.BytesIO(_blob(repo, relative))) as archive:
            entries = json.loads(archive.read("index.json"))
            _require(len(entries) == count, "Wrong trial count in Salman packet archive")
            _require(len(archive.namelist()) == len(set(archive.namelist())), "Duplicate Salman ZIP member")
            members = {"index.json"}
            for entry in entries:
                run_id = entry["run_id"]
                member = entry["member"]
                _require(run_id in diagnostics and run_id not in packets
                         and member == f"packets/{run_id}.json", "Unexpected Salman packet member")
                members.add(member)
                raw = archive.read(member)
                _require(hashlib.sha256(raw).hexdigest() == entry["sha256"], "Salman packet hash mismatch")
                packet = json.loads(raw)
                diagnostic = diagnostics[run_id]
                _require(all(packet[key] == entry[key] == diagnostic[key]
                             for key in (*IDENTITY_FIELDS, "domain")), "Salman packet identity mismatch")
                _require(packet["outcome"] == outcome and packet["termination"] in endings,
                         "Salman packet in wrong outcome archive")
                _require(all(packet["source_hashes"][k] == diagnostic[k]
                             for k in ("evaluation_sha256", "record_sha256")), "Salman source hashes differ")
                allowed_assets[run_id] = set()
                for asset in packet["files"]:
                    sha = asset["sha256"]
                    _require(asset["member"] == f"assets/{sha}", "Unexpected Salman asset member")
                    if asset["member"] not in members:
                        content = archive.read(asset["member"])
                        _require(hashlib.sha256(content).hexdigest() == sha, "Salman asset hash mismatch")
                        assets[sha] = content
                        members.add(asset["member"])
                    _require(len(assets[sha]) == asset["bytes"], "Salman asset length mismatch")
                    allowed_assets[run_id].add(sha)
                packets[run_id] = packet
            _require(members == set(archive.namelist()), "Unexpected unindexed Salman ZIP member")

    infrastructure = {i for i, row in diagnostics.items()
                      if row["outcome"] == "unscored" and row["termination"] == "infrastructure_error"}
    _require(len(infrastructure) == 22 and packets.keys() == index.keys() - infrastructure,
             "Salman packet coverage differs from evaluable trials")

    def read_asset(run_id, ref):
        sha = ref["sha256"]
        _require(sha in allowed_assets[run_id] and ref["member"] == f"assets/{sha}"
                 and len(assets[sha]) == ref["bytes"], "Invalid Salman evidence attachment")
        return assets[sha]

    provenance = {"commit": SALMAN_REVISION, "directory": EXPORT_ROOT, "sha256": dict(SOURCE_HASHES)}
    return diagnostics, packets, read_asset, provenance
