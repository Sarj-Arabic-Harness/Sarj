"""Native subtree integration, actual session parity and isolation controls."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import unittest
import tempfile
from unittest.mock import patch

from integrations.native_engine.bridge import register
from runtime.packs import PackRegistry, ROOT
from runtime.runner import ReplayAgent
from runtime.lifecycle import DRIVER_VERSION


class NativeIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry = PackRegistry()
        register(registry, ROOT)
        cls.packs = [registry.get(name) for name in ("team-current", "government-development")]

    def test_both_fetched_histories_and_frozen_packages_are_preserved(self):
        manifest = json.loads((ROOT / "integrations/native_engine/manifest.json").read_text())
        tree = subprocess.check_output(["git", "ls-tree", "-r", manifest["git_tree"]], cwd=ROOT, text=True)
        self.assertIn("runtime/runner.py", tree)
        for branch, commit in manifest["upstreams"].items():
            expected = subprocess.check_output(["git", "ls-tree", "-r", commit], cwd=ROOT, text=True)
            paths = [line.split("\t", 1)[1] for line in expected.splitlines()]
            for path in paths:
                if (branch == "full-agentic-loop-structure" and path.startswith(("experiments/", "runs/pilot_2026_10_25/"))
                        or branch == "government-domain" and path.startswith("domains/government/")):
                    if path in {item["path"] for item in manifest["local_changes_to_upstream_executables"]}:
                        continue
                    original = subprocess.check_output(["git", "show", commit + ":" + path], cwd=ROOT)
                    actual = (ROOT / manifest["source_prefix"] / path).read_bytes()
                    self.assertEqual(hashlib.sha256(actual).digest(), hashlib.sha256(original).digest(), path)

    def test_native_reference_state_and_required_checks_match_shared_execution(self):
        for pack in self.packs:
            self.assertEqual(pack.validate()["tasks"], pack.expected_task_count)
            for task in pack.tasks():
                with self.subTest(task=task["task_id"]):
                    with pack.worker() as worker:
                        original = worker.request(op="reference", task_id=task["task_id"])
                    record = pack.run(task, pack.reference(task))
                    self.assertEqual(record["termination"], "final")
                    # Return workflows use fresh opaque receipts; their strict
                    # native parity is already checked in the pinned bridge suite.
                    if task["domain"] == "government":
                        self.assertEqual(record["initial_state"], original["initial_state"])
                        self.assertEqual(record["final_state"], original["final_state"])
                    grade = pack.grade(task, record)
                    self.assertTrue(all(check["passed"] is not False for check in grade["checks"].values() if check["required"]))
                    self.assertIsNone(grade["task_success"])
                    self.assertEqual(record["execution_runtime"]["driver"], DRIVER_VERSION)

    def test_government_missing_evidence_is_a_real_required_failure(self):
        pack = self.packs[1]
        for task in pack.tasks():
            record = pack.run(task, ReplayAgent([{"type": "final", "content": "لم أقرأ أي مصدر."}]))
            self.assertEqual(record["initial_state"], record["final_state"])
            grade = pack.grade(task, record)
            self.assertFalse(grade["task_success"])
            self.assertTrue(any(c["required"] and c["passed"] is False for c in grade["checks"].values()))

    def test_native_construction_is_validated_in_its_own_root(self):
        from scripts.validate import included
        self.assertTrue(included(ROOT / "integrations/native_engine/README.md"))
        self.assertFalse(included(ROOT / "integrations/native_engine/source/runtime/runner.py"))
        self.assertFalse(included(ROOT / "integrations/native_engine/source/experiments/packages/README.md"))

    def test_clean_checkout_links_allow_only_declared_generated_artifacts(self):
        from scripts import validate
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            doc = root / "docs/example.md"
            with patch.object(validate, "ROOT", root):
                self.assertTrue(validate.local_link_available(doc, "../curated/PAIR_REVIEW.md"))
                self.assertTrue(validate.local_link_available(doc, "../runs/historical/record.json"))
                self.assertFalse(validate.local_link_available(doc, "../curated/missing-source.json"))
                self.assertFalse(validate.local_link_available(doc, "../runs/README.md"))
                self.assertFalse(validate.local_link_available(doc, "../../outside-record.json"))
                (root / "runs").symlink_to(root.parent)
                self.assertFalse(validate.local_link_available(doc, "../runs/historical/record.json"))

    def test_disabled_government_users_cannot_be_enabled_by_configuration(self):
        pack = self.packs[1]
        with self.assertRaisesRegex(ValueError, "no interactive simulator"):
            pack.configure_user({"mode": "hybrid", "model": "openai/unit-placeholder"})
        pack.configure_user({"mode": "scripted"})
        task = deepcopy(pack.tasks()[0])
        task["agent_input"]["user_request"] += " unregistered alteration"
        with self.assertRaises(ValueError):
            pack.open_session(task)

    def test_execution_selection_preserves_exact_source_blobs(self):
        manifest = json.loads((ROOT / "integrations/native_engine/manifest.json").read_text())
        def blobs(tree):
            raw = subprocess.check_output(["git", "ls-tree", "-r", "-z", tree], cwd=ROOT)
            return {row.split(b"\t", 1)[1]: row.split(b"\t", 1)[0]
                    for row in raw.split(b"\0") if row}
        full = blobs(manifest["git_tree"])
        expected = {p: value for p, value in full.items()
                    if p.decode().split('/')[0] not in manifest['execution_tree_exclusions']}
        self.assertEqual(blobs(manifest['execution_tree']), expected)
        self.assertTrue(any(p.startswith(b'runs/') for p in full))

    def test_packet_grading_requires_retained_files_and_never_recreates_them(self):
        pack = self.packs[1]
        task = next(t for t in pack.tasks() if t['task_id'] == 'GOV-TA-LB-002-ar')
        record = pack.run(task, pack.reference(task))
        episode = ROOT / 'runs/native-artifacts' / record['team_record']['artifact_episode']
        files = list((episode / 'artifacts').rglob('*.pdf'))
        self.assertTrue(files)
        self.assertIsNone(pack.grade(task, record)['task_success'])
        victim = files[0]
        original = victim.read_bytes()
        try:
            victim.unlink()
            try:
                grade = pack.grade(task, record)
            except ValueError:
                pass  # The source may reject unavailable evidence as an evaluator error.
            else:
                self.assertFalse(grade['task_success'])
            self.assertFalse(victim.exists())
        finally:
            victim.write_bytes(original)
        forged = deepcopy(record)
        forged['team_record']['artifact_episode'] = '../outside'
        with self.assertRaises(ValueError):
            pack.grade(task, forged)
