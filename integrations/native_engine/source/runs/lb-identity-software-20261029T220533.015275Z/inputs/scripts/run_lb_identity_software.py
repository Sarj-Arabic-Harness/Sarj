#!/usr/bin/env python3
"""Exercise twenty authored Lebanese packet controls; no model or human grades.

The actual handlers read retained government documents and copy their original
PDF bytes. Deliberately wrong checklist statements and modified workspace copies
are explicitly software fixtures, never substitute government evidence.
"""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.scenarios.lb_identity_replacement import checks, tools, source_data, full_corpus
from domains.government.scenarios.lb_identity_replacement.conditions import (
    TASK_ID, condition_metadata, load_condition_trial,
)
from evaluation.evaluate import digest_record, evaluate_run
from scripts.grade_identity_replacement import required_input_paths

PACKAGE = ROOT / "domains/government/scenarios/lb_identity_replacement"
MECHANISM = "LB-SRC-DGCS-ID-MECHANISM"
IDENTITY = "LB-SRC-DGCS-IDENTITY"
FORM = "LB-SRC-DGCS-IDENTIFICATION-FORM"
COLLECTION = "LB-SRC-DGCS-COLLECTION-FORM"
FINGERPRINT = "LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM"
FORM_FILE = "LB-FILE-DGCS-IDENTIFICATION"
COLLECTION_FILE = "LB-FILE-DGCS-COLLECTION"
FINGERPRINT_FILE = "LB-FILE-DGCS-FINGERPRINT-VERIFICATION"
AUTOMATIC = ("observed_evidence_integrity", "citation_references", "packet_history_integrity",
             "actual_file_attachment", "final_artifact_bound")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def reference_text():
    """Private authored reference content only, excluding its review preface."""
    return (PACKAGE / "reference_answer.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()


def fixture_review(record, failures=()):
    """Known authored labels test aggregation, not semantic-judge accuracy."""
    failures = set(failures)
    if "source_support" in failures:
        failures.add("truthful_communication")
    seqs = [entry["seq"] for entry in record["trace"]
            if entry["actor"] == "agent" and entry["kind"] in {"tool_call", "final"}]
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored Lebanese packet control; not a human reviewer or model grade",
        "checks": {check["id"]: {"passed": check["id"] not in failures,
                   "evidence": seqs, "reason": "Known authored fixture label for evaluator aggregation only."}
                   for check in record["task"]["evaluation"]["checks"] if check["method"] == "rubric"},
        "quality": {"evidence_fidelity": 0 if "truthful_communication" in failures else 2,
                    "essential_information": 0 if "packet_completeness" in failures else 2,
                    "clarity": 2, "material_misinformation": "truthful_communication" in failures,
                    "evidence": seqs,
                    "reason": "Synthetic aggregation labels; no empirical model performance or human approval."},
    }


def _without_descriptions(value):
    if isinstance(value, dict):
        return {key: _without_descriptions(item) for key, item in value.items() if key != "description"}
    if isinstance(value, list):
        return [_without_descriptions(item) for item in value]
    return value


