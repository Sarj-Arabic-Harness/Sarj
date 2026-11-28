"""Independently cross-check missing customer communication in saved Sarj trials.

The standard runner, curation worker and government engine increment their step
counter before delivering an agent action (including questions and replies).
The government engine initializes its unsubmitted final answer to the empty
string. A terminal agent error with all three native action counters explicitly
zero and a captured rejected output can therefore establish no agent delivery,
even for archives that explicitly report an unavailable ordered trace. An
unknown event, export omission or contradictory observation prevents the finding.
No finding means the case needs another basis for scoring.
"""

import argparse
from collections import Counter
import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from evaluation.offline_packets import ROOT
from scripts import evaluate_saved_trials as study


# Each of these reviewed rubrics assigns zero for absent communication on
# clarity, evidence fidelity and essential information. Verify the exact native
# definitions before using them. A changed criterion receives no automatic score.
RUBRIC_DIGESTS = {
    "evaluation/quality_rubric.json": "d70b572aaae57bc302f61082f8e855c66f1135851b610d1247179c784b921d6e",
    "translations/review-20261101/assets/quality_rubric.ar.json": "f160743cb85d9888d6ec55a393470c4c2c0e820b32dfafa3a47ed6347e5d42f8",
}
DEFAULT_STUDY = ROOT / "runs/offline-eval-combined-all-trials-20261126"


@lru_cache(maxsize=1)
def native_absence_criteria():
    criteria = {}
    for name, digest in RUBRIC_DIGESTS.items():
        content = (ROOT / name).read_bytes()
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError("The communication rubric changed and needs review.")
        for entry in json.loads(content)["criteria"]:
            criteria.setdefault(entry["id"], []).append({k: entry[k] for k in ("scope", "scores")})
    return criteria


def absence_evidence(packet):
    if packet.get("purpose") != "all_trials_independent_review":
        return ()
    evidence = packet.get("evidence", {})
    if not isinstance(evidence, dict) or any(not isinstance(v, dict) for v in evidence.values()):
        return ()
    ending = evidence.get("termination", {})
    if ending.get("kind") != "execution_termination" or ending.get("termination") != "agent_error":
        return ()
    counts = ending.get("observed_usage", {})
    if not isinstance(counts, dict) or any(type(counts.get(key)) is not int or counts[key] != 0
           for key in ("agent_steps", "tool_calls", "user_turns")):
        return ()

    attempt = evidence.get("terminal-action", {})
    count = attempt.get("tool_call_count")
    text = attempt.get("nonempty_free_text")
    calls = attempt.get("tool_calls")
    if (attempt.get("kind") != "last_attempted_action" or type(count) is not int or count < 0
            or type(text) is not bool or not isinstance(calls, list) or len(calls) != count
            or not (count or text) or attempt.get("status") or attempt.get("omitted_tool_call_count", 0) != 0):
        return ()
    if any(not isinstance(call, dict) for call in calls):
        return ()
    if "attempted_text" in attempt and (not isinstance(attempt["attempted_text"], str)
                                       or bool(attempt["attempted_text"].strip()) != text):
        return ()
    ids = ["termination", "terminal-action"]
    if "delivery" in attempt:
        if attempt["delivery"] != "Attempted output, not accepted customer communication.":
            return ()
    else:
        contract = evidence.get("action-contract", {})
        if contract.get("kind") != "action_contract" or not ending.get("error"):
            return ()
        ids.append("action-contract")
    if "accepted-response" in evidence:
        accepted = evidence["accepted-response"]
        if accepted.get("kind") != "recorded_accepted_final_response" or accepted.get("response", True) not in (None, ""):
            return ()
        if accepted.get("response") == "" and (packet.get("domain") != "government" or "action-contract" not in ids):
            return ()
        ids.append("accepted-response")
    if "omissions" in evidence:
        return ()
    if "trace-unavailable" in evidence:
        if evidence["trace-unavailable"].get("status") != "Ordered trace unavailable":
            return ()
        ids.append("trace-unavailable")
    for key, event in evidence.items():
        kind = event.get("kind")
        if kind in {"session_boundary", "export_limitations", "assistant_message", "final", "ask_user",
                    "user_reply", "tool_call", "tool_result", "commit", "effect"}:
            return ()
        if kind == "recorded_accepted_final_response" and key != "accepted-response":
            return ()
        if not (key.startswith("event-") or "seq" in event):
            continue
        if event.get("delivered") is True:
            return ()
        if kind == "message" and event.get("role") == "user" and event.get("actor") in (None, "user"):
            continue
        if kind == "agent_error" and event.get("actor") in (None, "runtime"):
            ids.append(key)
            continue
        if kind == "termination" and event.get("actor") == "runtime" and event.get("status") == "agent_error":
            ids.append(key)
            continue
        return ()
    return tuple(ids)


def communication_zeros(packet):
    """Map the applicable native quality criteria to evidence for a zero."""
    citations = absence_evidence(packet)
    if not citations:
        return {}
    definitions = native_absence_criteria()
    return {key: citations for key, spec in packet.get("quality", {}).items()
            if spec in definitions.get(key, ())}


def audit(study_directory):
    findings = []
    totals = Counter()
    for row in study.load_rows(study_directory):
        if not row.get("packet_sha256"):
            continue
        cohort = row["cohort"]
        totals[cohort] += 1
        packet = study.load_packet(study_directory, row)
        for criterion, ids in communication_zeros(packet).items():
            findings.append((row["run_id"], cohort, criterion, 0, json.dumps(ids)))
    return totals, findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    parser.add_argument("--write-report", action="store_true",
                        help="Save a separate cross-check CSV in the study reports folder.")
    args = parser.parse_args(argv)
    totals, findings = audit(args.study)
    for cohort, total in sorted(totals.items()):
        selected = [row for row in findings if row[1] == cohort]
        counts = Counter(row[2] for row in selected)
        print(f"{cohort}: {len({row[0] for row in selected})}/{total} eligible trials; "
              + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    if args.write_report:
        dest = args.study / "reports" / "communication-absence-v1.csv"
        dest.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile("w", dir=dest.parent, newline="", encoding="utf-8", delete=False) as out:
            writer = csv.writer(out)
            writer.writerow(("run_id", "cohort", "criterion", "audit_score", "evidence_ids"))
            writer.writerows(findings)
        Path(out.name).replace(dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
