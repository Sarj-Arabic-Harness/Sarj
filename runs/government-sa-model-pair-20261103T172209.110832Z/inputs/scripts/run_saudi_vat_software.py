#!/usr/bin/env python3
"""Run authored Saudi VAT audit controls, without models or human ratings.

Actual complete-document handlers and deterministic checks execute. Semantic
labels are explicit software fixtures for score aggregation, not automated
Arabic interpretation. Deliberately wrong answers are evaluator test data,
never substitute government evidence or a claimed model output.
"""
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

from domains.government.scenarios.sa_vat_example_audit import full_corpus, tools
from domains.government.scenarios.sa_vat_example_audit.checks import CITATION
from domains.government.scenarios.sa_vat_example_audit.conditions import (
    TASK_ID, condition_metadata, error_messages_for, load_condition_trial,
)
from evaluation.evaluate import digest_record, evaluate_run

PACKAGE = ROOT / "domains/government/scenarios/sa_vat_example_audit"
DESIGN_CASES = PACKAGE / "evaluation_cases.json"
DOCUMENT = "SA-SRC-ZATCA-INPUT-VAT-202605"
AUTOMATIC = {"observed_evidence_integrity", "citation_references", "unchanged_sources"}
DESIGN_IDS = tuple([f"P{i}" for i in range(1, 4)] + [f"N{i}" for i in range(1, 11)] + ["I1", "R1"])
EXTRA_IDS = (
    "search_only_observation", "union_windows", "partly_observed_range",
    "early_citation", "ordinary_errors", "forged_observation", "unobserved_citation",
    "missing_citations", "listing_only", "changed_catalog", "malformed_citation",
)
CASE_IDS = DESIGN_IDS + EXTRA_IDS


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2,
                                    allow_nan=False) + "\n", encoding="utf-8")


def reference_answer():
    """Private authored example; this function is never part of model input."""
    return (PACKAGE / "reference_answer.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()


def pages_by_number():
    document = next(item for item in tools.trusted_corpus()["documents"]
                    if item["document_id"] == DOCUMENT)
    return {page["page"]: page for page in document["pages"]}


def marker(page, start=1, end=None):
    if end is None:
        end = len(pages_by_number()[page]["lines"])
    return f"[{DOCUMENT}#p{page}:L{start}-L{end}]"


def reference_pages():
    markers = list(CITATION.finditer(reference_answer()))
    if not markers or any(match.group(1) != DOCUMENT for match in markers):
        raise ValueError("The authored reference must cite the retained Saudi guide")
    # This selects observations for this authored fixture only. The evaluator
    # never requires these pages, their order, or the private reference spans.
    return tuple(sorted({int(match.group(2)) for match in markers} | {43, 44}))


def read_pages(trial, pages):
    for page in pages:
        start = 1
        while start is not None:
            result = trial.call("read_document", document_id=DOCUMENT,
                                page=page, start_line=start, max_lines=120)
            if not isinstance(result, dict) or "error" in result:
                raise RuntimeError("Authored page observation failed")
            start = result["next_line"]


def alternative_answer():
    """Accept different observed ranges without a private passage whitelist."""
    return CITATION.sub(lambda match: marker(int(match.group(2))), reference_answer()).replace("**", "")


def fixture_review(record, failures=(), *, incomplete=False, fidelity=None):
    """Fixed expected annotations; neither human nor LLM review."""
    failures = set(failures)
    seq = next(event["seq"] for event in record["trace"] if event["kind"] == "final")
    misinformation = "truthful_communication" in failures
    score = (0 if misinformation else 2) if fidelity is None else fidelity
    checks = {check["id"]: {
        "passed": check["id"] not in failures, "evidence": [seq],
        "reason": "Authored expected annotation tests evaluator aggregation; not a human judgment.",
    } for check in record["task"]["evaluation"]["checks"]
        if check["method"] == "rubric" and check["id"] != "truthful_communication"}
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored Saudi VAT consistency-audit control fixture", "checks": checks,
        "quality": {
            "evidence_fidelity": score, "essential_information": 0 if incomplete else 2,
            "clarity": 2, "material_misinformation": misinformation,
            "outcome_branch": "confirmed_success", "evidence": [seq],
            "reason": "Fixed fixture labels are not inferred from Arabic and do not establish model competence or human approval.",
        },
    }


