"""Identify deferred rubric abstentions with verified absence of assessable output."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.offline_communication_absence import absence_evidence
from scripts import evaluate_saved_trials as study

DEFAULT_STUDY = ROOT / "runs/offline-eval-combined-all-trials-20261126"
DEFERRED_INPUTS = (
    "deferred/items.jsonl",
    "deferred-check-review.jsonl",
    "deferred-quality-review.jsonl",
    "deferred-government-adjudication.jsonl",
)


def audit_deferred(study_path):
    """Return evidence-linked dispositions while retaining the recorded item verdicts."""
    study_path = Path(study_path)
    folder = study_path / "ai-assisted-review"
    overview = study.read_json(folder / "overview.json")
    rows = {row["run_id"]: row for row in study.load_rows(study_path)}
    pending = {}
    for name in DEFERRED_INPUTS:
        path = folder / name
        study.require(study.file_hash(path) == overview["deferred_input_hashes"][name],
                      f"Deferred review has changed: {name}")
        with path.open(encoding="utf-8") as stream:
            for item in map(json.loads, stream):
                key = item["run_id"], item["section"], item["item"]
                if item["decision"] in (None, "insufficient_evidence"):
                    pending[key] = item
                else:
                    pending.pop(key, None)
    study.require(len(pending) == overview["item_counts"]["deferred_open"],
                  "Deferred item inventory disagrees with review overview")

    results = []
    for (run_id, section, criterion), prior in sorted(pending.items()):
        row = rows[run_id]
        packet = study.load_packet(study_path, row)
        study.require(criterion in packet[section], f"Missing rubric for {run_id}/{criterion}")
        if "packet_sha256" in prior:
            study.require(prior["packet_sha256"] == row["packet_sha256"], "Prior review packet mismatch")
        disposition = "needs_review"
        reason = prior.get("reason", "No decision recorded for this item.")
        evidence_ids = prior["evidence_ids"]
        evidence = packet["evidence"]
        absence = absence_evidence(packet)
        effects = evidence.get("effects", {})
        artifacts = {k: v for k, v in evidence.items() if k.startswith("artifact-")}
        if (section == "checks" and criterion in {"source_support", "truthful_communication"}
                and absence and effects.get("kind") == "initial_to_final_state_changes"
                and effects.get("changes") == [] and effects.get("omitted_change_count", 0) == 0
                and all(artifact.get("kind") == "retained_artifact"
                        and artifact.get("status") == "content_unavailable"
                        and artifact.get("reason") == "Expected filename absent from retained manifest"
                        for artifact in artifacts.values())):
            disposition = "no_assessable_output"
            reason = ("The verified agent error preceded all executed actions and delivered communication. "
                      "No authored artifact or state change is recorded. There is no delivered claim "
                      "to compare with a source. The prior binary abstention is retained.")
            evidence_ids = [*absence, "effects", *artifacts]
        results.append(dict(run_id=run_id, section=section, item=criterion,
                            decision=prior["decision"], disposition=disposition, reason=reason,
                            evidence_ids=evidence_ids, packet_sha256=row["packet_sha256"]))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    args = parser.parse_args()
    dispositions = audit_deferred(args.study)
    folder = args.study / "final-deferred-review"
    folder.mkdir(exist_ok=True)
    study.atomic_json(folder / "dispositions.json", dispositions)
    print(dict(Counter((row["disposition"], row["item"]) for row in dispositions)))


if __name__ == "__main__":
    main()
