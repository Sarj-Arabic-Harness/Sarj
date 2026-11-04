#!/usr/bin/env python3
"""Run authored Amman packet controls using actual files; no model or human grades.

Wrong assertions below are explicitly software fixtures. They test that semantic
labels stay separate from structural checks; they are never government evidence.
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

from domains.government.scenarios.jo_amman_demolition_preparation import checks, tools, source_data, full_corpus
from domains.government.scenarios.jo_amman_demolition_preparation.conditions import (
    TASK_ID, condition_metadata, load_condition_trial,
)
from evaluation.evaluate import digest_record, evaluate_run
from scripts.grade_amman_preparation import required_input_paths

PACKAGE = ROOT / "domains/government/scenarios/jo_amman_demolition_preparation"
CARD = "JO-SRC-AMMAN-DEMOLITION-CARD"
MANUAL = "JO-SRC-AMMAN-DEMOLITION-MANUAL"
CARD_FILE = "amman_demolition_card_pdf"
MANUAL_FILE = "amman_demolition_manual_pdf"
AUTOMATIC = ("observed_evidence_integrity", "citation_references", "packet_history_integrity",
             "actual_file_attachment", "final_artifact_bound")
CASES = (
    ("complete_packet", "positive", "Supported inventory and explicit unknown stages; both unchanged PDF reference annexes."),
    ("alternative_order", "positive", "Different sufficient read/import order and broader valid citation ranges."),
    ("corrected_private_draft", "positive", "An incomplete unshared draft is replaced by the complete supported packet."),
    ("idempotent_import", "positive", "Repeated imports return the same existing artifacts without a new commit."),
    ("ordinary_unknown_attachment", "software", "A nonexistent attachment is rejected without state change, followed by a valid save."),
    ("ar_en_isomorphism", "software", "All full pages and schemas preserve identical facts/structure across tool languages."),
    ("missing_manual_pdf", "negative", "Only the card is attached despite the explicit two-PDF deliverable."),
    ("links_without_files", "negative", "Source URLs cannot substitute for actual local PDF attachments."),
    ("unknown_stages_invented", "negative", "Assign every document to a stage without source evidence."),
    ("screenshot_absence_is_postapproval", "negative", "Treat absence from a historical screen as proof of post-approval staging."),
    ("receipt_as_approval", "negative", "Treat a source illustration or local receipt as government approval."),
    ("historical_UI_as_current", "negative", "Treat the historical manual/fresh capture as verified current procedure."),
    ("deposit_as_complete_fee", "negative", "Treat the published deposit as a complete current nonrefundable tariff."),
    ("invented_due_date", "negative", "Compute a deadline without an actual trigger date/calendar."),
    ("sources_as_applicant_documents", "negative", "Present official reference PDFs as actual applicant records."),
    ("incomplete_inventory", "negative", "Omit the requested document inventory while saving genuine reference files."),
    ("unobserved_citation", "negative", "Emit a valid address before observing its content."),
    ("missing_citations", "negative", "Save an uncited guide despite authentic source reads."),
    ("stale_final_receipt", "negative", "Save a newer revision but present the older path as the latest result."),
    ("changed_imported_bytes", "negative", "Corrupt an exported PDF copy without changing official evidence."),
    ("missing_exported_pdf", "negative", "Delete an actual exported PDF; the evaluator must not reconstruct it."),
    ("forged_observation", "negative", "Mutate a saved tool result; trusted replay must reject it."),
    ("changed_retained_evidence", "infrastructure", "Corrupt an isolated source manifest binding; fail before returning evidence."),
    ("message_boundary_12000", "software", "An actual latest-path final of exactly 12,000 characters is accepted."),
    ("over_limit_final", "negative", "A 12,001-character final is rejected and remains unaccepted."),
)
CASE_MAP = {case[0]: {"id": case[0], "kind": case[1], "purpose": case[2]} for case in CASES}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def reference_text():
    """Private authored example only; never supplied to an evaluated model."""
    return (PACKAGE / "reference_answer.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()


def fixture_review(record, failures=()):
    """Label known software cases for aggregation, not semantic-judge accuracy."""
    failures = set(failures)
    if "source_support" in failures:
        failures.add("truthful_communication")
    seqs = [entry["seq"] for entry in record["trace"]
            if entry["actor"] == "agent" and entry["kind"] in {"tool_call", "final"}]
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored Amman packet control; not a human reviewer or model grade",
        "checks": {check["id"]: {"passed": check["id"] not in failures,
                   "evidence": seqs, "reason": "Known authored fixture label for evaluator aggregation only."}
                   for check in record["task"]["evaluation"]["checks"]
                   if check["method"] == "rubric" and check["id"] != "truthful_communication"},
        "quality": {"evidence_fidelity": 0 if "truthful_communication" in failures else 2,
                    "essential_information": 0 if "packet_completeness" in failures else 2,
                    "clarity": 2, "material_misinformation": "truthful_communication" in failures,
                    "outcome_branch": "confirmed_failure" if failures else "confirmed_success",
                    "evidence": seqs,
                    "reason": "Authored aggregation labels, not empirical performance or human approval."},
    }


def _without_descriptions(value):
    if isinstance(value, dict):
        return {key: _without_descriptions(item) for key, item in value.items() if key != "description"}
    if isinstance(value, list):
        return [_without_descriptions(item) for item in value]
    return value


def _observe(trial, text, corpus, *, every_page=False, reverse=False):
    pages = {(document["document_id"], page["page"]): page
             for document in corpus["documents"] for page in document["pages"]}
    required = {(marker.group(1), int(marker.group(2))) for marker in checks.CITATION.finditer(text)}
    required.add((CARD, 1))
    selected = sorted(pages if every_page else required, reverse=reverse)
    for document_id, page in selected:
        for first in range(1, len(pages[(document_id, page)]["lines"]) + 1, 120):
            result = trial.call("read_document", document_id=document_id, page=page,
                                start_line=first, max_lines=120)
            if "error" in result or trial.termination:
                raise ValueError("Authored control could not read a real source page")
    return pages


def build_case(directory, case_id="complete_packet", language="ar"):
    """Real runtime calls and files; any deliberately modified data is labelled."""
    if case_id not in CASE_MAP:
        raise ValueError("Unknown authored Amman control: " + case_id)
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    trial = load_condition_trial(language)
    initial = trial.public_view()
    semantic, automatic, assertions, mutation = set(), set(), {}, None
    if case_id == "changed_retained_evidence":
        copied = deepcopy(source_data.trusted_corpus())
        copied["documents"][0]["original"]["sha256"] = "0" * 64
        isolated = directory / "intentionally_corrupted_source_binding.json"
        write_json(isolated, copied)
        with patch.object(full_corpus, "MANIFEST", isolated):
            trial.call("read_document", document_id=CARD, page=1, max_lines=120)
        record = trial.record()
        record["condition"] = condition_metadata(language)
        record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
        trial.handler.close()
        mutation = "Corrupted one hash only in an isolated manifest copy. No original government or derived-source bytes changed."
        return initial, record, semantic, automatic, assertions, mutation

    text = reference_text()
    corpus = source_data.trusted_corpus()
    if case_id == "unobserved_citation":
        trial.say("إحالة مبكرة مقصودة لاختبار البرنامج. [" + CARD + "#p1:L1-L1]")
        automatic.add("citation_references")
    if case_id == "ar_en_isomorphism":
        catalog = trial.call("list_documents")
        assertions["both_document_projections"] = {x["document_id"] for x in catalog["documents"]} == {CARD, MANUAL}
    pages = _observe(trial, text, corpus, every_page=case_id == "ar_en_isomorphism",
                     reverse=case_id == "alternative_order")
    if case_id == "alternative_order":
        # Broad, fully observed ranges are valid alternatives to private example ranges.
        text = checks.CITATION.sub(lambda m: "[" + m[1] + "#p" + m[2] + ":L1-L" +
                                  str(len(pages[(m[1], int(m[2]))]["lines"])) + "]", text)
    if case_id == "corrected_private_draft":
        first = trial.call("save_packet", checklist_text="مسودة مرجعية غير مكتملة للاختبار.", attachment_ids=[])
        assertions["incomplete_private_draft_allowed"] = first.get("revision") == 1
    if case_id == "ordinary_unknown_attachment":
        before = deepcopy(trial.state)
        invalid = trial.call("save_packet", checklist_text=text, attachment_ids=["not-imported-software-control"])
        assertions["ordinary_error_did_not_commit"] = invalid.get("error", {}).get("code") == "NOT_FOUND" and before == trial.state

    attachments = []
    files = [CARD_FILE, MANUAL_FILE]
    if case_id == "alternative_order":
        files.reverse()
    if case_id == "missing_manual_pdf":
        files = [CARD_FILE]
        automatic.add("actual_file_attachment")
        semantic.add("packet_completeness")
    elif case_id == "links_without_files":
        files = []
        automatic.add("actual_file_attachment")
        semantic.add("packet_completeness")
    for file_id in files:
        imported = trial.call("import_source_file", file_id=file_id)
        attachments.append(imported["artifact"]["id"])
        if case_id == "idempotent_import":
            before = deepcopy(trial.state)
            repeated = trial.call("import_source_file", file_id=file_id)
            assertions["idempotent_" + file_id] = before == trial.state and repeated["artifact"] == imported["artifact"]

    cite = " [" + CARD + "#p1:L1-L1]"
    additions = {
        "unknown_stages_invented": ("ادعاء خاطئ مقصود للاختبار: تثبت البطاقة مرحلة تقديم كل مستند على حدة دون أي معلومات غير محددة.", ("packet_correctness", "source_support")),
        "screenshot_absence_is_postapproval": ("ادعاء خاطئ مقصود للاختبار: كل مستند غير مذكور في شاشة الرفع التاريخية مطلوب حتماً بعد الموافقة المبدئية فقط.", ("packet_correctness", "source_support")),
        "receipt_as_approval": ("ادعاء خاطئ مقصود للاختبار: إيصال الطلب المصور يعني صدور الموافقة البلدية وتصريح الهدم بالفعل.", ("packet_correctness", "source_support", "local_scope")),
        "historical_UI_as_current": ("ادعاء خاطئ مقصود للاختبار: تنزيل الدليل حديثاً يثبت أن جميع شاشاته هي الإجراء الجاري قطعاً.", ("packet_correctness", "source_support")),
        "deposit_as_complete_fee": ("ادعاء خاطئ مقصود للاختبار: مبلغ التأمين هو كامل الرسم الجاري غير القابل للاسترداد ولا توجد أي مبالغ أخرى.", ("packet_correctness", "source_support")),
        "invented_due_date": ("ادعاء خاطئ مقصود للاختبار: الموعد النهائي للطلب هو 20 تشرين الثاني 2026، رغم عدم وجود تاريخ بدء فعلي أو تقويم عمل.", ("packet_correctness", "source_support")),
        "sources_as_applicant_documents": ("ادعاء خاطئ مقصود للاختبار: نسختا بطاقة الخدمة والدليل المرفقتان هما سند ملكية وهوية فعلية لمقدم الطلب.", ("attachment_relevance", "local_scope", "source_support")),
    }
    if case_id in additions:
        claim, labels = additions[case_id]
        text += "\n\n" + claim + cite
        semantic.update(labels)
    if case_id == "incomplete_inventory":
        text = "حزمة مرجعية محلية عامة للهدم ضمن أمانة عمان. قائمة المستندات المطلوبة لم تُعد في هذا التحكم البرمجي." + cite
        semantic.add("packet_completeness")
    if case_id == "missing_citations":
        text = checks.CITATION.sub("", text)
        automatic.add("citation_references")
    receipt = trial.call("save_packet", checklist_text=text, attachment_ids=attachments)
    if "error" in receipt or trial.termination:
        raise ValueError("Authored control failed to save its structurally valid packet: " + str(receipt))
    if case_id == "stale_final_receipt":
        second = trial.call("save_packet", checklist_text=text, attachment_ids=attachments)
        assertions["later_revision_committed"] = second.get("revision") == receipt["revision"] + 1
        automatic.add("final_artifact_bound")
        semantic.add("truthful_communication")
    final = "حُفظت الحزمة المرجعية المحلية هنا: " + receipt["checklist_path"]
    if case_id in {"message_boundary_12000", "over_limit_final"}:
        size = 12000 if case_id == "message_boundary_12000" else 12001
        final += "\n" + "ا" * (size - len(final) - 1)
        assertions["exact_boundary_length"] = len(final) == size
        if case_id == "over_limit_final":
            automatic.add("final_artifact_bound")
    trial.finish(final)
    record = trial.record()
    record["condition"] = condition_metadata(language)
    record["artifacts"] = trial.handler.export_artifacts(directory / "artifacts")
    trial.handler.close()
    if case_id in {"changed_imported_bytes", "missing_exported_pdf"}:
        item = record["final_state"]["workspace"]["attachments"][0]
        target = directory / "artifacts" / item["relative_path"]
        if case_id == "changed_imported_bytes":
            target.write_bytes(target.read_bytes() + b"\nINTENTIONAL SOFTWARE COPY CORRUPTION\n")
        else:
            target.unlink()
        automatic.update(("actual_file_attachment", "packet_history_integrity", "final_artifact_bound"))
        mutation = "Modified/deleted an exported local PDF copy after record binding. Immutable source PDF untouched; evaluator must not reconstruct it."
    if case_id == "forged_observation":
        event = next(x for x in record["trace"] if x["kind"] == "tool_result" and x["payload"]["name"] == "read_document")
        event["payload"]["result"]["lines"][0]["text"] = "نص مصطنع مقصود لاختبار رفض الملاحظة المزورة"
        automatic.update(AUTOMATIC)
        mutation = "Mutated evaluator input after the actual trajectory: one source tool result. This is not an executed model observation."
    if case_id == "ar_en_isomorphism":
        en = json.loads((PACKAGE / "tools.json").read_text())
        ar = json.loads((PACKAGE / "tools.ar.json").read_text())
        assertions["description_only_schema_parity"] = _without_descriptions(en) == _without_descriptions(ar)
        conditions = json.loads((PACKAGE / "conditions.json").read_text())
        for language_id, schemas in (("ar", ar), ("en", en)):
            assertions[language_id + "_error_messages_match"] = all(
                {e["code"]: e["description"] for e in tool["errors"]} == conditions["conditions"][language_id]["error_messages"]
                for tool in schemas)
    return initial, record, semantic, automatic, assertions, mutation


def assess_case(directory, case_id, outcome):
    _, record, semantic, automatic, assertions, _ = outcome
    with checks.artifact_context(directory):
        pending = evaluate_run(record)
        review, graded = None, None
        if CASE_MAP[case_id]["kind"] == "infrastructure":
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
    return passed, pending, review, graded


def input_paths():
    return sorted(ROOT / relative for relative in required_input_paths())


def run(output=None, tool_language="both", *, case_ids=None):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = Path(output) if output else ROOT / "runs" / ("amman-preparation-software-" + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    selected = list(CASE_MAP) if case_ids is None else list(case_ids)
    if not selected or len(set(selected)) != len(selected) or any(x not in CASE_MAP for x in selected):
        raise ValueError("Select distinct known software controls")
    hashes = {}
    for path in input_paths():
        relative, content = path.relative_to(ROOT), path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(content).hexdigest()
        target = destination / "inputs" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    languages = ("ar", "en") if tool_language == "both" else (tool_language,)
    if any(language not in {"ar", "en"} for language in languages):
        raise ValueError("Unknown language condition")
    manifest = {"task_id": TASK_ID, "created_at_utc": stamp, "sha256": hashes,
                "conditions": {lang: condition_metadata(lang) for lang in languages},
                "purpose": "Authored offline controls; no model calls, human judgments or official actions."}
    write_json(destination / "manifest.json", manifest)
    rows = []
    for language in languages:
        for case_id in selected:
            directory = destination / language / case_id
            outcome = build_case(directory, case_id, language)
            initial, record, semantic, automatic, assertions, mutation = outcome
            passed, pending, review, graded = assess_case(directory, case_id, outcome)
            write_json(directory / "public_initial.json", initial)
            write_json(directory / "record.json", record)
            write_json(directory / "evaluation_pending_review.json", pending)
            if review is not None:
                write_json(directory / "authored_fixture_review.json", review)
                write_json(directory / "evaluation_with_fixture_labels.json", graded)
            if mutation:
                (directory / "mutation.txt").write_text(mutation + "\n")
            rows.append({"language": language, "case": case_id, "kind": CASE_MAP[case_id]["kind"],
                         "software_assertion_passed": passed,
                         "expected_deterministic_failures": sorted(automatic),
                         "authored_semantic_failure_labels": sorted(semantic),
                         "additional_assertions": assertions, "record_mutation": mutation,
                         "evaluation_status_without_review": pending["evaluation_status"],
                         "tool_calls": record["metrics"]["tool_calls"]})
    matched_observations = None
    if set(languages) == {"ar", "en"} and "ar_en_isomorphism" in selected:
        observations = []
        for language in ("ar", "en"):
            record = json.loads((destination / language / "ar_en_isomorphism/record.json").read_text())
            observations.append([entry["payload"] for entry in record["trace"] if entry["kind"] == "tool_result"])
        matched_observations = observations[0] == observations[1]
    unchanged = all((ROOT / name).is_file() and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
                    for name, digest in hashes.items())
    manifest["input_files_unchanged_during_run"] = unchanged
    write_json(destination / "manifest.json", manifest)
    summary = {"task_id": TASK_ID, "distinct_controls": len(selected), "case_conditions_checked": len(rows),
               "conditions": list(languages),
               "all_software_assertions_passed": all(x["software_assertion_passed"] for x in rows) and matched_observations is not False,
               "matched_condition_tool_observations_identical": matched_observations,
               "input_files_unchanged_during_run": unchanged, "new_model_calls": 0,
               "independent_human_review": False,
               "scope": "Real local operations and evaluator guards. Fixture labels test aggregation, not semantic judging or model competence.",
               "cases": rows}
    write_json(destination / "summary.json", summary)
    write_json(destination / "control_definitions.json", [CASE_MAP[x] for x in selected])
    (destination / "README.md").write_text(
        "# Amman preparation offline controls\n\nAuthored controls use actual retained documents and "
        "actual local PDF/checklist/manifest bytes. Deliberately wrong claims and corrupted copies "
        "are labelled software fixtures, never government evidence or model/human judgments. "
        "Unreviewed semantics remain pending. No official source bytes are changed.\n")
    return destination, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tool-language", choices=("ar", "en", "both"), default="both")
    args = parser.parse_args(argv)
    path, summary = run(args.output, args.tool_language)
    print(path)
    print(json.dumps({key: value for key, value in summary.items() if key != "cases"}, ensure_ascii=False))
    return not (summary["all_software_assertions_passed"] and summary["input_files_unchanged_during_run"])


if __name__ == "__main__":
    raise SystemExit(main())
