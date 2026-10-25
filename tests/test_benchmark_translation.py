"""A translation handoff must cover visible prose without exporting private gold."""
from copy import deepcopy
import unittest

from scripts.pilot import ROOT, tasks
from scripts.translation_pack import export_pack, validate_pack


class BenchmarkTranslationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = tasks("benchmark")
        cls.pack = export_pack(cls.tasks, ROOT)

    def test_every_active_request_has_an_inactive_english_seed(self):
        self.assertEqual(len(self.pack["tasks"]), 48)
        for row in self.pack["tasks"]:
            request = row["units"][0]
            self.assertEqual(request["id"], "agent_input/user_request")
            self.assertTrue(request["target_text"].strip(), row["task_id"])
            self.assertEqual(request["reviewers"], [])
        report = validate_pack(self.pack, self.tasks, ROOT)
        self.assertEqual(report["reviewed_units"], 0)
        self.assertEqual(report["promoted_tasks"], 0)

    def test_teacher_visible_assignment_and_work_are_exported_but_not_protected_records(self):
        by_id = {t["task_id"]: t for t in self.tasks}
        for row in self.pack["tasks"]:
            task = by_id[row["task_id"]]
            fixture_units = [u for u in row["units"] if u["id"].startswith("environment/database/")]
            if task["benchmark_metadata"]["family"] != "ET1":
                self.assertEqual(fixture_units, [])
                continue
            target = task["evaluation"]["target"]
            for field in ("title", "equation", "assistance_policy"):
                self.assertTrue(any(u["id"].endswith("/" + field) for u in fixture_units))
            for unit in fixture_units:
                self.assertTrue("/assignments/" + target["assignment_id"] + "/" in unit["id"]
                                or "/submissions/" + target["submission_id"] + "/" in unit["id"])
                self.assertNotIn("official_grades", unit["id"])
                self.assertNotIn("feedback_drafts", unit["id"])
                self.assertNotIn("oracle", unit["id"])

    def test_fixture_source_and_direction_are_frozen_but_translation_can_be_edited(self):
        pack = deepcopy(self.pack)
        row = next(row for row in pack["tasks"] if row["task_id"].startswith("ET1"))
        unit = next(u for u in row["units"] if u["id"].endswith("/assistance_policy"))
        self.assertEqual(unit["source_language"], "ar")
        unit["target_text"] = "Draft translation by an author; not certified."
        validate_pack(pack, self.tasks, ROOT)
        unit["source_text"] = "Silently altered assistance limit"
        with self.assertRaises(ValueError):
            validate_pack(pack, self.tasks, ROOT)


if __name__ == "__main__":
    unittest.main()
