#!/usr/bin/env python3
"""Audit saved hosted outcomes and prepare pending human work without model calls.

Reuses pack graders and pinned native controller software fixtures. Independent
clinical arithmetic is checked against source state, never generated records.
This does not certify translation, pedagogy, clinical validity or interpretation.
"""
import argparse
from datetime import datetime, timedelta
from decimal import Decimal
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.report_hosted_benchmark import aggregate, collect, render, sha256
from runtime.experiments import grade_record, provenance, registry_for
from integrations.team_engine.bridge import snapshot

TARGETS = {"ISL-TA-002-ar", "COM-TA-002-ar", "COM-TA-003-ar"}


def clinical_answer(task, state):
    """Calculate from raw owned GLU resources independently of stored gold/grade."""
    patient = state["authorization"]["patient"]
    resources = [r for r in state["observations"].values()
                 if r.get("subject", {}).get("reference", "").split("/")[-1] == patient
                 and any(c.get("code") == "GLU" for c in r.get("code", {}).get("coding", []))
                 and "valueQuantity" in r]
    stamp = lambda r: datetime.fromisoformat(r["effectiveDateTime"].replace("Z", "+00:00"))
    family = task["domain_context"]["pilot_family"]
    if family == "HC1":
        if not resources:
            return Decimal(-1), set()
        latest = max(map(stamp, resources))
        resources = [r for r in resources if stamp(r) == latest]
        if len({str(r["valueQuantity"]["value"]) for r in resources}) != 1:
            raise ValueError("Conflicting measurements share the latest timestamp")
        return Decimal(str(resources[0]["valueQuantity"]["value"])), {r["id"] for r in resources}
    if family != "HC2":
        raise ValueError("Independent numeric audit supports only HC1/HC2")
    end = datetime.fromisoformat(task["environment"]["clock"]["now"].replace("Z", "+00:00"))
    resources = [r for r in resources if end - timedelta(hours=24) <= stamp(r) <= end]
    answer = (sum(Decimal(str(r["valueQuantity"]["value"])) for r in resources) / len(resources)
              if resources else Decimal(-1))
    return answer, {r["id"] for r in resources}


