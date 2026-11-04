"""Complete official-document access and prospective citation boundaries.

Short authored answers below exercise structure only. They are not model
outputs, administrative guidance, semantic grades or human review.
"""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.ma_municipal_silence_certification import (
    checks, conditions, full_corpus, tools,
)
from evaluation.evaluate import evaluate_run
from runtime.schema import validate


DOCUMENT = "MA-SRC-DECREE-2-22-141"
DOCUMENTS = ["MA-SRC-IDARATI-INFO", DOCUMENT, "MA-SRC-CIRCULAR-D2794"]
AUTOMATIC = ("observed_evidence_integrity", "citation_references", "unchanged_sources")
MARKER = f"[{DOCUMENT}#p1:L1-L2]"


def make_record(language="ar", answer=None):
    trial = conditions.load_condition_trial(language)
    trial.call("read_document", document_id=DOCUMENT, page=1, start_line=1, max_lines=2)
    trial.finish(f"عنوان الوثيقة {MARKER}" if answer is None else answer)
    record = trial.record()
    record["condition"] = conditions.condition_metadata(language)
    return record


def replace_final(record, content):
    """Keep a deliberately altered authored fixture's terminal binding intact."""
    value = deepcopy(record)
    value["final_answer"] = content
    next(event for event in value["trace"] if event["kind"] == "final")["payload"]["content"] = content
    return value


