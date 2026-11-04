import json
import unittest
from copy import deepcopy
from pathlib import Path

from scripts.pilot import load_json
from scripts.translation_pack import export_pack, validate_pack

ROOT = Path(__file__).resolve().parents[1]


class TranslationPackTests(unittest.TestCase):
    def setUp(self):
        self.tasks = load_json(ROOT / "pilot/education/tasks.json")
        self.pack = export_pack(self.tasks, ROOT)

    def test_original_pack_valid_but_unreviewed(self):
        result = validate_pack(self.pack, self.tasks, ROOT)
        self.assertEqual(result["reviewed_units"], 0)
        self.assertEqual(result["promoted_tasks"], 0)
        self.assertTrue(self.pack["tasks"][0]["units"][0]["target_text"])

    def test_translation_only_edits_allowed(self):
        self.pack["tasks"][0]["units"][0]["target_text"] = "A translation draft"
        self.assertEqual(validate_pack(self.pack, self.tasks, ROOT)["status"], "structurally_valid")

    def test_contract_id_split_source_or_hash_tampering_rejected(self):
        for mutate in (lambda p: p["tasks"][0].update(task_id="other"),
                       lambda p: p["tasks"][0].update(split="test"),
                       lambda p: p["tasks"][0]["units"][0].update(source_text="changed"),
                       lambda p: p["tasks"][0].update(contract_sha256="changed")):
            candidate = deepcopy(self.pack)
            mutate(candidate)
            with self.assertRaises(ValueError):
                validate_pack(candidate, self.tasks, ROOT)

    def test_one_reviewer_cannot_mark_translation_reviewed(self):
        unit = self.pack["tasks"][0]["units"][0]
        unit.update(status="reviewed", reviewers=["test_reviewer_a"])
        with self.assertRaisesRegex(ValueError, "two independent"):
            validate_pack(self.pack, self.tasks, ROOT)

    def test_duplicate_reviewer_with_whitespace_or_case_is_not_independent(self):
        unit = self.pack["tasks"][0]["units"][0]
        unit.update(status="reviewed", reviewers=["test_reviewer_a", "  TEST_REVIEWER_A "])
        with self.assertRaisesRegex(ValueError, "reviewer identifiers"):
            validate_pack(self.pack, self.tasks, ROOT)

    def test_no_private_answer_or_reference_response_exported(self):
        text = json.dumps(self.pack)
        self.assertNotIn('"reference_feedback"', text)
        self.assertNotIn('"reference_response"', text)
        self.assertNotIn('"evaluation"', text)
        self.assertNotIn('"official_grades"', text)


if __name__ == "__main__":
    unittest.main()