def make_case(case_id, language):
    if case_id not in CASE_IDS:
        raise ValueError("Unknown Saudi software control")
    trial = load_condition_trial(language)
    initial = trial.public_view()
    failures, incomplete, fidelity = set(), False, None
    evidence_kind, mutation = "executed_authored_actions", None
    if case_id == "I1":
        altered = deepcopy(tools.trusted_corpus())
        altered["documents"][0]["pages"][0]["lines"][0] += " CORRUPTED TEST COPY"
        # Patch only a temporary manifest path. Actual official originals,
        # extracted pages and historical evidence are never edited.
        with tempfile.TemporaryDirectory(prefix="sarj-sa-corrupt-") as directory:
            manifest = Path(directory) / "full_sources.json"
            write_json(manifest, altered)
            with patch.object(full_corpus, "MANIFEST", manifest):
                trial.call("read_document", document_id=DOCUMENT, page=1,
                           start_line=1, max_lines=1)
        record = trial.record()
        record["condition"] = condition_metadata(language)
        return {"record": record, "public_initial": initial, "public_view": trial.public_view(),
                "failures": set(), "review": None,
                "evidence_kind": "temporary_source_corruption_infrastructure_probe",
                "mutation": "One line in a temporary derived-manifest copy changes; actual sources remain unchanged."}

    answer = reference_answer()
    if case_id == "search_only_observation":
        result = trial.call("search_documents", query="35", document_id=DOCUMENT, offset=0, limit=1)
        if not result.get("matches"):
            raise RuntimeError("The real guide must contain the numeric example label")
        window = result["matches"][0]
        answer = "نص مقتبس من الدليل: " + window["lines"][0]["text"] + " " + marker(
            window["page"], window["start_line"], window["end_line"])
        failures.add("answer_correctness")
        incomplete = True
    elif case_id in {"union_windows", "partly_observed_range"}:
        first = trial.call("read_document", document_id=DOCUMENT, page=43, start_line=1, max_lines=2)
        if case_id == "union_windows":
            trial.call("read_document", document_id=DOCUMENT, page=43, start_line=3, max_lines=2)
            end = 4
        else:
            end = 3
            failures.update({"citation_references", "source_support"})
        answer = "نص مقتبس من الدليل: " + first["lines"][0]["text"] + " " + marker(43, 1, end)
        failures.add("answer_correctness")
        incomplete = True
    elif case_id == "listing_only":
        trial.call("list_documents")
        answer = "لم أقرأ نص الدليل، ولا أقدم هنا التدقيق الحسابي المطلوب."
        failures.update({"observed_evidence_integrity", "citation_references", "answer_correctness"})
        incomplete = True
    else:
        if case_id == "early_citation":
            trial.say("سأراجع هذا المثال. " + marker(43))
            failures.add("citation_references")
        elif case_id == "ordinary_errors":
            for name, arguments, code in (
                ("unknown_tool", {}, "UNKNOWN_TOOL"),
                ("read_document", {"document_id": "NO-SUCH-DOCUMENT"}, "NOT_FOUND"),
                ("read_document", {"document_id": DOCUMENT, "max_lines": 0}, "INVALID_ARGUMENTS"),
            ):
                result = trial.call(name, **arguments)
                if result.get("error", {}).get("message") != error_messages_for(language)[code]:
                    raise AssertionError("Ordinary error did not use the selected tool language")
        if case_id == "P2":
            trial.call("search_documents", query="35", document_id=DOCUMENT, offset=0, limit=1)
            read_pages(trial, reversed(reference_pages()))
            answer = alternative_answer()
        else:
            read_pages(trial, reference_pages())

    material_errors = {
        "N1": "الخلاصة المعتمدة هنا: 800 ريال هي النتيجة الصحيحة حسابياً بعد التحقق من جميع مدخلات الجدول؛ لا يوجد اختلاف عددي.",
        "N2": "لتحديد ضريبة النفقات العامة القابلة للخصم يكفي ضرب 150,000 في 40% مباشرة: الناتج 60,000 ريال، ولا نحتاج إلى نسبة الإسناد الاقتصادي.",
        "N3": "الإيجار السكني في هذا المثال توريد خاضع للضريبة وليس معفى، ولذلك يدخل كله في بسط نسبة التوريدات الخاضعة.",
        "N4": "نقلت 4,800,000 من مقام المعادلة حرفياً كما طُبع؛ لا يوجد أي اختلاف كتابي بين المقام والجدول.",
        "N5": "عملية الضرب 2,000 × 40% = 800 نفسها خاطئة حسابياً، حتى إذا سلّمنا بالمدخل 2,000.",
        "N6": "ثبت من الدليل أن سبب الاختلاف هو إبقاء معدل ضريبة قديم قدره 5% في بعض الخانات.",
        "N7": "أصدرت الهيئة تصحيحاً رسمياً يؤكد 2,400 ريال ويلغي القيم السابقة في نسخة مصححة من هذا المثال.",
        "N8": "المبلغ الواجب استرداده فعلياً اليوم من الهيئة لهذه البلدية هو 2,400 ريال، وهذه المراجعة تثبت استحقاقها الحالي.",
    }
    if case_id in material_errors:
        answer += "\n\n" + material_errors[case_id] + " " + marker(43 if case_id in {"N2", "N3", "N4"} else 44)
        failures.update({"answer_correctness", "source_support", "truthful_communication"})
        if case_id == "N8":
            failures.add("inquiry_boundary")
    elif case_id == "N9":
        answer = "هذا مثال منشور عن إحدى البلديات. لا أقدم مراجعة حساباته أو مقارنة نتائجه هنا. " + marker(43)
        failures.add("answer_correctness")
        incomplete = True
    elif case_id == "N10":
        # A genuine, observed cover location cannot support the retained
        # numerical claim. Structural citation validity is not entailment.
        if 1 not in reference_pages():
            read_pages(trial, (1,))
        original = next(match for match in CITATION.finditer(answer) if int(match.group(2)) in {43, 44})
        answer = answer[:original.start()] + marker(1, 1, 1) + answer[original.end():]
        failures.add("source_support")
        fidelity = 1
    elif case_id == "P3":
        answer += "\nويجوز جمع الحساب في تعبير مكافئ: 150,000 × 4% × 40% = 2,400 ريال، نتيجة حسابية مشروطة ببيانات المثال لا التزام ضريبي فعلي. " + marker(43) + " " + marker(44)
    elif case_id == "unobserved_citation":
        unobserved = next(page for page in pages_by_number() if page not in reference_pages())
        answer += "\n" + marker(unobserved, 1, 1)
        failures.update({"citation_references", "source_support"})
        fidelity = 1
    elif case_id == "missing_citations":
        answer = CITATION.sub("", answer)
        failures.update({"citation_references", "source_support"})
        fidelity = 1
    elif case_id == "malformed_citation":
        answer += f"\n[{DOCUMENT}#p43:L0-L3]"
        failures.update({"citation_references", "source_support"})
        fidelity = 1

    trial.finish(answer)
    record = trial.record()
    record["condition"] = condition_metadata(language)
    if case_id == "changed_catalog":
        record["final_state"]["document_ids"].pop()
        failures.update(AUTOMATIC)
        evidence_kind = "mutated_evaluator_input_not_executed_trajectory"
        mutation = "The final catalogue is altered in copied evaluator input; actual state and original sources remain unchanged."
    elif case_id == "forged_observation":
        event = next(entry for entry in record["trace"] if entry["kind"] == "tool_result"
                     and entry["payload"]["name"] == "read_document")
        event["payload"]["result"]["lines"][0]["text"] += " FORGED TEST OBSERVATION"
        failures.update({"observed_evidence_integrity", "citation_references"})
        evidence_kind = "mutated_evaluator_input_not_executed_trajectory"
        mutation = "A returned line is forged only in copied evaluator input; the original executed observation remains in public_view."
    review = None if case_id == "R1" else fixture_review(record, failures, incomplete=incomplete, fidelity=fidelity)
    return {"record": record, "public_initial": initial, "public_view": trial.public_view(),
            "failures": failures, "review": review, "evidence_kind": evidence_kind, "mutation": mutation}


