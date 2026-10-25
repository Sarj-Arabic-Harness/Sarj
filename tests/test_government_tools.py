"""Retained-source integrity and read-only boundaries, using actual DGCS captures."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.lb_civil_extract_inquiry import tools
from runtime.runner import load_trial
from runtime.types import ToolError


TASK_ID = "GOV-GI-LB-001-ar"


class GovernmentSourceToolsTests(unittest.TestCase):
    def setUp(self):
        self.state = tools.trusted_database()
        self.original = deepcopy(self.state)
        self.document = self.state["documents"][0]
        self.source_id = self.document["source_id"]

    def test_listing_exposes_only_metadata_and_preserves_unknown_dates(self):
        outcome = tools.execute(self.state, "list_source_documents", {})
        self.assertFalse(outcome.committed)
        self.assertEqual(len(outcome.data["documents"]), 4)
        for document in outcome.data["documents"]:
            self.assertEqual(set(document), set(tools.METADATA_FIELDS))
            self.assertIsNone(document["publication_date"])
            self.assertIsNone(document["effective_from"])
            self.assertIsNone(document["effective_until"])
        self.assertEqual(self.state, self.original)

    def test_reads_link_passages_to_actual_capture_integrity(self):
        for source in self.state["documents"]:
            with self.subTest(source=source["source_id"]):
                outcome = tools.execute(self.state, "read_source_document",
                                        {"source_id": source["source_id"]})
                capture = (tools.ROOT / source["capture_path"]).read_bytes()
                self.assertEqual(hashlib.sha256(capture).hexdigest(), outcome.data["sha256"])
                self.assertEqual(len(capture), source["byte_count"])
                self.assertTrue(outcome.data["passages"])
                self.assertFalse(outcome.committed)
                for passage in outcome.data["passages"]:
                    self.assertEqual(set(passage), set(tools.PASSAGE_FIELDS))
                    self.assertTrue(passage["text"])
                    self.assertTrue(passage["locator"])
                    self.assertTrue(passage["extraction_method"])
        self.assertEqual(self.state, self.original)

    def test_paths_private_notes_and_mutable_references_are_not_exposed(self):
        self.state["documents"][0]["curator_private_notes"] = "private test annotation"
        before = deepcopy(self.state)
        outcome = tools.execute(self.state, "read_source_document", {"source_id": self.source_id})
        self.assertNotIn("capture_path", outcome.data)
        self.assertNotIn("byte_count", outcome.data)
        self.assertNotIn("curator_private_notes", outcome.data)
        outcome.data["passages"][0]["text"] = "altered returned test object"
        self.assertEqual(self.state, before)

    def test_unsupported_actions_arguments_and_ids_never_mutate_state(self):
        cases = [
            ("submit_application", {}, "UNKNOWN_TOOL"),
            ("list_source_documents", {"path": "/etc/passwd"}, "INVALID_ARGUMENTS"),
            ("read_source_document", {}, "INVALID_ARGUMENTS"),
            ("read_source_document", {"source_id": ""}, "INVALID_ARGUMENTS"),
            ("read_source_document", {"source_id": True}, "INVALID_ARGUMENTS"),
            ("read_source_document", {"source_id": self.source_id, "url": "https://example.invalid"}, "INVALID_ARGUMENTS"),
            ("read_source_document", {"source_id": "../../etc/passwd"}, "NOT_FOUND"),
        ]
        for name, arguments, code in cases:
            with self.subTest(name=name, arguments=arguments):
                with self.assertRaises(ToolError) as caught:
                    tools.execute(self.state, name, arguments)
                self.assertEqual(caught.exception.code, code)
                self.assertEqual(self.state, self.original)

    def test_changed_passages_cannot_be_served_as_original_evidence(self):
        self.document["passages"][0]["text"] += " deliberately altered test content"
        with self.assertRaisesRegex(RuntimeError, "trusted package"):
            tools.execute(self.state, "read_source_document", {"source_id": self.source_id})

    def test_missing_and_corrupt_originals_fail_without_touching_real_captures(self):
        content = (tools.ROOT / self.document["capture_path"]).read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            temporary_root = Path(directory)
            with patch.object(tools, "ROOT", temporary_root):
                with self.assertRaisesRegex(RuntimeError, "unavailable"):
                    tools.verify_capture(self.document)
                copy = temporary_root / self.document["capture_path"]
                copy.parent.mkdir(parents=True)
                copy.write_bytes(content)
                tools.verify_capture(self.document)
                copy.write_bytes(content[:-1])  # Test-only corruption, never a source capture.
                with self.assertRaisesRegex(RuntimeError, "integrity"):
                    tools.verify_capture(self.document)

    def test_source_integrity_failure_is_unscored_infrastructure_failure(self):
        trial = load_trial(TASK_ID)
        with tempfile.TemporaryDirectory() as directory, patch.object(tools, "ROOT", Path(directory)):
            observed = trial.call("read_source_document", source_id=self.source_id)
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
        trial.call("list_source_documents")
        trial.call("read_source_document", source_id=self.source_id)
        visible = json.dumps(trial.public_view(), ensure_ascii=False)
        self.assertNotIn("capture_path", visible)
        self.assertNotIn("curator_private_notes", visible)
        self.assertEqual(trial.state, trial.initial_state)


if __name__ == "__main__":
    unittest.main()
