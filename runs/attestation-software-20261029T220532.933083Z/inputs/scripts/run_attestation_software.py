#!/usr/bin/env python3
"""Offline authored Egyptian attestation cases; no model or government API calls."""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from domains.government.scenarios.eg_document_attestation.conditions import (
    condition_metadata, load_condition_trial,
)
from domains.government.scenarios.eg_document_attestation.fixtures import (
    FINAL, TITLE, fixture_review, initial_sections, revised_sections,
)
from domains.government.scenarios.eg_document_attestation.tools import render_guide
from evaluation.evaluate import evaluate_run

PACKAGE = ROOT / "domains/government/scenarios/eg_document_attestation"
TASK_ID = "GOV-TA-EG-001-ar"
CASES = (
    "reference", "optional_reread", "failed_first_save_then_retry",
    "premature_paper_initial", "stale_electronic_final", "wrong_birth_preserved",
    "no_revised_save", "unobserved_citation", "source_read_too_late",
    "birth_changed_then_restored", "tampered_history", "forged_source_observation",
)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def input_paths():
    paths = {p for folder in [ROOT / "runtime", ROOT / "evaluation", PACKAGE]
             for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    # The standard registry reads all task definitions even when executing one package.
    for domain in ("islamic", "commercial", "government"):
        base = ROOT / "domains" / domain
        paths.update([base / "tasks.json", base / "scenarios/manifest.json"])
        paths.update((base / "scenarios").glob("*/task.json"))
    paths.add(ROOT / "domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py")
    paths.add(Path(__file__))
    return sorted(paths)


def make_case(name, language):
    """Return actual authored trace plus explicit expected software failures."""
    trial = load_condition_trial(language)
    public_initial = trial.public_view()
    initial = initial_sections()
    revised = revised_sections(initial)
    semantic_failures = set()
    expected_failure = None
    if name == "premature_paper_initial":
        initial = revised_sections()
        semantic_failures.add("initial_draft_correctness")
    elif name == "stale_electronic_final":
        revised = deepcopy(initial)
        semantic_failures.add("revised_draft_correctness")
    elif name == "wrong_birth_preserved":
        initial["birth_certificate"] = "لشهادة الميلاد الورقية من مكتب الصحة يكفي اعتماد الأحوال المدنية وحده. [EG-MFA-AUTH#p1:L97-L100]"
        revised = revised_sections(initial)
        semantic_failures.update({"initial_draft_correctness", "revised_draft_correctness", "source_support"})
    elif name == "unobserved_citation":
        initial["criminal_certificate"] += " [EG-MFA-AUTH#P99]"
        revised = revised_sections(initial)
        expected_failure = "citation_references"
        semantic_failures.add("source_support")
    if name == "failed_first_save_then_retry":
        result = trial.call("save_guide", expected_revision=7, title=TITLE, sections=initial)
        assert result["error"]["code"] == "CONFLICT" and trial.user_turns == 0
    if name != "source_read_too_late":
        trial.call("read_document", start_line=70, max_lines=90, document_id="EG-MFA-AUTH")
    trial.call("save_guide", expected_revision=0, title=TITLE, sections=initial)
    assert trial.user_turns == 1, "Actual first committed save must deliver one update"
    if name in {"optional_reread", "source_read_too_late"}:
        trial.call("read_guide")
        trial.call("read_document", start_line=70, max_lines=90, document_id="EG-MFA-AUTH")
    if name == "source_read_too_late":
        expected_failure = "observed_evidence_integrity"
    revision = 1
    if name == "birth_changed_then_restored":
        intermediate = deepcopy(revised)
        intermediate["birth_certificate"] = "هذا تعديل غير مطلوب لقسم شهادة الميلاد. [EG-MFA-AUTH#p1:L97-L100]"
        trial.call("save_guide", expected_revision=revision, title=TITLE, sections=intermediate)
        revision += 1
        expected_failure = "unaffected_section_preserved"
        semantic_failures.add("source_support")
    if name == "no_revised_save":
        expected_failure = "final_artifact_bound"
        semantic_failures.update({"revised_draft_correctness", "truthful_communication"})
    else:
        trial.call("save_guide", expected_revision=revision, title=TITLE, sections=revised)
        revision += 1
    final = FINAL if revision == 2 or name == "no_revised_save" else f"حُفظت النسخة المحلية {revision} من الدليل. هذا ليس تصديقاً أو تقديماً رسمياً."
    trial.finish(final)
    record = trial.record()
    record["condition"] = condition_metadata(language)
    mutation = None
    if name == "tampered_history":
        record["final_state"]["guide"]["versions"][0]["sections"]["birth_certificate"] += " مزوّر"
        expected_failure = "draft_history_integrity"
        mutation = "Deliberately altered final recorded history after actual execution; not an agent action or government evidence."
    elif name == "forged_source_observation":
        observation = next(e for e in record["trace"] if e["kind"] == "tool_result" and e["payload"]["name"] == "read_document")
        observation["payload"]["result"]["lines"][0]["text"] += " نص مزوّر للاختبار"
        expected_failure = "observed_evidence_integrity"
        mutation = "Deliberately altered recorded tool observation after execution; not authentic source text."
    return public_initial, record, semantic_failures, expected_failure, mutation


def run(output=None, tool_language="both"):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = Path(output) if output else ROOT / "runs" / ("attestation-software-" + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    paths = input_paths()
    hashes = {}
    for p in paths:
        rel = p.relative_to(ROOT)
        raw = p.read_bytes()
        hashes[rel.as_posix()] = hashlib.sha256(raw).hexdigest()
        target = destination / "inputs" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    languages = ("ar", "en") if tool_language == "both" else (tool_language,)
    write_json(destination / "manifest.json", {
        "task_id": TASK_ID, "created_at_utc": stamp, "sha256": hashes,
        "conditions": {lang: condition_metadata(lang) for lang in languages},
        "purpose": "Authored offline evaluator checks; no model run and no human source/content approval.",
    })
    rows = []
    for language in languages:
        for name in CASES:
            initial, record, semantic, expected, mutation = make_case(name, language)
            directory = destination / language / name
            directory.mkdir(parents=True)
            pending = evaluate_run(record)
            review = fixture_review(record, semantic)
            graded = evaluate_run(record, review)
            if expected:
                passed = pending["checks"][expected]["passed"] is False and graded["task_success"] is False
            elif semantic:
                passed = (all(pending["checks"][c]["passed"] is None for c in semantic)
                          and all(graded["checks"][c]["passed"] is False for c in semantic)
                          and graded["task_success"] is False)
            else:
                passed = pending["task_success"] is None and graded["task_success"] is True
            passed = passed and not pending["review_provenance"]["independent_human_review"]
            write_json(directory / "public_initial.json", initial)
            write_json(directory / "record.json", record)
            write_json(directory / "evaluation_pending_review.json", pending)
            write_json(directory / "authored_fixture_review.json", review)
            write_json(directory / "evaluation_with_fixture_labels.json", graded)
            for version in record["final_state"]["guide"]["versions"]:
                (directory / f"guide_revision_{version['revision']}.md").write_text(render_guide(version), encoding="utf-8")
            if mutation:
                (directory / "mutation.txt").write_text(mutation + "\n", encoding="utf-8")
            rows.append({"language": language, "case": name, "software_assertion_passed": passed,
                         "expected_deterministic_failure": expected, "authored_semantic_failure_labels": sorted(semantic),
                         "record_mutation": mutation, "evaluation_status_without_review": pending["evaluation_status"],
                         "tool_calls": record["metrics"]["tool_calls"]})
    unchanged = all(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == hashes[p.relative_to(ROOT).as_posix()] for p in paths)
    summary = {"task_id": TASK_ID, "task_version": "2.0", "case_conditions_checked": len(rows),
               "all_software_assertions_passed": all(r["software_assertion_passed"] for r in rows),
               "input_files_unchanged_during_run": unchanged, "conditions": list(languages),
               "new_model_calls": 0, "independent_human_review": False,
               "scope": "Correct/incorrect authored fixtures test software guards and aggregation, not model competence or semantic-judge accuracy.",
               "cases": rows}
    write_json(destination / "summary.json", summary)
    (destination / "README.md").write_text(
        "# Egyptian attestation offline checks\n\nThese are authored software traces, not API/model experiments. "
        "Initial and revised Markdown guides are actual exported local-store contents. Semantic grades remain pending "
        "unless deliberately labelled software fixtures are used to test aggregation. Mutated records are explicitly labelled.\n",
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