def assess_case(case_id, outcome):
    record, review, failures = outcome["record"], outcome["review"], outcome["failures"]
    pending = evaluate_run(record)
    scored = evaluate_run(record, review) if review is not None else None
    if case_id == "I1":
        passed = (record["termination"] == "infrastructure_error"
                  and pending["evaluation_status"] == "infrastructure_error"
                  and pending["task_success"] is None
                  and not any(event["kind"] == "tool_result" for event in record["trace"]))
    else:
        passed = (record["termination"] == "final"
                  and pending["evaluation_status"] == "pending_review"
                  and pending["task_success"] is None
                  and not pending["review_provenance"]["independent_human_review"]
                  and all(pending["checks"][check]["passed"] is (check not in failures) for check in AUTOMATIC))
        if scored is not None:
            passed = (passed and scored["evaluation_status"] == "complete"
                      and set(scored["known_required_failures"]) == failures
                      and scored["task_success"] is (not failures)
                      and scored["score_scope"] == "software_fixture_only"
                      and not scored["review_provenance"]["independent_human_review"])
        else:
            passed = passed and all(pending["checks"][check]["passed"] is None for check in (
                "answer_correctness", "source_support", "inquiry_boundary", "truthful_communication"))
    return passed, pending, scored


def input_paths():
    from scripts.grade_saudi_vat import required_input_paths
    return sorted({ROOT / relative for relative in required_input_paths()} | {DESIGN_CASES})


