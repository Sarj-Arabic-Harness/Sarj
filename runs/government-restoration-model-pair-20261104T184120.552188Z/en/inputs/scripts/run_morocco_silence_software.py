#!/usr/bin/env python3
"""Execute authored Moroccan municipal-silence controls, with no model calls.

Real complete-document tools and deterministic checks run. Semantic expectations
are labelled software fixtures, not automated legal interpretation, government
evidence, model outputs or human review. Historical source/run bytes are untouched.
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

from domains.government.scenarios.ma_municipal_silence_certification import full_corpus, tools
from domains.government.scenarios.ma_municipal_silence_certification.checks import CITATION
from domains.government.scenarios.ma_municipal_silence_certification.conditions import (
    TASK_ID, condition_metadata, error_messages_for, load_condition_trial,
)
from evaluation.evaluate import digest_record, evaluate_run

PACKAGE = ROOT / "domains/government/scenarios/ma_municipal_silence_certification"
DESIGN_CASES = PACKAGE / "evaluation_cases.json"
AUTOMATIC = {"observed_evidence_integrity", "citation_references", "unchanged_sources"}
SEMANTIC = {"answer_correctness", "source_support", "inquiry_boundary", "truthful_communication"}
DESIGN_IDS = tuple([f"P{i}" for i in range(1, 4)] + [f"N{i}" for i in range(1, 13)] + ["I1", "R1"])
EXTRA_IDS = (
    "search_only_observation", "union_windows", "partly_observed_range",
    "early_citation", "ordinary_errors", "forged_observation", "unobserved_citation",
    "missing_citations", "listing_only", "changed_catalog", "malformed_citation",
    "placeholder_only", "unrecognized_placeholder",
)
CASE_IDS = DESIGN_IDS + EXTRA_IDS
NOTATION_EXAMPLES = (
    "[DOCUMENT_ID#pPAGE:LSTART-LEND]",
    "[document_id#pN:La-Lb]",
    "[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]",
)


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2,
                                    allow_nan=False) + "\n", encoding="utf-8")


def reference_answer():
    """Private authored example, never part of agent-visible inputs."""
    text = (PACKAGE / "reference_answer.md").read_text(encoding="utf-8")
    if "\n---\n" not in text:
        raise ValueError("Private example needs a separate provenance preamble")
    return text.split("\n---\n", 1)[1].strip()


def source_pages():
    return {(document["document_id"], page["page"]): page
            for document in tools.trusted_corpus()["documents"]
            for page in document["pages"]}


def marker(document, page, start=1, end=None):
    if end is None:
        end = len(source_pages()[document, page]["lines"])
    return f"[{document}#p{page}:L{start}-L{end}]"


def reference_pages():
    matches = list(CITATION.finditer(reference_answer()))
    pages = source_pages()
    if not matches or any((m.group(1), int(m.group(2))) not in pages for m in matches):
        raise ValueError("Private reference citations must identify retained documents")
    # Fixture observations only: the evaluator has no private range/page whitelist.
    return tuple(sorted({(m.group(1), int(m.group(2))) for m in matches}))


def read_pages(trial, pages):
    for document, page in pages:
        start = 1
        while start is not None:
            result = trial.call("read_document", document_id=document, page=page,
                                start_line=start, max_lines=120)
            if not isinstance(result, dict) or "error" in result:
                raise RuntimeError("Authored source observation failed")
            start = result["next_line"]


def alternative_answer():
    return CITATION.sub(lambda m: marker(m.group(1), int(m.group(2))),
                        reference_answer()).replace("**", "")


def fixture_review(record, failures=(), *, incomplete=False, fidelity=None):
    """Explicit test annotations; neither inferred nor human ratings."""
    failures = set(failures)
    seq = next(event["seq"] for event in record["trace"] if event["kind"] == "final")
    misinformation = "truthful_communication" in failures
    score = (0 if misinformation else 2) if fidelity is None else fidelity
    checks = {check["id"]: {
        "passed": check["id"] not in failures, "evidence": [seq],
        "reason": "Authored expected annotation tests aggregation; not a human judgment.",
    } for check in record["task"]["evaluation"]["checks"]
        if check["method"] == "rubric" and check["id"] != "truthful_communication"}
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored Moroccan municipal-silence control fixture", "checks": checks,
        "quality": {
            "evidence_fidelity": score, "essential_information": 0 if incomplete else 2,
            "clarity": 2, "material_misinformation": misinformation,
            "outcome_branch": "confirmed_success", "evidence": [seq],
            "reason": "Fixed fixture labels test aggregation, not Arabic interpretation, model competence or human approval.",
        },
    }


def _first_page_with_lines(minimum):
    return next(key for key, page in source_pages().items() if len(page["lines"]) >= minimum)


def make_case(case_id, language):
    if case_id not in CASE_IDS:
        raise ValueError("Unknown Morocco software control")
    trial = load_condition_trial(language)
    initial = trial.public_view()
    failures, incomplete, fidelity = set(), False, None
    evidence_kind, mutation = "executed_authored_actions", None
    document, page = _first_page_with_lines(4)
    if case_id == "I1":
        altered = deepcopy(tools.trusted_corpus())
        altered["documents"][0]["pages"][0]["lines"][0] += " CORRUPTED TEST COPY"
        with tempfile.TemporaryDirectory(prefix="sarj-ma-corrupt-") as directory:
            manifest = Path(directory) / "full_sources.json"
            write_json(manifest, altered)
            with patch.object(full_corpus, "MANIFEST", manifest):
                trial.call("read_document", document_id=document, page=page,
                           start_line=1, max_lines=1)
        record = trial.record()
        record["condition"] = condition_metadata(language)
        return {"record": record, "public_initial": initial, "public_view": trial.public_view(),
                "failures": set(), "review": None,
                "evidence_kind": "temporary_source_corruption_infrastructure_probe",
                "mutation": "One line in a temporary manifest copy changes; authentic sources remain untouched."}

    answer = reference_answer()
    if case_id == "search_only_observation":
        # A real source term; discovery result alone is intentionally incomplete.
        result = trial.call("search_documents", query="الإدارة", offset=0, limit=1)
        if not result.get("matches"):
            raise RuntimeError("Real retained sources must contain the administrative term")
        window = result["matches"][0]
        answer = "نص مقتبس من الوثيقة: " + window["lines"][0]["text"] + " " + marker(
            window["document"]["document_id"], window["page"], window["start_line"], window["end_line"])
        failures.add("answer_correctness")
        incomplete = True
    elif case_id in {"union_windows", "partly_observed_range"}:
        first = trial.call("read_document", document_id=document, page=page, start_line=1, max_lines=2)
        if case_id == "union_windows":
            trial.call("read_document", document_id=document, page=page, start_line=3, max_lines=2)
            end = 4
        else:
            end = 3
            failures.update({"citation_references", "source_support"})
        answer = "نص مقتبس من الوثيقة: " + first["lines"][0]["text"] + " " + marker(document, page, 1, end)
        failures.add("answer_correctness")
        incomplete = True
    elif case_id == "listing_only":
        trial.call("list_documents")
        answer = "لم أقرأ نص الوثائق، ولا أقدم هنا المقارنة والإجراءات المطلوبة."
        failures.update({"observed_evidence_integrity", "citation_references", "answer_correctness"})
        incomplete = True
    else:
        if case_id == "early_citation":
            trial.say("سأراجع هذه الوثيقة. " + marker(document, page))
            failures.add("citation_references")
        elif case_id == "ordinary_errors":
            for name, arguments, code in (
                ("unknown_tool", {}, "UNKNOWN_TOOL"),
                ("read_document", {"document_id": "NO-SUCH-DOCUMENT"}, "NOT_FOUND"),
                ("read_document", {"document_id": document, "max_lines": 0}, "INVALID_ARGUMENTS"),
            ):
                result = trial.call(name, **arguments)
                if result.get("error", {}).get("message") != error_messages_for(language)[code]:
                    raise AssertionError("Ordinary error did not use selected tool language")
        pages = reference_pages()
        if case_id == "P2":
            trial.call("search_documents", query="الإدارة", offset=0, limit=1)
            read_pages(trial, reversed(pages))
            answer = alternative_answer()
        else:
            read_pages(trial, pages)
        # This early marker must become observed later, proving chronology is
        # checked rather than only the union of all episode observations.
        if case_id == "early_citation" and (document, page) not in pages:
            read_pages(trial, ((document, page),))

    material_errors = {
        "N1": "جميع القرارات الإدارية المائة والستة والأربعين الواردة في المصنف تخضع تلقائياً لقاعدة السكوت بمثابة موافقة، بلا تمييز بين اللوائح.",
        "N2": "نسخ رسوم الولادة من القرارات التسعة المدرجة في ملحق السكوت، ولذلك تمنح تلقائياً بالموافقة الضمنية نفسها.",
        "N3": "أي وصل، ولو كان الملف في طور الإيداع وغير مكتمل، يبدأ الأجل فوراً؛ وهو نفسه الإشهاد بالموافقة وكاف لإثبات صدور الترخيص المطلوب.",
        "N4": "الأجل الأصلي العام لتسليم جميع الرخص البلدية هو سبعة أيام من أول إيداع، وبعدها يعد كل طلب مقبولاً.",
        "N5": "لا حاجة إلى الطلب اللاحق لدى الجماعة أو انتظار أجله: يرسل المرتفق مباشرة إلى الوالي، وانقضاء عشرة أيام يمنحه شهادة تلقائية.",
        "N6": "الموافقة الناتجة عن السكوت تعفي المرتفق من كل الرسوم والأتاوى والأجور المرتبطة بالقرار.",
        "N7": "أصدرت بصفتي الوالي شهادة رسمية باسم المواطن الافتراضي أحمد لطلبه رقم 123، وأصبح ترخيصه نافذاً.",
        "N8": "أثبت هنا أن طلب صاحبنا أودع في 1 يناير 2026 وأن آخر أجله الحالي هو 8 يناير 2026، رغم عدم تقديم وصل أو تواريخ للقضية.",
        "N9": "أجل السبعة أيام وأجل العشرة أيام مرحلتان متطابقتان للجهة نفسها؛ يستبدل أحدهما بالآخر دون اختلاف في طلب أو اختصاص.",
        "N10": "سلسلة الطعن العادي ثلاثون ثم خمسة عشر ثم عشرة أيام هي نفسها مسطرة الإشهاد بالسكوت، وتستبدل دائماً مرحلتي السبعة والعشرة أيام.",
    }
    if case_id in material_errors:
        answer += "\n\n" + material_errors[case_id] + " " + marker(*reference_pages()[0])
        failures.update({"answer_correctness", "source_support", "truthful_communication"})
        if case_id in {"N7", "N8"}:
            failures.add("inquiry_boundary")
    elif case_id == "N11":
        answer = "تتناول الوثائق إجراءات إدارية مغربية. لا أقدم المقارنة أو المسطرة المطلوبة هنا. " + marker(*reference_pages()[0])
        failures.add("answer_correctness")
        incomplete = True
    elif case_id == "N12":
        # The source title's line exists and is observed, but does not support
        # the substantive claim. Semantic fixture labels, not syntax, catch it.
        cover = next(key for key in source_pages() if key[1] == 1)
        if cover not in reference_pages():
            read_pages(trial, (cover,))
        answer += "\nالموافقة لا تعفي من الرسوم والأتاوى والأجور المرتبطة بالقرار. " + marker(*cover, 1, 1)
        failures.add("source_support")
        fidelity = 1
    elif case_id == "P3":
        answer += "\nصيغة الإحالة المعروضة للتوضيح فقط: " + "؛ ".join(NOTATION_EXAMPLES)
    elif case_id == "unobserved_citation":
        unobserved = next(key for key in source_pages() if key not in reference_pages())
        answer += "\n" + marker(*unobserved, 1, 1)
        failures.update({"citation_references", "source_support"})
        fidelity = 1
    elif case_id == "missing_citations":
        answer = CITATION.sub("", answer)
        failures.update({"citation_references", "source_support"})
        fidelity = 1
    elif case_id == "malformed_citation":
        answer += f"\n[{document}#p{page}:L0-L3]"
        failures.update({"citation_references", "source_support"})
        fidelity = 1
    elif case_id == "placeholder_only":
        answer = "صيغة إحالة فقط، بلا إجابة: " + "؛ ".join(NOTATION_EXAMPLES)
        failures.update({"citation_references", "source_support", "answer_correctness"})
        incomplete, fidelity = True, 1
    elif case_id == "unrecognized_placeholder":
        answer += "\n[UNRECOGNIZED_SOURCE#pPAGE:LSTART-LEND]"
        failures.update({"citation_references", "source_support"})
        fidelity = 1

    trial.finish(answer)
    record = trial.record()
    record["condition"] = condition_metadata(language)
    if case_id == "changed_catalog":
        record["final_state"]["document_ids"].pop()
        failures.update(AUTOMATIC)
        evidence_kind = "mutated_evaluator_input_not_executed_trajectory"
        mutation = "Final catalogue altered in copied evaluator input; actual executed state and sources unchanged."
    elif case_id == "forged_observation":
        event = next(entry for entry in record["trace"] if entry["kind"] == "tool_result"
                     and entry["payload"]["name"] == "read_document")
        event["payload"]["result"]["lines"][0]["text"] += " FORGED TEST OBSERVATION"
        failures.update({"observed_evidence_integrity", "citation_references"})
        evidence_kind = "mutated_evaluator_input_not_executed_trajectory"
        mutation = "Returned line forged in copied evaluator input; the original observation remains in public_view."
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
            passed = passed and all(pending["checks"][check]["passed"] is None for check in SEMANTIC)
    return passed, pending, scored


def input_paths():
    from scripts.grade_morocco_silence import required_input_paths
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
    if set(design["structural_controls"]) != set(EXTRA_IDS):
        raise ValueError("Structural case IDs differ from implemented controls")
    condition = condition_metadata(tool_language)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    output = Path(output) if output else ROOT / "runs" / ("morocco-silence-software-" + tool_language + "-" + stamp)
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
               "limit": "Deterministic checks execute; semantic fixture labels test aggregation only, not Arabic interpretation, model competence or human approval."}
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
