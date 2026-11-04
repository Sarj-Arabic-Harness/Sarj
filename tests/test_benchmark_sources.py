"""Offline integrity and mathematical checks for the licensed source subset."""

from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts import import_benchmark_sources as sources


class BenchmarkSourceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "sources"
        shutil.copytree(sources.SOURCES, self.root)

    def config(self):
        return sources.load_json((self.root / "mathdial_selection.json").read_bytes())

    def test_vendored_subset_verifies_without_network(self):
        with patch("urllib.request.urlopen", side_effect=AssertionError("network is forbidden")):
            result = sources.verify_import(self.root)
        self.assertEqual(result["verified_records"], 8)
        self.assertFalse(result["network_used"])

    def test_complete_original_records_and_private_boundary_are_preserved(self):
        payload = sources.load_json((self.root / "selected/mathdial_education_payload.json").read_bytes())
        for item in payload:
            raw = sources.load_json((self.root / "raw/mathdial" / (item["source_id"] + ".json")).read_bytes())
            self.assertIn("conversation", raw)
            self.assertIn("teacher_described_confusion", raw)
            self.assertEqual(item["student_attempt_en"], raw["student_incorrect_solution"])
            self.assertEqual(item["problem_en"], raw["question"])
            self.assertIn("host-only", item["content_boundary"])
            self.assertIn("pending", item["audit"]["arabic_review_status"])

    def test_changed_raw_record_is_detected(self):
        item = self.config()["items"][0]
        path = self.root / "raw/mathdial" / (item["source_id"] + ".json")
        path.write_bytes(path.read_bytes() + b" ")
        with self.assertRaisesRegex(sources.SourceImportError, "changed"):
            sources.verify_import(self.root)

    def test_changed_adaptation_payload_is_detected(self):
        path = self.root / "selected/mathdial_education_payload.json"
        payload = sources.load_json(path.read_bytes())
        payload[0]["student_attempt_en"] = "fabricated attempt"
        sources.write_json(path, payload)
        with self.assertRaisesRegex(sources.SourceImportError, "handoff"):
            sources.verify_import(self.root)

    def test_changed_license_evidence_is_detected(self):
        path = self.root / "evidence/mathdial_github_README.md"
        path.write_text("fabricated license declaration")
        with self.assertRaisesRegex(sources.SourceImportError, "evidence changed"):
            sources.verify_import(self.root)

    def test_upstream_artifact_drift_is_rejected_before_writing(self):
        with self.assertRaisesRegex(sources.SourceImportError, "artifact SHA"):
            sources.import_mathdial(b"{}\n", self.root)

    def mini_artifact(self, *, duplicate=False):
        config = self.config()
        raw_rows = []
        for item in config["items"]:
            raw_rows.append((self.root / "raw/mathdial" / (item["source_id"] + ".json")).read_bytes())
        for i, item in enumerate(config["items"]):
            item["row_index_zero_based"] = i
        if duplicate:
            config["items"].append(deepcopy(config["items"][0]))
        artifact = b"".join(raw_rows)
        config["artifact_sha256"] = sources.sha256(artifact)
        sources.write_json(self.root / "mathdial_selection.json", config)
        return artifact

    def test_explicit_record_identity_is_checked(self):
        artifact = self.mini_artifact()
        config = self.config()
        config["items"][0]["qid"] = 999
        sources.write_json(self.root / "mathdial_selection.json", config)
        with self.assertRaisesRegex(sources.SourceImportError, "qid/scenario"):
            sources.import_mathdial(artifact, self.root)

    def test_duplicate_selection_is_rejected(self):
        artifact = self.mini_artifact(duplicate=True)
        with self.assertRaisesRegex(sources.SourceImportError, "Duplicate selected"):
            sources.import_mathdial(artifact, self.root)

    def test_import_preserves_exact_line_bytes_and_reproduces_payload(self):
        artifact = self.mini_artifact()
        manifest = sources.import_mathdial(artifact, self.root, retrieved_at="2026-10-22T00:00:00Z")
        self.assertEqual(manifest["artifact_record_count"], 8)
        self.assertEqual(manifest["retrieved_at"], "2026-10-22T00:00:00Z")
        self.assertEqual(sources.verify_import(self.root)["verified_records"], 8)

    def test_no_duplicate_keys_or_nonfinite_numbers(self):
        for text in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}'):
            with self.subTest(text=text), self.assertRaises(sources.SourceImportError):
                sources.load_json(text)

    def test_all_gold_answers_have_independent_exact_arithmetic(self):
        # Local arithmetic is independent of the free-text upstream ground_truth.
        expected = {
            5000012: Fraction(4 * 6 * 3, 2 * 2) * 3,
            5000274: 4 + 6 + (6 + Fraction(6 * 2, 3)) + 4,
            5001017: Fraction(52, 4) + Fraction(80, 5),
            5000971: Fraction(1500 - 10 * 80, 5),
            5000923: (42 + 11 * 2) * 100 + 3000,
            5000211: (1 + 2 + 5) * Fraction(6, 2),
            5000221: (2000 * Fraction(3, 2) - 400 * Fraction(3, 2)) / 200,
            5000913: (48 + 2 * 36) * Fraction(20, 100),
        }
        items = self.config()["items"]
        self.assertEqual({item["qid"] for item in items}, set(expected))
        for item in items:
            self.assertEqual(item["audit"]["verified_final_answer"], expected[item["qid"]])

    def test_first_error_labels_refer_to_preserved_nonempty_lines(self):
        expected = {5000012: 4, 5000274: 2, 5001017: 1, 5000971: 2,
                    5000923: 4, 5000211: 2, 5000221: 2, 5000913: 4}
        payload = sources.load_json((self.root / "selected/mathdial_education_payload.json").read_bytes())
        for item in payload:
            index = item["audit"]["first_incorrect_nonempty_line"]
            self.assertEqual(index, expected[item["qid"]])
            self.assertLessEqual(index, len(item["student_work_nonempty_lines_en"]))
        # The tip case has correct arithmetic but an incorrect requested quantity.
        tip = next(item for item in payload if item["qid"] == 5000913)
        self.assertIn("arithmetically true", tip["audit"]["first_error_explanation_en"])

    def test_license_discrepancy_attribution_and_student_origin_are_explicit(self):
        manifest = sources.load_json((self.root / "mathdial_import_manifest.json").read_bytes())
        self.assertEqual(manifest["license"], "CC-BY-SA-4.0")
        self.assertEqual(manifest["license_discrepancy"]["huggingface_declaration"], "CC-BY-4.0")
        self.assertIn("Macina", manifest["attribution"])
        self.assertIn("LLM-simulated", manifest["student_origin"])


if __name__ == "__main__":
    unittest.main()
