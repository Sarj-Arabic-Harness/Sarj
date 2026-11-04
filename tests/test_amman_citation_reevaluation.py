"""Failure controls for offline correction of an immutable Task 7 episode."""
from copy import deepcopy
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.reevaluate_amman_citations import (
    CHECKER, inventory, leaf_differences, read_json, reevaluate, run_worker,
    validate_evaluation_change, verify_blank_review, verify_tree,
)

PAIR = ROOT / "runs/government-amman-model-pair-20261104T152903.756963Z"


class ReevaluationBoundaryTests(unittest.TestCase):
    def test_retained_file_changes_missing_files_and_extra_files_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            source = directory / "original.txt"
            source.write_bytes(b"retained")
            expected = inventory(directory)
            verify_tree(directory, expected, "fixture")
            source.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "bytes changed"):
                verify_tree(directory, expected, "fixture")
            source.unlink()
            with self.assertRaisesRegex(ValueError, "file set differs"):
                verify_tree(directory, expected, "fixture")
            source.write_bytes(b"retained")
            (directory / "extra.txt").write_bytes(b"extra")
            with self.assertRaisesRegex(ValueError, "file set differs"):
                verify_tree(directory, expected, "fixture")

    def test_nested_symlink_cannot_replace_archived_evidence(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            (directory / "file.txt").write_bytes(b"original")
            (directory / "alias").symlink_to(directory / "file.txt")
            with self.assertRaisesRegex(ValueError, "Symlink"):
                inventory(directory)

    def test_review_digest_and_blank_ratings_are_required(self):
        record = read_json(PAIR / "ar/record.json")
        review = read_json(PAIR / "ar/review.template.json")
        verify_blank_review(record, review)
        changes = [lambda value: value.update(run_digest="0" * 64),
                   lambda value: value.update(reviewer="AI reviewer"),
                   lambda value: value["checks"]["source_support"].update(passed=True),
                   lambda value: value["quality"].update(clarity=2)]
        for mutate in changes:
            changed = deepcopy(review)
            mutate(changed)
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                verify_blank_review(record, changed)

    def corrected_result(self):
        old = read_json(PAIR / "ar/evaluation.pending.json")
        new = deepcopy(old)
        new["checks"]["citation_references"].update(passed=True, reason="Exact notation excluded")
        new["checks"]["citation_references"]["evidence"]["trace_seqs"] = [3]
        new["known_required_failures"] = []
        new["abilities"]["retrieval_grounding"].update(passed=None, status="pending_review")
        return old, new

    def test_only_citation_verdict_and_derived_pending_status_may_change(self):
        old, new = self.corrected_result()
        differences = validate_evaluation_change(old, new)
        self.assertIn("/checks/citation_references/evidence/trace_seqs", differences)
        self.assertEqual(set(differences), set(leaf_differences(old, new)))

    def test_other_check_record_metric_source_path_or_human_changes_are_rejected(self):
        old, valid = self.corrected_result()
        changes = [lambda value: value.update(run_digest="0" * 64),
                   lambda value: value["checks"]["observed_evidence_integrity"].update(passed=False),
                   lambda value: value["checks"]["citation_references"]["evidence"].update(state_paths=[]),
                   lambda value: value["checks"]["source_support"].update(passed=True),
                   lambda value: value.update(task_success=True),
                   lambda value: value["review_provenance"].update(kind="human"),
                   lambda value: value["axes"]["efficiency"].update(total_tokens=0)]
        for mutate in changes:
            changed = deepcopy(valid)
            mutate(changed)
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                validate_evaluation_change(old, changed)

    def test_unchanged_false_citation_and_false_semantic_success_are_rejected(self):
        old, new = self.corrected_result()
        with self.assertRaisesRegex(ValueError, "false-to-true"):
            validate_evaluation_change(old, old)
        new["abilities"]["retrieval_grounding"].update(passed=True, status="complete")
        with self.assertRaisesRegex(ValueError, "pending semantic review"):
            validate_evaluation_change(old, new)

    def test_existing_output_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            sentinel = path / "saved.txt"
            sentinel.write_bytes(b"keep")
            with self.assertRaisesRegex(ValueError, "Output already exists"):
                reevaluate(PAIR, path)
            self.assertEqual(sentinel.read_bytes(), b"keep")

    def test_output_cannot_add_files_to_another_archived_run(self):
        archive = read_json(ROOT / "docs/government/review_archive.json")
        other = next(entry for entry in archive["directories"] if entry["path"] != PAIR.relative_to(ROOT).as_posix())
        output = ROOT / other["path"] / "forbidden-reevaluation-output"
        with self.assertRaisesRegex(ValueError, "any existing archived evidence"):
            reevaluate(PAIR, output)
        self.assertFalse(output.exists())


class FrozenVerificationTests(unittest.TestCase):
    """Exercise actual original grader boundaries, never a model or fake grader."""
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory(prefix="test-amman-frozen-")
        cls.tree = Path(cls.temporary.name) / "tree"
        cls.episode = Path(cls.temporary.name) / "episode"
        shutil.copytree(PAIR / "inputs", cls.tree)
        shutil.copytree(PAIR / "ar", cls.episode)

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_changed_frozen_dependency_is_rejected_before_overlay(self):
        path = self.tree / CHECKER.replace("checks.py", "policy.md")
        original = path.read_bytes()
        try:
            path.write_bytes(original + b"\nchanged dependency\n")
            with self.assertRaisesRegex(ValueError, "differs from the run's input version"):
                run_worker(self.tree, self.episode, "original")
        finally:
            path.write_bytes(original)

    def test_missing_exported_guide_is_not_reconstructed(self):
        path = self.episode / "artifacts/packet/revision-1/checklist.md"
        original = path.read_bytes()
        try:
            path.unlink()
            with self.assertRaisesRegex(ValueError, "Actual retained artifacts failed integrity"):
                run_worker(self.tree, self.episode, "original")
            self.assertFalse(path.exists())
        finally:
            path.write_bytes(original)


if __name__ == "__main__":
    unittest.main()