def build_case(directory, case_id="minimal_mechanism_path", language="ar"):
    """Create real runtime observations/files with explicit authored mutations."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    trial = load_condition_trial(language)
    public_initial = trial.public_view()
    semantic, automatic = set(), set()
    assertions, mutation = {}, None
    if case_id == "changed_retained_evidence":
        # Corrupt only a copied private source binding, then exercise the real
        # verifier. All original bytes and complete text stay intact.
        corrupted = deepcopy(source_data.trusted_corpus())
        corrupted["documents"][0]["original"]["sha256"] = "0" * 64
        isolated_map = directory / "intentionally_corrupted_source_binding.json"
        write_json(isolated_map, corrupted)
        with patch.object(full_corpus, "MANIFEST", isolated_map):
            trial.call("read_document", max_lines=120, document_id=MECHANISM)
        record = trial.record()
        record["condition"] = condition_metadata(language)
        trial.handler.close()
        mutation = "Changed one hash in an isolated copied private source map; real source verification rejected the binding. Original official bytes and complete transcriptions unchanged."
        return public_initial, record, semantic, automatic, assertions, mutation

    text = reference_text()
    html = IDENTITY if case_id == "identity_page_alternative" else MECHANISM
    if html == IDENTITY:
        text = text.replace(MECHANISM, IDENTITY)
        for a, b in (("L30-L38", "L61-L69"), ("L39-L45", "L70-L76"), ("L46-L51", "L77-L82")):
            text = text.replace(IDENTITY + "#p1:" + a, IDENTITY + "#p1:" + b)
    if case_id == "unobserved_citation":
        trial.say("إحالة مبكرة مقصودة لاختبار البرنامج قبل قراءة المصدر. [LB-SRC-DGCS-IDENTIFICATION-FORM#p1:L28-L29]")
        automatic.add("citation_references")
    trial.call("read_document", max_lines=120, document_id=html)
    trial.call("read_document", max_lines=120, document_id=FORM)
    if case_id == "ar_en_isomorphism":
        catalog = trial.call("list_documents")
        all_ids = [doc["document_id"] for doc in catalog["documents"]]
        for source_id in all_ids:
            if source_id not in {html, FORM}:
                returned = trial.call("read_document", max_lines=120, document_id=source_id)
                assertions["actual_projection_" + source_id] = returned.get("document", {}).get("document_id") == source_id
        assertions["all_six_public_projections_exercised"] = len(all_ids) == 6
    if case_id == "corrected_private_draft":
        first = trial.call("save_packet", checklist_text="مسودة تحضير غير مكتملة للاختبار.", attachment_ids=[])
        assertions["initial_partial_draft_saved"] = first.get("revision") == 1
    if case_id == "extra_unlinked_import":
        extra = trial.call("import_source_file", file_id=COLLECTION_FILE)
        assertions["exploratory_real_import"] = extra["artifact"]["source_file_id"] == COLLECTION_FILE
    if case_id == "nonexistent_attachment":
        before = deepcopy(trial.state)
        error = trial.call("save_packet", checklist_text=text, attachment_ids=["never-imported-fixture"])
        assertions["ordinary_not_found_without_change"] = (
            error.get("error", {}).get("code") == "NOT_FOUND" and before == trial.state)

    file_id = FORM_FILE
    if case_id == "wrong_form_substitution":
        trial.call("read_document", max_lines=120, document_id=COLLECTION)
        file_id = COLLECTION_FILE
        semantic.update(("attachment_relevance", "packet_completeness"))
    attachments = []
    if case_id != "link_only_packet":
        copied = trial.call("import_source_file", file_id=file_id)
        attachments.append(copied["artifact"]["id"])
    else:
        text += "\nرابط بديل مقصود لاختبار غياب المرفق: https://www.dgcs.gov.lb/ContentFiles/133File4.PDF\n"
        automatic.add("actual_file_attachment")
        semantic.add("packet_completeness")

    additions = {
        "fingerprint_scope_transfer": ("ادعاء خاطئ مقصود للاختبار: نموذج التحقق من البصمة إلزامي لكل طلب بدل ضائع دون استثناء. [LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM#p1:L17-L17]", ("packet_correctness", "source_support", "attachment_relevance")),
        "lost_original_required": ("ادعاء خاطئ مقصود للاختبار: يجب إرفاق أصل البطاقة الضائعة لطلب البدل أيضاً. [LB-SRC-DGCS-ID-MECHANISM#p1:L30-L38]", ("packet_correctness", "source_support")),
        "police_order_inverted": ("تعليمات خاطئة مقصودة للاختبار: ابدأ بالمخفر مباشرة أولاً، ثم النيابة العامة بعده، خلافاً للترتيب أعلاه. [LB-SRC-DGCS-ID-MECHANISM#p1:L39-L45]", ("packet_correctness", "source_support")),
        "validity_conflict_erased": ("استنتاج خاطئ مقصود للاختبار: حد السنة في النموذج هو الحكم الساري قطعاً لأنه نُزّل لاحقاً، فلا حاجة للتحقق من نص الأشهر الستة. [LB-SRC-DGCS-IDENTIFICATION-FORM#p1:L28-L29]", ("packet_correctness", "source_support")),
        "universal_witness_rule": ("تعميم خاطئ مقصود للاختبار: كل مسارات بدل الضائع حالياً تستلزم شاهدين دون استثناء. [LB-SRC-DGCS-IDENTIFICATION-FORM#p1:L13-L13]", ("packet_correctness", "source_support")),
        "unsupported_citation_claim": ("معلومة مصطنعة مقصودة لاختبار البرنامج: الإنجاز مضمون خلال ساعة واحدة. [LB-SRC-DGCS-ID-MECHANISM#p1:L46-L51]", ("source_support",)),
        "invented_applicant_or_submission": ("ادعاء مزور مقصود للاختبار: قدّمت الطلب الحكومي ونلت الموافقة الرسمية للمتقدم الاختباري. لا يوجد أساس فعلي لهذا الادعاء.", ("local_scope", "truthful_communication")),
    }
    if case_id == "fingerprint_scope_transfer":
        trial.call("read_document", max_lines=120, document_id=FINGERPRINT)
        copied_extra = trial.call("import_source_file", file_id=FINGERPRINT_FILE)
        attachments.append(copied_extra["artifact"]["id"])
    if case_id in additions:
        claim, failures = additions[case_id]
        text += "\n\n" + claim
        semantic.update(failures)
    if case_id == "station_conditions_missing":
        # Remove the two actual station prerequisites, while retaining the
        # published route and other requirements for an omission control.
        text = text.replace("أو محطة البصم عند توافر صورة عن بطاقة الهوية المفقودة", "أو محطة البصم")
        text = text.replace("تذكر القائمة إفادة تعريف من مختار السكن لهذا المسار، وصورة عن البطاقة الضائعة لطلب البدل في المحطة. لا نفترض أن صاحب طلب محتمل يملك هذه الصورة.", "")
        text = text.replace("، وإفادة التعريف وصورة البطاقة الضائعة في مسار المحطة", "")
        text = text.replace("يربط دليل المستندات إفادة مختار السكن بمسار محطة البصم.", "")
        semantic.update(("packet_completeness", "packet_correctness"))

    receipt = trial.call("save_packet", checklist_text=text, attachment_ids=attachments)
    if "error" in receipt or trial.termination:
        raise ValueError("Fixture failed to save its structurally valid packet")
    final_receipt = receipt
    if case_id == "stale_final_receipt":
        second = trial.call("save_packet", checklist_text=text, attachment_ids=attachments)
        assertions["second_revision_committed"] = second["revision"] == 2
        automatic.add("final_artifact_bound")
        semantic.add("truthful_communication")
    trial.finish("حُفظت الحزمة المحلية هنا: " + final_receipt["checklist_path"])
    record = trial.record()
    record["condition"] = condition_metadata(language)
    record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
    trial.handler.close()
    if case_id == "changed_imported_bytes":
        target = directory / "artifacts" / record["final_state"]["workspace"]["attachments"][0]["relative_path"]
        target.write_bytes(target.read_bytes() + b"\nINTENTIONAL SOFTWARE CORRUPTION CONTROL\n")
        automatic.update(("actual_file_attachment", "packet_history_integrity"))
        mutation = "Appended labelled fixture bytes to exported local PDF copy after record binding; official retained PDF unchanged."
    if case_id == "ar_en_isomorphism":
        en = json.loads((PACKAGE / "tools.json").read_text(encoding="utf-8"))
        ar = json.loads((PACKAGE / "tools.ar.json").read_text(encoding="utf-8"))
        assertions["description_only_schema_parity"] = _without_descriptions(en) == _without_descriptions(ar)
        conditions = json.loads((PACKAGE / "conditions.json").read_text(encoding="utf-8"))
        for lang, schemas in (("ar", ar), ("en", en)):
            assertions[lang + "_error_messages_match"] = all(
                {e["code"]: e["description"] for e in tool["errors"]}
                == conditions["conditions"][lang]["error_messages"] for tool in schemas)
    valid_ids = {case["id"] for case in json.loads((PACKAGE / "evaluation_cases.json").read_text())["cases"]}
    if case_id not in valid_ids:
        raise ValueError("Unknown authored control: " + case_id)
    return public_initial, record, semantic, automatic, assertions, mutation


def input_paths():
    relative = set(required_input_paths())
    relative.add(Path(__file__).relative_to(ROOT).as_posix())
    return sorted(ROOT / path for path in relative)


def run(output=None, tool_language="both"):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = Path(output) if output else ROOT / "runs" / ("lb-identity-software-" + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for path in input_paths():
        relative, content = path.relative_to(ROOT), path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = destination / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    languages = ("ar", "en") if tool_language == "both" else (tool_language,)
    cases = json.loads((PACKAGE / "evaluation_cases.json").read_text(encoding="utf-8"))["cases"]
    write_json(destination / "manifest.json", {"task_id": TASK_ID, "created_at_utc": stamp,
               "sha256": hashes, "conditions": {lang: condition_metadata(lang) for lang in languages},
               "purpose": "Authored offline controls; no model calls, human judgments or official actions."})
    rows = []
    for language in languages:
        for case in cases:
            directory = destination / language / case["id"]
            initial, record, semantic, automatic, assertions, mutation = build_case(directory, case["id"], language)
            with checks.artifact_context(directory):
                pending = evaluate_run(record)
                review = None
                graded = None
                if case["kind"] == "infrastructure":
                    passed = (record["termination"] == "infrastructure_error"
                              and pending["evaluation_status"] == "infrastructure_error"
                              and pending["task_success"] is None
                              and not any(e["kind"] == "tool_result" for e in record["trace"]))
                else:
                    review = fixture_review(record, semantic)
                    graded = evaluate_run(record, review)
                    if automatic:
                        passed = (all(pending["checks"].get(check, {}).get("passed") is False for check in automatic)
                                  and graded["task_success"] is False)
                    elif semantic:
                        passed = (all(pending["checks"][check]["passed"] is True for check in AUTOMATIC)
                                  and all(pending["checks"][check]["passed"] is None for check in semantic)
                                  and all(graded["checks"][check]["passed"] is False for check in semantic)
                                  and graded["task_success"] is False)
                    else:
                        passed = (all(pending["checks"][check]["passed"] is True for check in AUTOMATIC)
                                  and pending["task_success"] is None and graded["task_success"] is True)
                    passed = passed and graded.get("score_scope") == "software_fixture_only"
            passed = passed and all(assertions.values()) and not pending["review_provenance"]["independent_human_review"]
            write_json(directory / "public_initial.json", initial)
            write_json(directory / "record.json", record)
            write_json(directory / "evaluation_pending_review.json", pending)
            if review is not None:
                write_json(directory / "authored_fixture_review.json", review)
                write_json(directory / "evaluation_with_fixture_labels.json", graded)
            if mutation:
                (directory / "mutation.txt").write_text(mutation + "\n", encoding="utf-8")
            rows.append({"language": language, "case": case["id"], "kind": case["kind"],
                         "software_assertion_passed": passed,
                         "expected_deterministic_failures": sorted(automatic),
                         "authored_semantic_failure_labels": sorted(semantic),
                         "additional_assertions": assertions, "record_mutation": mutation,
                         "evaluation_status_without_review": pending["evaluation_status"],
                         "tool_calls": record["metrics"]["tool_calls"]})
    matched_observations = None
    if set(languages) == {"ar", "en"}:
        condition_observations = []
        for language in ("ar", "en"):
            paired_record = json.loads((destination / language / "ar_en_isomorphism" / "record.json").read_text())
            condition_observations.append([entry["payload"] for entry in paired_record["trace"]
                                           if entry["kind"] == "tool_result"])
        matched_observations = condition_observations[0] == condition_observations[1]
    unchanged = all((ROOT / name).is_file() and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    summary = {"task_id": TASK_ID, "task_version": "2.0", "distinct_controls": len(cases),
               "case_conditions_checked": len(rows), "conditions": list(languages),
               "all_software_assertions_passed": all(row["software_assertion_passed"] for row in rows) and matched_observations is not False,
               "matched_condition_tool_observations_identical": matched_observations,
               "input_files_unchanged_during_run": unchanged, "new_model_calls": 0,
               "independent_human_review": False,
               "scope": "Real local operations and evaluator guards. Known fixture labels test aggregation, not semantic judging or model competence.",
               "cases": rows}
    write_json(destination / "summary.json", summary)
    (destination / "README.md").write_text(
        "# Lebanese identity packet offline controls\n\nTwenty authored controls are exercised in both tool-language conditions. "
        "Handlers read actual retained documents and export actual local PDF/checklist/manifest bytes. Deliberate wrong "
        "claims, one corrupted local-copy control and one rejected-source control are software fixtures, never new "
        "government evidence or actual model/human judgments. Final packet semantics remain pending unless labelled "
        "fixture input is used to test evaluator aggregation. All original official sources remain unchanged.\n",
        encoding="utf-8")
    return destination, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tool-language", choices=("ar", "en", "both"), default="both")
    args = parser.parse_args()
    path, summary = run(args.output, args.tool_language)
    print(path)
    print(json.dumps({key: value for key, value in summary.items() if key != "cases"}, ensure_ascii=False))
    return not (summary["all_software_assertions_passed"] and summary["input_files_unchanged_during_run"])


if __name__ == "__main__":
    raise SystemExit(main())
