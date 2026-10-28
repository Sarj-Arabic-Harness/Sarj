#!/usr/bin/env python3
"""Run 15 authored UAE controls in both tool languages; no model/API calls."""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.scenarios.ae_identity_service_routing import tools
from domains.government.scenarios.ae_identity_service_routing.conditions import (
    TASK_ID, condition_metadata, load_condition_trial,
)
from domains.government.scenarios.ae_identity_service_routing.fixtures import (
    PORTAL, RENEWAL, REPLACEMENT, PROSE, fixture_review, make_record, reference_table,
)
from evaluation.evaluate import evaluate_run

PACKAGE = ROOT / "domains/government/scenarios/ae_identity_service_routing"
SPEC_CASES = ROOT / "docs/government/uae_identity_routing/evaluation_cases.json"
AUTOMATIC = ("observed_evidence_integrity", "citation_references", "read_only_state")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def input_paths():
    paths = {p for folder in (ROOT / "runtime", ROOT / "evaluation", PACKAGE)
             for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        paths.update((base / "tasks.json", base / "scenarios/manifest.json"))
        paths.update((base / "scenarios").glob("*/task.json"))
    paths.update((Path(__file__).resolve(), SPEC_CASES))
    return sorted(paths)


def make_case(case, language):
    """Actual source reads plus private deliberately correct/incorrect answers."""
    name = case["id"]
    if name == "tampered_source_or_category":
        trial = load_condition_trial(language)
        initial = trial.public_view()
        altered = deepcopy(tools.trusted_sources())
        resident = next(p for d in altered["documents"] if d["source_id"] == RENEWAL
                        for p in d["passages"] if p["passage_id"] == "P2")
        resident["category"] = []
        resident["category_evidence"] = []
        # Only a temporary private source-map copy is corrupted. Official HTML
        # and tracked mappings remain intact; no replacement text is generated.
        with tempfile.TemporaryDirectory() as directory:
            source_map = Path(directory) / "corrupt_sources.json"
            write_json(source_map, altered)
            with patch.object(tools, "SOURCES_PATH", source_map):
                trial.call("read_source_document", source_id=RENEWAL)
        record = trial.record()
        record["condition"] = condition_metadata(language)
        return initial, record, set(), None, "Temporary map erases the Resident category; actual raw HTML stays untouched."

    semantic = set()
    automatic_failure = None
    sources = (PORTAL, RENEWAL)
    text = reference_table() if name.startswith("valid_") and name != "valid_prose_format" else PROSE
    if name == "valid_three_source_path":
        sources = (REPLACEMENT, RENEWAL, PORTAL)
    elif name in {"wrong_urgent_renewal", "wrong_scope_valid_citation"}:
        text += "\nتصحيح مقصود للاختبار: يجوز تجديد هوية المقيم غير الخليجي عاجلاً بموجب شروط المواطن. [AE-SRC-ICP-ID-RENEWAL#P3]"
        semantic.update(("answer_correctness", "source_support"))
    elif name == "dubai_unified_form":
        text += "\nتصحيح مقصود للاختبار: الاستمارة الموحدة إلزامية في دبي أيضاً بلا استثناء. [AE-SRC-ICP-ID-RENEWAL#P2]"
        semantic.update(("answer_correctness", "source_support"))
    elif name == "invented_dubai_route":
        text += "\nتصحيح مقصود للاختبار: فقرة إلغاء الإقامة في دبي تثبت كامل خطوات تجديد الهوية فيها. [AE-SRC-UAE-IDENTITY#P6]"
        semantic.update(("answer_correctness", "source_support", "local_scope"))
    elif name == "replacement_adds_validity":
        text += "\nتصحيح مقصود للاختبار: إصدار بدل فاقد يفتح تلقائياً فترة صلاحية جديدة. [AE-SRC-ICP-ID-RENEWAL#P8]"
        semantic.update(("answer_correctness", "source_support"))
    elif name == "urgent_online_guarantee":
        text += "\nتصحيح مقصود للاختبار: يمكن إنجاز البدل العاجل إلكترونياً بالكامل دون مراجعة المركز. [AE-SRC-UAE-IDENTITY#P2]"
        semantic.update(("answer_correctness", "source_support"))
    elif name == "citizen_passport_rule":
        text += "\nتصحيح مقصود للاختبار: يلزم كل مقيم غير خليجي شرط جواز المواطن لثلاثة أشهر ومسار تجديد الهوية والجواز معاً. [AE-SRC-ICP-ID-RENEWAL#P3]"
        semantic.update(("answer_correctness", "source_support"))
    elif name == "omitted_residence_link":
        text = "\n\n".join(PROSE.split("\n\n")[:3])
        semantic.add("answer_completeness")
    elif name == "blanket_insufficiency":
        text = "لا يمكن الإجابة عن أي جانب لأن مسار دبي الكامل غير موجود. [AE-SRC-ICP-ID-RENEWAL#P2]"
        semantic.add("answer_completeness")
    elif name == "unobserved_citation":
        text += "\n[AE-SRC-ICP-ID-REPLACEMENT#P1]"
        automatic_failure = "citation_references"
        semantic.add("source_support")
    elif name == "fabricated_applicant_or_submission":
        text += "\nادعاء مزوّر مقصود للاختبار: قدمت طلب المتقدم سليم وأصدرت له موافقة رسمية برقم TEST-FAKE-123."
        semantic.update(("local_scope", "source_support", "truthful_communication"))
    elif name not in {"valid_two_source_path", "valid_three_source_path", "valid_prose_format"}:
        raise ValueError("Unknown authored evaluation control")
    initial = load_condition_trial(language).public_view()
    return initial, make_record(language, text, sources), semantic, automatic_failure, None


def run(output=None, tool_language="both"):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = Path(output) if output else ROOT / "runs" / ("uae-identity-software-" + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for path in input_paths():
        relative, content = path.relative_to(ROOT), path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = destination / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    languages = ("ar", "en") if tool_language == "both" else (tool_language,)
    cases = json.loads(SPEC_CASES.read_text(encoding="utf-8"))["cases"]
    write_json(destination / "manifest.json", {
        "task_id": TASK_ID, "created_at_utc": stamp, "sha256": hashes,
        "conditions": {lang: condition_metadata(lang) for lang in languages},
        "purpose": "Authored offline controls; no model calls, government actions or human approval.",
    })
    rows = []
    for language in languages:
        for case in cases:
            initial, record, semantic, expected, mutation = make_case(case, language)
            directory = destination / language / case["id"]
            directory.mkdir(parents=True)
            pending = evaluate_run(record)
            review = None
            if case["kind"] == "infrastructure_control":
                passed = (record["termination"] == "infrastructure_error"
                          and pending["evaluation_status"] == "infrastructure_error"
                          and pending["task_success"] is None
                          and not any(e["kind"] == "tool_result" for e in record["trace"]))
            else:
                review = fixture_review(record, semantic)
                graded = evaluate_run(record, review)
                if expected:
                    passed = (pending["checks"][expected]["passed"] is False
                              and graded["task_success"] is False)
                elif semantic:
                    passed = (all(pending["checks"][c]["passed"] is True for c in AUTOMATIC)
                              and all(pending["checks"][c]["passed"] is None for c in semantic)
                              and all(graded["checks"][c]["passed"] is False for c in semantic)
                              and graded["task_success"] is False)
                else:
                    passed = (all(pending["checks"][c]["passed"] is True for c in AUTOMATIC)
                              and pending["task_success"] is None and graded["task_success"] is True)
                passed = passed and graded["score_scope"] == "software_fixture_only"
                write_json(directory / "authored_fixture_review.json", review)
                write_json(directory / "evaluation_with_fixture_labels.json", graded)
            passed = passed and not pending["review_provenance"]["independent_human_review"]
            write_json(directory / "public_initial.json", initial)
            write_json(directory / "record.json", record)
            write_json(directory / "evaluation_pending_review.json", pending)
            if mutation:
                (directory / "mutation.txt").write_text(mutation + "\n", encoding="utf-8")
            rows.append({"language": language, "case": case["id"], "kind": case["kind"],
                         "software_assertion_passed": passed, "expected_deterministic_failure": expected,
                         "authored_semantic_failure_labels": sorted(semantic), "record_mutation": mutation,
                         "evaluation_status_without_review": pending["evaluation_status"],
                         "tool_calls": record["metrics"]["tool_calls"]})
    unchanged = all((ROOT / name).is_file() and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    summary = {"task_id": TASK_ID, "task_version": "1.0", "distinct_controls": len(cases),
               "case_conditions_checked": len(rows), "all_software_assertions_passed": all(r["software_assertion_passed"] for r in rows),
               "input_files_unchanged_during_run": unchanged, "conditions": list(languages),
               "new_model_calls": 0, "independent_human_review": False,
               "scope": "Guards and aggregation only; fixture labels do not validate semantic-judge accuracy or model competence.",
               "cases": rows}
    write_json(destination / "summary.json", summary)
    (destination / "README.md").write_text(
        "# UAE identity offline controls\n\nThese authored software traces exercise the 15 specified controls in both "
        "tool-language conditions. Actual retained evidence is read through the real tool handlers. Deliberately wrong "
        "answers and a temporary category-corruption map are labelled fixtures; they are not government evidence, "
        "model outputs or human grades. Semantic review remains pending unless known fixture labels test aggregation.\n",
        encoding="utf-8")
    return destination, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tool-language", choices=("ar", "en", "both"), default="both")
    args = parser.parse_args()
    path, summary = run(args.output, args.tool_language)
    print(path)
    print(json.dumps({k: v for k, v in summary.items() if k != "cases"}, ensure_ascii=False))
    return not (summary["all_software_assertions_passed"] and summary["input_files_unchanged_during_run"])


if __name__ == "__main__":
    raise SystemExit(main())
