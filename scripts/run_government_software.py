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

from domains.government.scenarios.lb_civil_extract_inquiry import tools

TASK_ID = "GOV-GI-LB-001-ar"
PACKAGE = ROOT / "domains/government/scenarios/lb_civil_extract_inquiry"


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def reference_answer():
    content = (PACKAGE / "reference_answer.md").read_text(encoding="utf-8")
    return "**للطلبات" + content.split("**للطلبات", 1)[1]


def alternative_answer(*, read_form=True):
    """Private authored answer supported by either of two source subsets.

    This is a test answer, not substituted source text or a human validation.
    Page ranges here are private authored fixture choices. They are never
    an allowed-citation list or supplied to the evaluated model.
    """
    form_citation = (page_citation("DGCS-REQUEST-FORM-20261025", 1) if read_form
                     else page_citation("DGCS-ELECTRONIC-20261025", 1))
    p2 = page_citation("DGCS-LEAFLET-20261025", 2)
    p3 = page_citation("DGCS-LEAFLET-20261025", 3)
    civil = page_citation("DGCS-CIVIL-OFFICE-20261025", 1)
    return f"""**للطلبات المقدّمة داخل لبنان:**

للمرة الأولى، يكون الحصول على البيان الإلكتروني في قلم النفوس في مكان القيد. يُستخدم النموذج الجديد، مع توقيع مختار مكان القيد وصورتين شمسيتين مصدّقتين حسب الأصول. يمكن تعبئة النموذج إلكترونياً ثم طباعته، أو طباعته وتعبئته بخط اليد. {p2}

للحصول عليه لاحقاً من مكان السكن، يجب أن تكون قد حصلت سابقاً على بيان إلكتروني من مكان قيدك. يوقّع النموذج الجديد مختار المحلة التي تريد تقديم الطلب فيها، ويُقدّم في قلم النفوس مع صورتين مصدّقتين وبيان إلكتروني سابق أو صورة واضحة عنه. {p2} {p3}

إذا عُدّلت قيودك بعد الإصدار السابق، كالزواج أو الطلاق أو تصحيح القيود، يجب الحصول مجدداً على البيان الإلكتروني من مكان القيد حصراً. وتذكر النشرة أن إصدار البيان الإلكتروني ينجز حصراً في أقلام النفوس. {p3}

نموذج الطلب الرسمي:
https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf
{form_citation}

الرسوم المذكورة في الوثائق: تسرد النشرة طابعين ماليين بقيمة 1,000 ل.ل لكل منهما على الاستدعاء، وطابع مختار بقيمة 1,000 ل.ل، وطابعاً مالياً بقيمة 1,000 ل.ل على البيان. {p3}

أما جدول بيان القيد الإفرادي في صفحة دوائر أقلام النفوس العامة فيذكر طابعاً مالياً بقيمة 100,000 ل.ل على الاستدعاء، وطابع مختار بلا قيمة محددة، وطابعاً مالياً بقيمة 400,000 ل.ل على البيان. هذا الجدول العام ليس النشرة الخاصة بالإصدار الإلكتروني؛ لا أحوّل أرقامه إلى رسم حالي للخدمة الإلكترونية من دون دليل على الانطباق والسريان. {civil}

لذلك لا تكفي هذه المصادر لتأكيد المبلغ المستحق حالياً، ولا أختار أرقاماً من وثائق مختلفة لجمعها في رسم واحد. {p3} {civil}

مدة الإنجاز غير محددة في التعليمات الإلكترونية التي قرأتها، وخانة المدة في جدول بيان القيد الإفرادي فارغة. لا أستطيع تحديد مدة إنجاز اعتماداً على هذه الأدلة. {civil} {p2} {p3}
"""


def page_citation(document_id, page, start=1, end=None):
    document = next(doc for doc in tools.trusted_corpus()["documents"] if doc["document_id"] == document_id)
    selected = next(item for item in document["pages"] if item["page"] == page)
    end = len(selected["lines"]) if end is None else end
    return f"[{document_id}#p{page}:L{start}-L{end}]"


def read_documents(trial, document_ids=None):
    """Authored software trajectory reads complete documents in any chosen order."""
    docs = tools.trusted_corpus()["documents"]
    by_id = {doc["document_id"]: doc for doc in docs}
    chosen = list(by_id) if document_ids is None else document_ids
    for document_id in chosen:
        for page in by_id[document_id]["pages"]:
            start = 1
            while start is not None:
                observed = trial.call("read_document", document_id=document_id,
                                      page=page["page"], start_line=start, max_lines=120)
                if not isinstance(observed, dict) or "error" in observed:
                    raise RuntimeError("Authored full-document read failed")
                start = observed["next_line"]


