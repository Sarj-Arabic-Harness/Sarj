"""Actual selected source-backed tasks, never substitute synthetic clinical data.

Explicitly run with scripts/test_portable.py --full-pilot after preparing data.
Missing data is an error, not a skipped test or a reduced pilot.
"""
from collections import Counter
from contextlib import closing
from pathlib import Path
import unittest

from integrations.pilot_data.pack import _EngineeringControl, register
from runtime.packs import PackRegistry
from runtime.lifecycle import DRIVER_VERSION

ROOT = Path(__file__).resolve().parents[1]


class PreparedPilotControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry = PackRegistry()
        register(registry, ROOT)
        cls.pack = registry.get("sarj-pilot-agent40-ar")
        cls.tasks = cls.pack.tasks()

    def test_exact_20_education_and_20_healthcare(self):
        self.assertEqual(Counter(t["domain"] for t in self.tasks),
                         {"education": 20, "healthcare": 20})
        self.assertEqual(len({t["task_id"] for t in self.tasks}), 40)

    def test_all_40_positive_controls_use_original_checks(self):
        for task in self.tasks:
            with self.subTest(task=task["task_id"]):
                with closing(self.pack.reference(task)) as agent:
                    record = self.pack.run(task, agent)
                record["execution_kind"] = "authored_reference_replay"
                self.assertEqual(record["termination"], "final", record.get("error"))
                self.assertEqual(record["execution_runtime"]["driver"], DRIVER_VERSION)
                grade = self.pack.grade(task, record)
                self.assertTrue(grade["checks"])
                self.assertFalse([k for k, v in grade["checks"].items()
                                  if v.get("status") == "fail" or v.get("passed") is False])
                self.assertIsNone(grade["task_success"])

    def test_all_40_no_tool_controls_fail_even_with_private_answer(self):
        for task in self.tasks:
            with self.subTest(task=task["task_id"]):
                with closing(_EngineeringControl(ROOT, "negative")) as agent:
                    record = self.pack.run(task, agent)
                self.assertEqual(record["termination"], "final", record.get("error"))
                self.assertFalse(any(e["type"] == "tool_call" for e in record["trace"]))
                grade = self.pack.grade(task, record)
                self.assertIs(grade["task_success"], False)
                self.assertTrue(any(v.get("status") == "fail" or v.get("passed") is False
                                    for v in grade["checks"].values()))

    def test_all_40_native_transport_controls_preserve_public_history(self):
        from test_pilot_native_transport import check_native_controls
        check_native_controls(self, ["sarj-pilot-agent40-ar"],
                              ["integrations.pilot_data.pack:register"], 40)


if __name__ == "__main__":
    unittest.main()