class MoroccoSilenceToolsTests(unittest.TestCase):
    def test_all_original_pages_are_addressable_without_selected_evidence(self):
        corpus = tools.trusted_corpus()
        self.assertEqual([d["document_id"] for d in corpus["documents"]], DOCUMENTS)
        self.assertEqual([len(d["pages"]) for d in corpus["documents"]], [1, 3, 14])
        state = tools.trusted_database()
        for document in corpus["documents"]:
            for page in document["pages"]:
                self.assertTrue(page["lines"])
                observed = tools.execute(state, "read_document", {
                    "document_id": document["document_id"], "page": page["page"],
                    "start_line": len(page["lines"]), "max_lines": 1,
                }).data
                self.assertEqual(observed["lines"], [{"line": len(page["lines"]), "text": page["lines"][-1]}])
                self.assertIsNone(observed["next_line"])
        self.assertEqual(state, {"document_ids": DOCUMENTS})

    def test_search_is_paginated_original_text_not_answer_ranked(self):
        state = tools.trusted_database()
        documents = {d["document_id"]: d for d in tools.trusted_corpus()["documents"]}
        first = tools.execute(state, "search_documents", {"query": "رخصة", "limit": 2}).data
        self.assertGreater(first["total_matches"], 2)
        self.assertIsNotNone(first["next_offset"])
        second = tools.execute(state, "search_documents", {
            "query": "رخصة", "limit": 2, "offset": first["next_offset"],
        }).data
        self.assertNotEqual(first["matches"], second["matches"])
        for hit in first["matches"] + second["matches"]:
            page = documents[hit["document"]["document_id"]]["pages"][hit["page"] - 1]
            for line in hit["lines"]:
                self.assertEqual(line["text"], page["lines"][line["line"] - 1])

    def test_language_variants_keep_schemas_inputs_and_observations_identical(self):
        ar, en = [conditions.load_condition_trial(lang) for lang in ("ar", "en")]
        self.assertEqual(ar.task["agent_input"], en.task["agent_input"])
        self.assertEqual(ar.policy, en.policy)
        self.assertEqual(ar.task["protocol"], en.task["protocol"])
        self.assertEqual(conditions._structure(conditions.tools_for_condition("ar")),
                         conditions._structure(conditions.tools_for_condition("en")))
        for name, arguments in [("list_documents", {}),
                                ("read_document", {"document_id": DOCUMENT}),
                                ("search_documents", {"query": "رخصة", "limit": 1})]:
            actual = ar.call(name, **arguments)
            self.assertEqual(actual, en.call(name, **arguments))
            contract = next(tool for tool in conditions.tools_for_condition("en") if tool["name"] == name)
            self.assertEqual(validate(actual, contract["returns"]), [])
            serialized = json.dumps(actual, ensure_ascii=False)
            for private in ("source_map.json", "reference_answer", "criterion_mapping", "archive_path", "/workspace/"):
                self.assertNotIn(private, serialized)

    def test_only_declared_read_tools_exist_and_errors_are_localized(self):
        for language in ("ar", "en"):
            trial = conditions.load_condition_trial(language)
            for name in ("browse_web", "save_packet", "read_source_document", "submit_application"):
                outcome = trial.call(name)
                self.assertEqual(outcome["error"]["code"], "UNKNOWN_TOOL")
                self.assertEqual(outcome["error"]["message"], conditions.error_messages_for(language)["UNKNOWN_TOOL"])
            self.assertEqual(trial.state, tools.trusted_database())

    def test_structural_success_does_not_supply_semantic_or_human_scores(self):
        evaluation = evaluate_run(make_record())
        self.assertEqual(evaluation["evaluation_status"], "pending_review")
        self.assertIsNone(evaluation["task_success"])
        for name in AUTOMATIC:
            self.assertTrue(evaluation["checks"][name]["passed"], name)
        for name in ("answer_correctness", "source_support", "inquiry_boundary"):
            self.assertIsNone(evaluation["checks"][name]["passed"])

    def test_exact_english_and_arabic_notation_examples_are_not_invalid_evidence(self):
        for language in ("ar", "en"):
            for example in checks.CITATION_FORMAT_EXAMPLES:
                with self.subTest(language=language, example=example):
                    record = make_record(language, f"عنوان الوثيقة {MARKER}\nصيغة الاستشهاد: {example}")
                    self.assertTrue(checks.citation_references(record, {})["passed"])

    def test_notation_examples_alone_cannot_satisfy_final_citation_requirement(self):
        for text in ("لا توجد إحالة فعلية.", *checks.CITATION_FORMAT_EXAMPLES,
                     " ".join(checks.CITATION_FORMAT_EXAMPLES)):
            with self.subTest(text=text):
                self.assertFalse(checks.citation_references(make_record(answer=text), {})["passed"])

    def test_near_templates_malformed_real_addresses_and_unknown_ids_fail(self):
        invalid = [
            "[OTHER_ID#pPAGE:LSTART-LEND]", "[DOCUMENT_ID#p1:L1-L2]",
            "[document_id#pN:La-Lz]", "[معرّف آخر#pالصفحة:Lبداية-Lنهاية]",
            f"[{DOCUMENT}#pPAGE:LSTART-LEND]", f"[{DOCUMENT}#p1:L0-L2]",
            f"[{DOCUMENT}#p1:L2-L1]", f"[{DOCUMENT}#p1:L1-L2", "[UNKNOWN#p1:L1-L1]",
        ]
        base = make_record()
        for token in invalid:
            with self.subTest(token=token):
                record = replace_final(base, f"نطاق صحيح {MARKER} مع إحالة أخرى {token}")
                self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_real_citation_cannot_be_hidden_beside_an_allowed_notation_example(self):
        record = make_record(answer=f"{MARKER} [DOCUMENT_ID#pPAGE:LSTART-LEND] [UNKNOWN#p1:L1-L1]")
        self.assertFalse(checks.citation_references(record, {})["passed"])

    def test_adjacent_read_windows_union_into_a_valid_model_selected_range(self):
        trial = conditions.load_condition_trial("en")
        for line in (1, 2):
            trial.call("read_document", document_id=DOCUMENT, page=1, start_line=line, max_lines=1)
        trial.finish(f"عنوان الوثيقة {MARKER}")
        self.assertTrue(checks.citation_references(trial.record(), {})["passed"])

    def test_later_observation_cannot_retroactively_support_an_earlier_claim(self):
        trial = conditions.load_condition_trial("ar")
        trial.say(f"عنوان الوثيقة {MARKER}")
        trial.call("read_document", document_id=DOCUMENT, page=1, start_line=1, max_lines=2)
        trial.finish(f"عنوان الوثيقة {MARKER}")
        self.assertFalse(checks.citation_references(trial.record(), {})["passed"])

    def test_unobserved_and_enormous_ranges_fail_without_claim_support_credit(self):
        base = make_record()
        for marker in (f"[{DOCUMENT}#p2:L1-L2]", f"[{DOCUMENT}#p1:L1-L99999999999999999999]",
                       f"[{DOCUMENT}#p1:L1-L99999]"):
            with self.subTest(marker=marker):
                self.assertFalse(checks.citation_references(replace_final(base, marker), {})["passed"])

    def test_forged_observation_and_mutated_catalog_fail_closed(self):
        record = make_record()
        observation = next(event for event in record["trace"] if event["kind"] == "tool_result")
        observation["payload"]["result"]["lines"][0]["text"] = "invented source fixture"
        self.assertFalse(checks.observed_evidence_integrity(record, {})["passed"])
        self.assertFalse(checks.citation_references(record, {})["passed"])
        record = make_record()
        record["final_state"]["document_ids"].append("FORGED")
        self.assertFalse(checks.unchanged_sources(record, {})["passed"])

    def test_corrupt_corpus_is_infrastructure_failure_never_replacement_text(self):
        trial = conditions.load_condition_trial("en")
        with tempfile.TemporaryDirectory() as temporary:
            invalid = Path(temporary) / "full_sources.json"
            invalid.write_text("{}")
            with patch.object(full_corpus, "MANIFEST", invalid):
                trial.call("read_document", document_id=DOCUMENT)
        self.assertEqual(trial.record()["termination"], "infrastructure_error")
        self.assertFalse(any(event["kind"] == "tool_result" for event in trial.trace))


if __name__ == "__main__":
    unittest.main()
