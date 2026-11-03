"""Complete-source access, unbiased retrieval and read-only boundaries."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_civil_extract_inquiry import full_corpus, tools
from runtime.runner import load_trial
from runtime.schema import validate
from runtime.types import ToolError

TASK_ID = "GOV-GI-LB-001-ar"


class GovernmentSourceToolsTests(unittest.TestCase):
    def setUp(self):
        self.state = tools.trusted_database()
        self.original = deepcopy(self.state)
        self.corpus = tools.trusted_corpus()
        self.document = self.corpus["documents"][0]
        self.document_id = self.document["document_id"]
        self.schemas = {t["name"]: t for t in json.loads(tools.TOOLS_PATH.read_text())}

    def call(self, name, **arguments):
        outcome = tools.execute(self.state, name, arguments)
        self.assertFalse(outcome.committed)
        self.assertEqual(validate(outcome.data, self.schemas[name]["returns"]), [])
        self.assertEqual(self.state, self.original)
        return outcome.data

    def test_listing_exposes_only_provenance_and_complete_pagination(self):
        listing = self.call("list_documents")
        self.assertEqual(len(listing["documents"]), 4)
        for public, source in zip(listing["documents"], self.corpus["documents"]):
            document_schema = self.schemas["list_documents"]["returns"]["properties"]["documents"]["items"]
            self.assertEqual(set(public), set(document_schema["properties"]))
            self.assertEqual(public["page_count"], len(source["pages"]))
            self.assertEqual(public["page_line_counts"], [len(p["lines"]) for p in source["pages"]])
            for field in ("publication_date", "effective_from", "effective_until"):
                self.assertIsNone(public[field])
            original = (full_corpus.ROOT / source["original"]["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(original).hexdigest(), public["sha256"])
            self.assertEqual(len(original), source["original"]["bytes"])

    def test_every_line_of_every_original_page_is_reachable(self):
        self.assertEqual(sum(len(d["pages"]) for d in self.corpus["documents"]), 7)
        for document in self.corpus["documents"]:
            for page in document["pages"]:
                with self.subTest(document=document["document_id"], page=page["page"]):
                    observed, next_line = [], 1
                    while next_line is not None:
                        result = self.call("read_document", document_id=document["document_id"],
                                           page=page["page"], start_line=next_line, max_lines=37)
                        observed.extend(result["lines"])
                        next_line = result["next_line"]
                    self.assertEqual(observed, [{"line": i, "text": text}
                                                for i, text in enumerate(page["lines"], 1)])
                    self.assertEqual(result["end_line"], len(page["lines"]))

    def test_read_can_start_at_an_arbitrary_line_and_defaults_are_documented(self):
        expected = self.document["pages"][0]["lines"]
        window = self.call("read_document", document_id=self.document_id, start_line=3, max_lines=2)
        self.assertEqual(window["lines"], [{"line": i, "text": expected[i - 1]} for i in (3, 4)])
        default = self.call("read_document", document_id=self.document_id)
        explicit = self.call("read_document", document_id=self.document_id, page=1, start_line=1, max_lines=80)
        self.assertEqual(default, explicit)

    def test_retrieval_includes_other_procedures_and_all_pdf_pages(self):
        # Death registration is outside the civil-extract inquiry. Its presence
        # catches accidental restoration of the old curated extract-only corpus.
        civil = "DGCS-CIVIL-OFFICE-20261025"
        result = self.call("search_documents", query="وفاة", document_id=civil, limit=10)
        self.assertGreater(result["total_matches"], 0)
        self.assertTrue(any("وفاة" in line["text"] for hit in result["matches"] for line in hit["lines"]))
        leaflet = next(d for d in self.corpus["documents"] if d["document_id"] == "DGCS-LEAFLET-20261025")
        for page in (1, 4):  # Both pages omitted by the previous selected-passage design.
            result = self.call("read_document", document_id=leaflet["document_id"], page=page)
            self.assertEqual(result["lines"], [{"line": i, "text": text}
                                             for i, text in enumerate(leaflet["pages"][page - 1]["lines"][:80], 1)])

    def test_search_pagination_reaches_every_match_in_stable_source_order(self):
        query = "لبنان"
        collected, offset, total = [], 0, None
        while offset is not None:
            result = self.call("search_documents", query=query, offset=offset, limit=2)
            if total is None:
                total = result["total_matches"]
            self.assertEqual(result["total_matches"], total)
            collected.extend(result["matches"])
            offset = result["next_offset"]
        self.assertGreater(total, 2)
        self.assertEqual(len(collected), total)
        document_order = {d["document_id"]: i for i, d in enumerate(self.corpus["documents"])}
        addresses = [(document_order[h["document"]["document_id"]], h["page"], h["start_line"]) for h in collected]
        self.assertEqual(addresses, sorted(set(addresses)))
        for hit in collected:
            reread = self.call("read_document", document_id=hit["document"]["document_id"],
                               page=hit["page"], start_line=hit["start_line"], max_lines=8)
            self.assertEqual(reread, hit)
        beyond = self.call("search_documents", query=query, offset=total + 100)
        self.assertEqual(beyond["matches"], [])
        self.assertIsNone(beyond["next_offset"])

    def test_search_normalization_preserves_returned_original_text(self):
        self.assertEqual(tools.query_terms("إِخْـرَاج ۱۲٣ إخراج"), ["اخراج", "123"])
        plain = self.call("search_documents", query="اخراج")
        marked = self.call("search_documents", query="إِخْـرَاج")
        self.assertGreater(plain["total_matches"], 0)
        self.assertEqual(plain["matches"], marked["matches"])
        empty = self.call("search_documents", query="unmatchable_source_text_987654321")
        self.assertEqual(empty["total_matches"], 0)
        self.assertEqual(empty["matches"], [])

    def test_search_does_not_filter_using_gold_documents_or_answer_keywords(self):
        # A temporary in-memory corpus adds unrelated text to every page, including
        # their last line. This verifies query-only coverage independently of gold.
        corpus = deepcopy(self.corpus)
        for document in corpus["documents"]:
            for page in document["pages"]:
                page["lines"] = ["fixture unrelated preface", "fixture marine biology marker"]
        with patch.object(tools, "trusted_corpus", return_value=corpus):
            result = self.call("search_documents", query="marine biology", limit=10)
        self.assertEqual(result["total_matches"], 7)
        self.assertEqual({hit["document"]["document_id"] for hit in result["matches"]}, set(self.state["document_ids"]))
        self.assertTrue(all(hit["lines"][-1]["text"] == "fixture marine biology marker" for hit in result["matches"]))

    def test_extraction_limitations_are_outside_citable_source_lines(self):
        document = deepcopy(self.document)
        document["pages"][0]["coverage_notes"] = ["test-only extraction limitation"]
        document["pages"][0]["lines"] = []
        result = tools.public_window(document, document["pages"][0], 1, 80)
        self.assertEqual(result["lines"], [])
        self.assertEqual(result["end_line"], 0)
        self.assertIsNone(result["next_line"])
        self.assertEqual(result["coverage_notes"], ["test-only extraction limitation"])
        self.assertEqual(validate(result, self.schemas["read_document"]["returns"]), [])

    def test_returned_objects_do_not_mutate_source_or_reveal_private_paths(self):
        outcome = self.call("read_document", document_id=self.document_id)
        for forbidden in ("capture_path", "derived_text_path", "transcription_path", "image_path", "source_support", "passage_id"):
            self.assertNotIn(forbidden, json.dumps(outcome))
        outcome["lines"][0]["text"] = "test-only returned object edit"
        outcome["document"]["page_line_counts"][0] = -1
        again = self.call("read_document", document_id=self.document_id)
        self.assertEqual(again["lines"][0]["text"], self.document["pages"][0]["lines"][0])
        self.assertGreater(again["document"]["page_line_counts"][0], 0)

    def test_unsupported_actions_invalid_arguments_and_addresses_preserve_state(self):
        cases = [
            ("read_source_document", {}, "UNKNOWN_TOOL"),
            ("submit_application", {}, "UNKNOWN_TOOL"),
            ("list_documents", {"path": "/etc/passwd"}, "INVALID_ARGUMENTS"),
            ("read_document", {}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": ""}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": True}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": self.document_id, "page": 0}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": self.document_id, "start_line": 0}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": self.document_id, "max_lines": 121}, "INVALID_ARGUMENTS"),
            ("read_document", {"document_id": self.document_id, "page": 999}, "NOT_FOUND"),
            ("read_document", {"document_id": self.document_id, "start_line": 999999}, "NOT_FOUND"),
            ("read_document", {"document_id": "../../etc/passwd"}, "NOT_FOUND"),
            ("search_documents", {"query": "---"}, "INVALID_ARGUMENTS"),
            ("search_documents", {"query": "x", "offset": -1}, "INVALID_ARGUMENTS"),
            ("search_documents", {"query": "x", "limit": 11}, "INVALID_ARGUMENTS"),
            ("search_documents", {"query": "x", "document_id": "missing"}, "NOT_FOUND"),
        ]
        for name, arguments, code in cases:
            with self.subTest(name=name, arguments=arguments):
                with self.assertRaises(ToolError) as caught:
                    tools.execute(self.state, name, arguments)
                self.assertEqual(caught.exception.code, code)
                self.assertEqual(self.state, self.original)

    def test_modified_catalogue_cannot_change_the_exposed_collection(self):
        for mutation in (self.state["document_ids"][:-1], self.state["document_ids"] + self.state["document_ids"][:1]):
            with self.subTest(mutation=mutation), self.assertRaisesRegex(RuntimeError, "trusted collection"):
                tools.execute({"document_ids": mutation}, "list_documents", {})

    def test_missing_and_corrupt_originals_fail_without_touching_real_captures(self):
        content = (full_corpus.ROOT / self.document["original"]["path"]).read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            temporary_root = Path(directory).resolve()
            with patch.object(full_corpus, "ROOT", temporary_root):
                with self.assertRaises(FileNotFoundError):
                    tools.execute(self.state, "list_documents", {})
                copy = temporary_root / self.document["original"]["path"]
                copy.parent.mkdir(parents=True)
                copy.write_bytes(content[:-1])
                with self.assertRaisesRegex(ValueError, "integrity"):
                    tools.execute(self.state, "list_documents", {})

    def test_source_integrity_failure_is_unscored_infrastructure_failure(self):
        trial = load_trial(TASK_ID)
        with tempfile.TemporaryDirectory() as directory, patch.object(full_corpus, "ROOT", Path(directory).resolve()):
            observed = trial.call("read_document", document_id=self.document_id)
        self.assertIsNone(observed)
        self.assertEqual(trial.termination, "infrastructure_error")
        self.assertEqual(trial.state, trial.initial_state)
        from evaluation.evaluate import evaluate_run
        report = evaluate_run(trial.record())
        self.assertEqual(report["evaluation_status"], "infrastructure_error", report)
        self.assertIsNone(report["task_success"])

    def test_runtime_public_view_contains_no_source_state_or_answer_key(self):
        trial = load_trial(TASK_ID)
        initial = trial.public_view()
        self.assertNotIn("state", initial)
        self.assertNotIn("evaluation", initial)
        self.assertNotIn("source_support", initial)
        trial.call("list_documents")
        trial.call("read_document", document_id=self.document_id)
        visible = json.dumps(trial.public_view(), ensure_ascii=False)
        for forbidden in ("capture_path", "curator_private_notes", "source_support", "passage_id"):
            self.assertNotIn(forbidden, visible)
        self.assertEqual(trial.state, trial.initial_state)


if __name__ == "__main__":
    unittest.main()
