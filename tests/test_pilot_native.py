"""Portable original-ten controls retain the native trial, rules and grading."""
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
import unittest

from integrations.pilot_native.pack import PortableNativePack, verified_source
from integrations.team_engine.bridge import TeamSession
from runtime.runner import ReplayAgent
from runtime.lifecycle import DRIVER_VERSION

ROOT = Path(__file__).resolve().parents[1]


class PortableNativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = PortableNativePack(ROOT, {"pack_id": "sarj-pilot-native-ar", "status": "development_benchmark"})
        cls.tasks = cls.pack.tasks()

    def test_all_original_ten_reuse_unchanged_native_session_and_grader(self):
        self.assertEqual(len(self.tasks), 10)
        with patch("integrations.team_engine.bridge.snapshot", side_effect=AssertionError("Git archive must not be used")):
            for task in self.tasks:
                with self.subTest(task=task["task_id"]):
                    record = self.pack.run(task, self.pack.reference(task))
                    record["execution_kind"] = "authored_reference_replay"
                    self.assertEqual(record["termination"], "final")
                    self.assertEqual(record["execution_runtime"]["driver"], DRIVER_VERSION)
                    result = self.pack.grade(task, record)
                    self.assertFalse(any(c["passed"] is False for c in result["checks"].values()))
                    self.assertIsNone(result["task_success"])
                    self.assertEqual(result["status"], "pending_review")

    def test_original_ten_empty_agent_fails_required_checks(self):
        for task in self.tasks:
            with self.subTest(task=task["task_id"]):
                record = self.pack.run(task, ReplayAgent([{"type": "final", "content": "تم."}]))
                result = self.pack.grade(task, record)
                self.assertFalse(result["task_success"])
                self.assertTrue(any(c["required"] and c["passed"] is False for c in result["checks"].values()))

    def test_resource_locations_are_portable_but_native_task_is_original(self):
        task = self.tasks[0]
        for field in ("db_ref", "tools_ref", "policy_ref"):
            self.assertTrue((ROOT / task["environment"][field]).is_file())
        session = self.pack.open_session(task)
        try:
            self.assertIs(type(session), TeamSession)
            session.step({"type": "final", "content": "لم أنفذ شيئاً."})
            original = session.record()["team_record"]["task"]
            self.assertNotEqual(original["environment"]["tools_ref"], task["environment"]["tools_ref"])
            self.assertEqual(original["agent_input"], task["agent_input"])
            self.assertEqual(original["evaluation"], task["evaluation"])
            self.assertEqual(original["protocol"], task["protocol"])
        finally:
            session.close()

    def test_model_cannot_use_exact_question_scripted_user(self):
        with self.assertRaises(ValueError):
            self.pack.validate_agent({"type": "inspect"})
        self.pack.validate_agent({"type": "reference"})

    def test_provenance_pins_source_without_execution_cache(self):
        source, manifest = verified_source(ROOT)
        self.assertEqual(set(manifest["task_ids"]), {t["task_id"] for t in self.tasks})
        self.assertFalse(any(name.split("/")[0] in {"curation", "runs", "experiments"} for name in manifest["files"]))
        with patch("integrations.team_engine.bridge.snapshot", side_effect=AssertionError("No Git object lookup")):
            provenance = self.pack.provenance()
        self.assertIn("integrations/pilot_native/source_manifest.json", provenance["files"])
        self.assertNotIn("git_tree", provenance)

    def test_mutated_registered_task_cannot_enter_native_session(self):
        task = deepcopy(self.tasks[0])
        task["protocol"]["limits"]["max_tool_calls"] = 1000
        with self.assertRaises(ValueError):
            self.pack.open_session(task)

    def test_latest_native_alias_shares_execution_identity(self):
        from runtime.packs import EvaluationPack, PackRegistry
        from runtime.experiments import select_tasks
        legacy = EvaluationPack(ROOT, {"pack_id": "team-current"})
        legacy._tasks = deepcopy(self.tasks)
        registry = PackRegistry()
        registry.register(self.pack)
        registry.register(legacy)
        config = {"packs": [self.pack.id, legacy.id], "task_ids": [self.tasks[0]["task_id"]]}
        with self.assertRaises(ValueError):
            select_tasks(config, registry)


if __name__ == "__main__":
    unittest.main()