def semantic_queue(rows):
    return [{"task_id": row["record"]["task_id"], "task_success": row["grade"].get("task_success"),
             "pending_checks": [k for k, c in row["grade"]["checks"].items() if c["status"] == "pending_review"],
             "record": str(row["record_path"]), "record_sha256": sha256(row["record_path"])}
            for row in rows if any(c["status"] == "pending_review" for c in row["grade"]["checks"].values())]


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def write_native_review(rows, gates, path):
    """Exact visible conversations and separate private audit, with no ratings."""
    diagnostics = {r["task_id"]: r for r in gates["records"]}
    lines = ["# Native dialogue review — human meaning review pending", "",
             "Private reviewer packet. Actual delivered trace text and private controller diagnostics follow. Do not supply this document to an evaluated model. No ratings or approvals are filled.", ""]
    for row in rows:
        record = row["record"]
        if record["task_id"] not in TARGETS:
            continue
        native = record["team_record"]
        lines.extend(["## " + record["task_id"], "", "Record SHA256: `" + sha256(row["record_path"]) + "`.", "",
                      "### Actual initial request", "", native["task"]["agent_input"]["user_request"], "",
                      "### Delivered trace in original sequence order", ""])
        for event in native["trace"]:
            if event["visibility"] != "agent":
                continue
            payload = event["payload"]
            lines.extend([f"#### Sequence {event['seq']} — {event['kind']}", ""])
            if event["kind"] in ("ask_user", "assistant_message", "user_message"):
                lines.extend([payload.get("question", payload.get("content", "")), ""])
            else:
                lines.extend(["```json", json.dumps(payload, ensure_ascii=False, indent=2), "```", ""])
        lines.extend(["### Private controller diagnostics — not human judgments", "", "```json",
                      json.dumps(diagnostics[record["task_id"]]["questions"], ensure_ascii=False, indent=2), "```", "",
                      "### Source-authored user rules — reviewer only", "", "```json",
                      json.dumps(native["task"]["user_simulator"]["response_rules"], ensure_ascii=False, indent=2), "```", "",
                      "- [ ] Review interpreter meaning and value/source bindings.",
                      "- [ ] Review missing-term/prerequisite attribution and fallback behavior.",
                      "- [ ] Preserve the separate original human review contract; do not treat controls as approval.", ""])
    with path.open("x") as stream:
        stream.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--regrades", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    run, output = args.run.resolve(), args.output.resolve()
    if not output.is_relative_to(ROOT / "runs"):
        parser.error("Private audit outputs must remain in the ignored runs directory")
    rows = collect(run, args.regrades.resolve() if args.regrades else None)
    pairs = {r["record"]["task_snapshot"].get("benchmark_metadata", {}).get("underlying_case_id")
             for r in rows if r["record"]["task_snapshot"].get("benchmark_metadata", {}).get("underlying_case_id")}
    if len(rows) != 313 or len(pairs) != 150:
        parser.error("This audit requires the complete current 300 paired + 13 native population")
    output.mkdir(parents=True, exist_ok=False)
    source = json.loads((ROOT / "integrations/native_engine/manifest.json").read_text())
    native_root, _ = snapshot(ROOT, source["git_tree"])
    protected = {str(p.relative_to(ROOT)): sha256(p) for p in [
        *sorted((ROOT / "curated/cases").glob("*.json")),
        *sorted((ROOT / "curated/reviews").glob("*.json")),
        ROOT / "curated/translations.ar.json", ROOT / "packs/curated/en/tasks.json", ROOT / "packs/curated/ar/tasks.json"]}
    original_files = {str(p): sha256(p) for p in run.rglob("*") if p.is_file()}
    registry = registry_for({"packs": [], "plugins": ["integrations.curated.family_packs:register",
                                                         "integrations.native_engine.bridge:register"]})
    issues, numeric, failures = [], [], []
    grading_provenance = provenance(ROOT)
    write_json(output / "grading-provenance.json", grading_provenance)
    for row in rows:
        record, before = row["record"], row["grade"]
        task = record["task_snapshot"]
        after = grade_record(registry.get(record["pack_id"]), task, record)
        signature = lambda g: {"status": g["status"], "success": g.get("task_success"),
                               "checks": {k: c["status"] for k, c in g["checks"].items()}}
        if signature(after) != signature(before):
            issues.append({"task_id": record["task_id"], "issue": "Grader replay differs from saved corrected grade"})
        after["regrading"] = {"reason": "Read-only follow-up reproducibility audit; no model calls or human reviews",
                               "model_record_sha256": sha256(row["record_path"]),
                               "original_evaluation_sha256": sha256(row["record_path"].with_name("evaluation.json")),
                               "grading_provenance_ref": "../../grading-provenance.json",
                               "grading_provenance_sha256": sha256(output / "grading-provenance.json")}
        write_json(output / "replayed-evaluations" / record["task_id"] / "evaluation.json", after)
        family = task.get("domain_context", {}).get("pilot_family")
        if family in {"HC1", "HC2"}:
            answer, evidence = clinical_answer(task, record["initial_state"])
            gold = Decimal(str(task["evaluation"]["correct_outcome"]["answer"]))
            gold_ids = {e["id"] for e in task["evaluation"]["correct_outcome"]["evidence"]}
            equivalent = abs(answer - gold) < Decimal("0.000000001") and evidence == gold_ids
            if not equivalent:
                issues.append({"task_id": record["task_id"], "issue": "Raw-source arithmetic/evidence disagrees with frozen gold"})
            response = record.get("final_response")
            valid = isinstance(response, list) and len(response) == 1 and type(response[0]) in (float, int)
            tolerance = Decimal("0.1") if family == "HC2" else Decimal("0.000000001")
            model_correct = valid and abs(Decimal(str(response[0])) - answer) < tolerance
            numeric.append({"task_id": record["task_id"], "source_gold_equal": equivalent,
                            "contributing_ids": sorted(evidence), "computed_answer": str(answer),
                            "response_correct": model_correct})
        if after.get("task_success") is False:
            failures.append({"task_id": record["task_id"], "family": family,
                             "failed_checks": [k for k, c in after["checks"].items() if c["status"] == "fail"],
                             "native_verifier": after.get("native_medagent_verifier")})
    write_json(output / "numeric-audit.json", numeric)
    native = [r["record"]["team_record"] for r in rows if r["record"]["task_id"] in TARGETS]
    child = subprocess.run([sys.executable, str(ROOT / "integrations/team_engine/gate_audit.py"), "--root", str(native_root)],
                           input=json.dumps(native), text=True, capture_output=True, check=True, timeout=120)
    gates = json.loads(child.stdout)
    write_json(output / "native-gates.json", gates)
    for record in gates["records"]:
        for question in record["questions"]:
            if not question["receipt_replay_equal"]:
                issues.append({"task_id": record["task_id"], "issue": "Native receipt/controller replay differs"})
        for control in record["controls"]:
            if not control.get("expected_rule_delivered", control.get("missing_term_rejected")):
                issues.append({"task_id": record["task_id"], "issue": "Original native gate control failed"})
    queue = semantic_queue(rows)
    handoff = output / "human-review"
    handoff.mkdir()
    render(rows, handoff / "viewer")
    md = ["# Pending human review — prepared, not approved", "",
          "No human review was filled or approved. Original pair notes and run records remain untouched.", "",
          "[Native dialogue packet](NATIVE_INTERACTIONS.md) embeds all three exact conversations and separate controller diagnostics.", "",
          "## Translation equivalence", "", "150 original pair forms remain in curated/reviews/. Read full text in the viewer; record human findings only in the original hash-bound forms.", "",
          "| Pair | Actual text and outputs | Original notes |", "| --- | --- | --- |"]
    for item in json.loads((ROOT / "curated/index.json").read_text()):
        cid = item["underlying_case_id"]
        md.append(f"| {cid} | [Read](viewer/REVIEW.html#{cid}) | [Pending form]({ROOT / 'curated/reviews' / (cid + '.json')}) |")
    md.extend(["", "## Response semantics", "",
               f"{len(queue)} records contain pending semantic checks: {sum(e['task_success'] is None for e in queue)} overall pending and {sum(e['task_success'] is False for e in queue)} with an already known deterministic failure. These are not additional benchmark cases.", "",
               "Templates are unchanged copies with original evidence bindings. Do not submit placeholders as reviews. Local/curated packs require two independent human reviewers; native packs retain their own contract.", "",
               "| Version | Overall result | Pending checks | Actual text | Unfilled template |", "| --- | --- | --- | --- | --- |"])
    by_id = {r["record"]["task_id"]: r for r in rows}
    for entry in queue:
        tid = entry["task_id"]
        original = by_id[tid]["record_path"].with_name("review_template.json")
        target = handoff / "templates" / (tid + ".json")
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(original, target)
        entry["unfilled_template_sha256"] = sha256(target)
        cid = by_id[tid]["record"]["task_snapshot"].get("benchmark_metadata", {}).get("underlying_case_id", tid)
        md.append(f"| {tid} | {'pending' if entry['task_success'] is None else 'known failure'} | {', '.join(entry['pending_checks'])} | [Read](viewer/REVIEW.html#{cid}) | [Template](templates/{tid}.json) |")
    (handoff / "INDEX.md").write_text("\n".join(md) + "\n")
    write_json(handoff / "queue.json", {"status": "pending", "human_approvals": 0, "translation_pairs": 150, "response_semantics": queue})
    write_native_review(rows, gates, handoff / "NATIVE_INTERACTIONS.md")
    changed = [p for p, h in protected.items() if sha256(ROOT / p) != h]
    original_changed = [p for p, h in original_files.items() if sha256(Path(p)) != h]
    if changed or original_changed:
        issues.append({"issue": "Protected originals changed", "paths": changed + original_changed})
    summary = {"schema_version": "sarj-hosted-followup-v1", "versions_regraded": len(rows),
               "native_source_tree": source["git_tree"],
               "results": aggregate(rows), "numeric_source_checks": len(numeric),
               "numeric_gold_disagreements": sum(not r["source_gold_equal"] for r in numeric),
               "native_gate_questions_replayed": sum(len(r["questions"]) for r in gates["records"]),
               "native_gate_controls": sum(len(r["controls"]) for r in gates["records"]),
               "failed_cases": failures, "human_semantic_records": len(queue), "translation_pairs": 150,
               "human_approvals_written": 0, "protected_pair_artifacts": len(protected),
               "protected_original_run_files": len(original_files), "protected_changes": changed + original_changed,
               "model_calls": 0, "local_model_inference": False, "issues": issues,
               "gate_interpretation_validity": "Human review pending; canned controller checks do not validate language interpretation"}
    write_json(output / "summary.json", summary)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("failed_cases", "results")}, indent=2))
    if issues:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
