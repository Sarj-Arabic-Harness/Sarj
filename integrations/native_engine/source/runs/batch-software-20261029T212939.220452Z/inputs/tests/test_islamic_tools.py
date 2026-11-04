"""Unit checks for read-only source access and private-state separation."""

from copy import deepcopy
import json
from pathlib import Path
import unittest

from domains.islamic.tools import METADATA_FIELDS, execute
from runtime.types import ToolError


ROOT = Path(__file__).resolve().parents[1]
DOCUMENT_ID = "BAYYNAT-FOLLOWUP-2026-10-21"


class IslamicToolsTests(unittest.TestCase):
    def setUp(self):
        self.state = json.loads((ROOT / "domains/islamic/db.json").read_text())
        self.initial = deepcopy(self.state)

    def test_listing_reveals_metadata_only(self):
        result = execute(self.state, "list_service_guides", {
            "service": "religious_inquiry_followup",
        })
        self.assertFalse(result.committed)
        self.assertEqual(len(result.data["documents"]), 1)
        self.assertEqual(set(result.data["documents"][0]), set(METADATA_FIELDS))
        self.assertNotIn("content", result.data["documents"][0])
        self.assertNotIn("protected_records", result.data)
        self.assertEqual(self.state, self.initial)

    def test_read_returns_content_and_provenance(self):
        result = execute(self.state, "read_service_guide", {"document_id": DOCUMENT_ID})
        self.assertFalse(result.committed)
        self.assertEqual(set(result.data), {*METADATA_FIELDS, "content"})
        self.assertTrue(result.data["content"])
        self.assertEqual(result.data["country"], "LB")
        self.assertEqual(result.data["source_url"], "https://www.bayynat.org.lb/faq-form/ar")
        self.assertEqual(self.state, self.initial)

    def test_private_document_fields_are_not_exposed(self):
        self.state["documents"][0]["curator_private_notes"] = "Never expose this."
        result = execute(self.state, "read_service_guide", {"document_id": DOCUMENT_ID})
        self.assertNotIn("curator_private_notes", result.data)

    def test_return_values_cannot_mutate_state(self):
        listing = execute(self.state, "list_service_guides", {
            "service": "religious_inquiry_followup",
        }).data
        reading = execute(self.state, "read_service_guide", {"document_id": DOCUMENT_ID}).data
        listing["documents"][0]["title"] = "changed"
        listing["documents"].clear()
        reading["content"] = "changed"
        self.assertEqual(self.state, self.initial)

    def test_unknown_document_is_a_nonmutating_error(self):
        with self.assertRaises(ToolError) as caught:
            execute(self.state, "read_service_guide", {"document_id": "MISSING"})
        self.assertEqual(caught.exception.code, "NOT_FOUND")
        self.assertEqual(self.state, self.initial)

    def test_unknown_tool_is_a_nonmutating_error(self):
        with self.assertRaises(ToolError) as caught:
            execute(self.state, "submit_inquiry", {})
        self.assertEqual(caught.exception.code, "UNKNOWN_TOOL")
        self.assertEqual(self.state, self.initial)

    def test_empty_matching_collection_is_safe(self):
        self.state["documents"] = []
        result = execute(self.state, "list_service_guides", {
            "service": "religious_inquiry_followup",
        })
        self.assertEqual(result.data, {"documents": []})
        self.assertFalse(result.committed)


if __name__ == "__main__":
    unittest.main()