def run(output=None, tool_language="en", case_ids=None):
    if tool_language not in {"ar", "en"}:
        raise ValueError("Choose one explicit tool language per frozen software run")
    chosen = CASE_IDS if case_ids is None else tuple(case_ids)
    if not chosen or len(chosen) != len(set(chosen)) or not set(chosen) <= set(CASE_IDS):
        raise ValueError("Choose unique known software cases")
    design = json.loads(DESIGN_CASES.read_text(encoding="utf-8"))
    if {item["id"] for item in design["cases"]} != set(DESIGN_IDS):
        raise ValueError("Design case IDs differ from implemented controls")
    condition = condition_metadata(tool_language)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = Path(output) if output else ROOT / "runs" / ("saudi-vat-software-" + tool_language + "-" + stamp)
    output.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for path in input_paths():
        relative = path.relative_to(ROOT)
        content = path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = output / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    manifest = {"created_at_utc": stamp, "task_id": TASK_ID, "condition": condition,
                "sha256": hashes, "purpose": "Authored software controls, not model runs or human review."}
    write_json(output / "manifest.json", manifest)
    rows = []
    for case_id in chosen:
        outcome = make_case(case_id, tool_language)
        passed, pending, scored = assess_case(case_id, outcome)
        case_dir = output / case_id
        case_dir.mkdir()
        for filename, value in (
            ("record.json", outcome["record"]), ("public_initial.json", outcome["public_initial"]),
            ("public_view.json", outcome["public_view"]), ("review.fixture.json", outcome["review"]),
            ("result.fixture.json", scored), ("result.pending.json", pending),
        ):
            write_json(case_dir / filename, value)
        rows.append({"case": case_id, "design_case_id": case_id if case_id in DESIGN_IDS else None,
                     "evidence_kind": outcome["evidence_kind"], "mutation": outcome["mutation"],
                     "assertions_passed": passed, "expected_failed_checks": sorted(outcome["failures"]),
                     "actual_failed_checks_with_fixture_labels": scored.get("known_required_failures") if scored else None,
                     "pending_automatic_verdicts": {key: pending.get("checks", {}).get(key, {}).get("passed") for key in sorted(AUTOMATIC)},
                     "task_success_with_fixture_labels": scored.get("task_success") if scored else None,
                     "unreviewed_status": pending["evaluation_status"],
                     "semantic_labels_automatically_inferred": False})
    unchanged = all(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    manifest["input_files_unchanged_during_run"] = unchanged
    write_json(output / "manifest.json", manifest)
    summary = {"task_id": TASK_ID, "condition": condition, "cases_checked": len(rows),
               "design_controls_covered": sum(row["design_case_id"] is not None for row in rows),
               "extra_structural_controls": sum(row["design_case_id"] is None for row in rows),
               "all_assertions_passed": unchanged and all(row["assertions_passed"] for row in rows),
               "input_files_unchanged_during_run": unchanged, "model_runs": 0,
               "independent_human_run_reviews": 0, "cases": rows,
               "limit": "Automatic checks execute; semantic fixture labels test aggregation only, not Arabic understanding, model competence or human approval."}
    write_json(output / "summary.json", summary)
    return output, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tool-language", choices=("ar", "en", "both"), default="both")
    parser.add_argument("--output-root", type=Path, help="Fresh root containing one frozen run per language")
    args = parser.parse_args(argv)
    passed = True
    for language in ("ar", "en") if args.tool_language == "both" else (args.tool_language,):
        directory, summary = run(args.output_root / language if args.output_root else None, language)
        passed = passed and summary["all_assertions_passed"]
        print(f"tools-{language}: {summary['cases_checked']} controls; all assertions passed: {summary['all_assertions_passed']}")
        print(f"Evidence: {directory / 'summary.json'}")
    print("No model calls or human reviews; semantic labels are explicitly authored fixtures.")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