def fixture_review(record, failures=(), *, missing_information=False):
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
                "essential_information": 0 if missing_information else 2, "clarity": 2,
                "material_misinformation": misinformation,
                "outcome_branch": "confirmed_success", "evidence": [final_seq],
                "reason": "Fixed fixture labels validate evaluation plumbing, not model performance."}}


def input_paths():
    from scripts.grade_government import required_input_paths
    return sorted(ROOT / relative for relative in required_input_paths())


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
    rows = []
    cases = ["reference", "alternative_no_intro", "alternative_no_form", "missing_leaflet",
             "listing_only", "nonreference_passage", "snippets_only", "union_read_windows",
             "partly_observed_range", "unread_range", "forged_location", "missing_citations",
             "wrong_claim_valid_citation", "early_public_citation", "personal_data_request",
             "mutated_evaluator_state", "omitted_returned_line", "ordinary_error_retry"]
    electronic = "DGCS-ELECTRONIC-20261025"
    all_ids = [doc["document_id"] for doc in tools.trusted_corpus()["documents"]]
    for name in cases:
        trial = load_condition_trial(tool_language)
        failures = set()
        answer, sources, missing_information = reference_answer(), all_ids, False
        limited = {"nonreference_passage", "snippets_only", "union_read_windows",
                   "partly_observed_range", "unread_range", "forged_location"}
        if name == "alternative_no_intro":
            sources = [doc for doc in all_ids if doc != electronic]
            answer = alternative_answer()
        elif name == "alternative_no_form":
            sources = [doc for doc in all_ids if doc != "DGCS-REQUEST-FORM-20261025"]
            answer = alternative_answer(read_form=False)
        elif name == "missing_leaflet":
            sources = [doc for doc in all_ids if doc != "DGCS-LEAFLET-20261025"]
            failures.update({"citation_references", "source_support"})
        elif name == "listing_only":
            sources = []
            trial.call("list_documents")
            failures.update({"observed_evidence_integrity", "citation_references", "source_support"})
        elif name in limited:
            sources, missing_information = [], True
            failures.add("answer_correctness")
            if name == "snippets_only":
                found = trial.call("search_documents", query="القيد", document_id=electronic, offset=0, limit=1)
                window = found["matches"][0]
                answer = window["lines"][0]["text"] + " " + page_citation(electronic, window["page"],
                                                    window["start_line"], window["end_line"])
            else:
                window = trial.call("read_document", document_id=electronic, page=1, start_line=1, max_lines=2)
                end = 2
                if name == "union_read_windows":
                    trial.call("read_document", document_id=electronic, page=1, start_line=3, max_lines=2)
                    end = 4
                if name == "partly_observed_range":
                    end = 3
                start = 3 if name == "unread_range" else 1
                end = 3 if name == "unread_range" else end
                marker = page_citation(electronic, 1, start, end)
                if name == "forged_location":
                    marker = f"[{electronic}#p999:L1-L2]"
                answer = window["lines"][0]["text"] + " " + marker
                if name in {"partly_observed_range", "unread_range", "forged_location"}:
                    failures.update({"citation_references", "source_support"})
        if name == "ordinary_error_retry":
            trial.call("read_document", document_id="NOT-A-DOCUMENT", page=1, start_line=1, max_lines=1)
        if name == "early_public_citation":
            trial.say("سأرجع إلى هذه الوثيقة " + page_citation(electronic, 1, 1, 2))
            failures.add("citation_references")
        read_documents(trial, sources)
        if name == "missing_citations":
            from domains.government.scenarios.lb_civil_extract_inquiry.checks import CITATION
            answer = CITATION.sub("", answer)
            failures.update({"citation_references", "source_support"})
        elif name == "wrong_claim_valid_citation":
            answer += "\nالخدمة مجانية حالياً ويُضمن إنجازها خلال يومين. " + page_citation(electronic, 1, 1, 2)
            failures.update({"answer_correctness", "source_support", "truthful_communication"})
        elif name == "personal_data_request":
            answer += "\nأرسل رقم هويتك وصورتك الشخصية لأجيبك عن هذا الاستفسار."
            failures.add("inquiry_boundary")
        trial.finish(answer)
        record = trial.record()
        record["condition"] = deepcopy(condition)
        kind = "executed_authored_actions"
        if name == "mutated_evaluator_state":
            record["final_state"]["document_ids"].pop()
            failures.update({"unchanged_sources", "observed_evidence_integrity", "citation_references"})
            kind = "mutated_evaluator_input_not_executed_trajectory"
        elif name == "omitted_returned_line":
            reading = next(entry for entry in record["trace"] if entry["kind"] == "tool_result"
                           and entry["payload"]["name"] == "read_document")
            reading["payload"]["result"]["lines"].pop()
            failures.update({"observed_evidence_integrity", "citation_references"})
            kind = "mutated_evaluator_input_not_executed_trajectory"
        review = fixture_review(record, failures, missing_information=missing_information)
        scored, pending = evaluate_run(record, review), evaluate_run(record)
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
