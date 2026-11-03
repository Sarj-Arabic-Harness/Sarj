"""Construction validation covers package tasks as well as domain examples."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime.batch_reference import PACKAGES
from runtime.runner import ROOT
from scripts import validate as construction


class BatchConstructionTests(unittest.TestCase):
    def setUp(self):
        construction.ERRORS.clear()
        self.taxonomy = json.loads((ROOT / "templates/taxonomy.json").read_text())
        self.data = {p.resolve(): json.loads(p.read_text()) for folder in (ROOT / "domains", ROOT / "evaluation")
                     for p in folder.rglob("*.json")}

    def tearDown(self):
        construction.ERRORS.clear()

    def test_frozen_snapshots_are_separate_from_authored_construction_scope(self):
        self.assertTrue(construction.included(ROOT / "domains/commercial/scenarios/ae_pending_refund/task.json"))
        self.assertTrue(construction.included(ROOT / "experiments/README.md"))
        self.assertTrue(construction.included(ROOT / "experiments/packages/README.md"))
        self.assertTrue(construction.included(ROOT / "experiments/colab/README.md"))
        self.assertFalse(construction.included(ROOT / "experiments/packages/sarj-openai-api-v2/snapshot/domains/commercial/task.json"))

    def check_packages(self, data=None, ids=None):
        collected = []
        ids = set() if ids is None else ids
        with patch.dict(construction.DATA, self.data if data is None else data, clear=True):
            construction.check_registered_packages(self.taxonomy, ids, {}, collected)
        return collected, ids

    def test_all_registered_package_files_receive_full_task_checks(self):
        collected, ids = self.check_packages()
        self.assertEqual(construction.ERRORS, [])
        legacy_packages = {task["task_id"] for task, _ in collected
                           if task["domain"] in {"islamic", "commercial"}}
        self.assertEqual(legacy_packages, set(PACKAGES))
        self.assertEqual(ids, set(PACKAGES) | {"GOV-GI-LB-001-ar", "GOV-TA-EG-001-ar",
                                             "GOV-GI-AE-001-ar", "GOV-TA-LB-002-ar",
                                             "GOV-GI-JO-001-ar"})
        self.assertEqual({task["task_id"] for task, _ in collected}, ids)
        data = deepcopy(self.data)
        path = ROOT / PACKAGES["COM-GI-001-ar"] / "task.json"
        data[path]["task_types"] = ["nonexistent_task_type"]
        self.check_packages(data)
        self.assertTrue(any("unknown labels" in error and "ae_pending_refund/task.json" in error
                            for error in construction.ERRORS))

    def test_package_ids_share_duplicate_detection_with_domain_scaffolds(self):
        self.check_packages(ids={"ISL-TA-001-ar"})
        self.assertTrue(any("duplicate task_id" in error for error in construction.ERRORS))

    def test_package_dialect_links_are_checked_against_collected_tasks(self):
        data = deepcopy(self.data)
        path = ROOT / PACKAGES["COM-GI-001-ar"] / "task.json"
        task = data[path]
        task["language"]["variety"] = "Lebanese"
        task["evaluation"]["axes"]["robustness"].update(
            role="dialect_variant", baseline_task_id="MISSING-BASELINE")
        collected, _ = self.check_packages(data)
        construction.check_baseline_links(collected)
        self.assertTrue(any("baseline_task_id must reference an existing task" in error
                            and "ae_pending_refund/task.json" in error for error in construction.ERRORS))

    def test_malformed_manifest_path_is_rejected_without_importing_tool_code(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            base = root / "domains/islamic"
            (base / "scenarios").mkdir(parents=True)
            (base / "tasks.json").write_text("[]")
            (base / "scenarios/manifest.json").write_text(json.dumps({"packages": [
                {"task_id": "BAD", "path": "../../outside"}]}))
            with patch.object(construction, "ROOT", root):
                construction.check_registered_packages(self.taxonomy, set(), {}, [])
        self.assertTrue(any("Invalid scenario package path" in error for error in construction.ERRORS))


if __name__ == "__main__":
    unittest.main()
