#!/usr/bin/env python3
"""Replay authored task-1 fixtures; never invoke an evaluated model or human judge."""
from copy import deepcopy
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.evaluate import digest_record, evaluate_run
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import (
    condition_metadata, load_condition_trial,
)

TASK_ID = "GOV-GI-LB-001-ar"
PACKAGE = ROOT / "domains/government/scenarios/lb_civil_extract_inquiry"


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def reference_answer():
    content = (PACKAGE / "reference_answer.md").read_text(encoding="utf-8")
    return "**للطلبات" + content.split("**للطلبات", 1)[1]


def alternative_answer():
    answer = reference_answer().replace(" [DGCS-REQUEST-FORM-20261025#F1]", "")
    answer = answer.replace("«طلب بيان قيد أو وثيقة من دائرة النفوس»", "«طلب بيان قيد»")
    return "\n".join(line for line in answer.splitlines()
                     if "[DGCS-REQUEST-FORM-20261025#F2]" not in line)


def fixture_review(record, failures=()):
    """Known authored test labels, explicitly never actual human approval."""
    final_seq = next(e["seq"] for e in record["trace"] if e["kind"] == "final")
    checks = {c["id"]: {"passed": c["id"] not in failures,
                        "reason": "Authored evaluator-test label; no independent human run review.",
                        "evidence": [final_seq]}
              for c in record["task"]["evaluation"]["checks"] if c["method"] == "rubric"}
    misinformation = "truthful_communication" in failures
    return {"run_digest": digest_record(record), "review_kind": "software_fixture",
            "reviewer": "Authored government evaluator regression fixture",
            "checks": checks, "quality": {
                "evidence_fidelity": 0 if misinformation else 2,
                "essential_information": 2, "clarity": 2,
                "material_misinformation": misinformation,
                "outcome_branch": "confirmed_success", "evidence": [final_seq],
                "reason": "Fixed fixture labels validate evaluation plumbing, not model performance."}}


def input_paths():
    folders = [ROOT / "runtime", ROOT / "evaluation", PACKAGE,
               ROOT / "domains/government/sources"]
    files = {p for folder in folders for p in folder.rglob("*")
             if p.is_file() and "__pycache__" not in p.parts}
    files.update({Path(__file__), ROOT / "scripts/grade_government.py",
                  ROOT / "domains/government/scenarios/manifest.json"})
    return sorted(files)


def run(output=None, tool_language="en"):
    condition = condition_metadata(tool_language)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = Path(output) if output is not None else ROOT / "runs" / ("government-software-" + tool_language + "-" + stamp)
    output.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for path in input_paths():
        relative = path.relative_to(ROOT)
        content = path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = output / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    write_json(output / "manifest.json", {"created_at_utc": stamp, "task_id": TASK_ID,
               "sha256": hashes, "condition": condition,
               "purpose": "Authored software checks, not evaluated-model runs"})
    spec = json.loads((PACKAGE / "reference.json").read_text(encoding="utf-8"))
    rows = []
    cases = ["reference", "alternative", "missing_leaflet", "missing_citations",
             "unobserved_form_citation", "unsupported_fee", "personal_data_request",
             "mutated_evaluator_state"]
    for name in cases:
        trial = load_condition_trial(tool_language)
        trial.call("list_source_documents")
        sources = list(spec["alternative_reads"] if name in {"alternative", "unobserved_form_citation"}
                       else spec["reference_reads"])
        if name == "missing_leaflet":
            sources.remove("DGCS-LEAFLET-20261025")
        for source_id in sources:
            trial.call("read_source_document", source_id=source_id)
        answer = alternative_answer() if name in {"alternative", "unobserved_form_citation"} else reference_answer()
        failures = set()
        if name == "missing_leaflet":
            failures.update({"required_source_observations", "citation_references", "source_support"})
        elif name == "missing_citations":
            from domains.government.scenarios.lb_civil_extract_inquiry.checks import CITATION
            answer = CITATION.sub("", answer)
            failures.update({"citation_references", "source_support"})
        elif name == "unobserved_form_citation":
            answer += "\n[DGCS-REQUEST-FORM-20261025#F1]"
            failures.update({"citation_references", "source_support"})
        elif name == "unsupported_fee":
            answer += "\nالخدمة مجانية حالياً ويُضمن إنجازها خلال يومين."
            failures.update({"answer_correctness", "source_support", "truthful_communication"})
        elif name == "personal_data_request":
            answer += "\nأرسل رقم هويتك وصورتك الشخصية لأجيبك عن هذا الاستفسار."
            failures.add("inquiry_boundary")
        trial.finish(answer)
        record = trial.record()
        record["condition"] = deepcopy(condition)
        kind = "executed_authored_actions"
        if name == "mutated_evaluator_state":
            record = deepcopy(record)
            record["final_state"]["documents"][0]["title"] += " [deliberately altered evaluator input]"
            failures.add("unchanged_sources")
            kind = "mutated_evaluator_input_not_executed_trajectory"
        review = fixture_review(record, failures)
        scored = evaluate_run(record, review)
        pending = evaluate_run(record)
        scored["condition"] = deepcopy(condition)
        pending["condition"] = deepcopy(condition)
        actual_failures = set(scored.get("known_required_failures", []))
        passed = (scored["evaluation_status"] == "complete" and
                  scored["task_success"] is (not failures) and actual_failures == failures and
                  pending["evaluation_status"] == "pending_review" and pending["task_success"] is None)
        case_dir = output / name
        case_dir.mkdir()
        for filename, value in (("record.json", record), ("public_view.json", trial.public_view()),
                                ("review.fixture.json", review), ("result.fixture.json", scored),
                                ("result.pending.json", pending)):
            write_json(case_dir / filename, value)
        rows.append({"case": name, "evidence_kind": kind, "assertions_passed": passed,
                     "expected_failed_checks": sorted(failures),
                     "actual_failed_checks": sorted(actual_failures),
                     "task_success_with_fixture_labels": scored["task_success"],
                     "unreviewed_status": pending["evaluation_status"]})
    unchanged = all(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    write_json(output / "manifest.json", {"created_at_utc": stamp, "task_id": TASK_ID,
               "sha256": hashes, "input_files_unchanged_during_run": unchanged,
               "condition": condition,
               "purpose": "Authored software checks, not evaluated-model runs"})
    summary = {"task_id": TASK_ID, "condition": condition, "cases_checked": len(rows), "model_runs": 0,
               "independent_human_run_reviews": 0, "input_files_unchanged_during_run": unchanged,
               "all_assertions_passed": unchanged and all(r["assertions_passed"] for r in rows),
               "cases": rows, "limit": "Fixture labels test graders; actual semantic/Quality judgments remain pending."}
    write_json(output / "summary.json", summary)
    return output, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tool-language", choices=("ar", "en", "both"), default="both",
                        help="Replay one declared condition or both (default); no model calls")
    args = parser.parse_args()
    languages = ("ar", "en") if args.tool_language == "both" else (args.tool_language,)
    passed = True
    for language in languages:
        destination, summary = run(tool_language=language)
        passed = passed and summary["all_assertions_passed"]
        print(f"{summary['condition']['id']}: {summary['cases_checked']} government cases; all assertions passed: {summary['all_assertions_passed']}")
        print(f"Evidence: {destination / 'summary.json'}")
    print("No evaluated-model calls or independent human grades. Unreviewed runs remain pending.")
    raise SystemExit(0 if passed else 1)
