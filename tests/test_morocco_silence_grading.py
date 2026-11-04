"""Frozen-input and human-review boundaries; every record is a test fixture."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.ma_municipal_silence_certification import conditions
from evaluation.evaluate import digest_record, evaluate_run
from scripts import grade_morocco_silence as grading
from domains.government.shared import grading as shared_grading
from scripts import run_morocco_silence_software as software


def make_record(language="ar"):
    return software.make_case("P1", language)["record"]


def review_shape(record, failures=()):
    """Human-shaped UNIT TEST input, never actual approval or review evidence."""
    result = software.fixture_review(record, failures)
    result["review_kind"] = "human"
    result["reviewer"] = "UNIT TEST ONLY: synthetic reviewer shape, not human approval"
    return result


class MoroccoSilenceGradingTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="sarj-ma-grade-test-")
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.record = make_record()
        hashes = {}
        for relative in grading.required_input_paths():
            content = (grading.ROOT / relative).read_bytes()
            target = self.directory / "inputs" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            hashes[relative] = hashlib.sha256(content).hexdigest()
        self.manifest_path = self.directory / "manifest.json"
        self.manifest = {"task_id": grading.TASK_ID, "condition": deepcopy(self.record["condition"]),
                         "input_files_unchanged_during_run": True, "sha256": hashes}
        self.write_manifest()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest))

    def test_both_conditions_verify_and_unreviewed_record_stays_pending(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                record = make_record(language)
                self.manifest["condition"] = deepcopy(record["condition"])
                self.write_manifest()
                result = grading.verify_run_inputs(record, self.manifest_path)
                self.assertEqual(result["task_id"], conditions.TASK_ID)
                self.assertEqual(evaluate_run(record)["evaluation_status"], "pending_review")
                self.assertIsNone(evaluate_run(record)["task_success"])

    def test_omitted_shared_source_and_grader_dependencies_are_rejected(self):
        originals = [d["original"]["path"] for d in software.tools.trusted_corpus()["documents"]]
        paths = ("scripts/grade_morocco_silence.py", "scripts/run_morocco_silence_software.py",
                 "scripts/grade_government.py", "runtime/environment.py",
                 grading.PACKAGE_RELATIVE + "/full_sources.json") + tuple(originals)
        for relative in paths:
            with self.subTest(path=relative):
                digest = self.manifest["sha256"].pop(relative)
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "omits required"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest["sha256"][relative] = digest

    def test_tampered_snapshot_and_current_shared_code_fail_closed(self):
        source = self.directory / "inputs" / grading.PACKAGE_RELATIVE / "full_sources.json"
        original = source.read_bytes()
        source.write_bytes(original + b"\n")
        with self.assertRaisesRegex(grading.InputVersionError, "Retained input failed"):
            grading.verify_run_inputs(self.record, self.manifest_path)
        source.write_bytes(original)
        read = Path.read_bytes
        def changed(path):
            raw = read(path)
            return raw + b"\n" if path == grading.ROOT / "runtime/environment.py" else raw
        with patch.object(Path, "read_bytes", changed):
            with self.assertRaisesRegex(grading.InputVersionError, "Current checkout differs"):
                grading.verify_run_inputs(self.record, self.manifest_path)

    def test_wrong_task_condition_initial_catalog_or_settings_fail_closed(self):
        for field, value in (
            ("task", {"task_id": "GOV-GI-SA-001-ar"}),
            ("condition", conditions.condition_metadata("en")),
            ("initial_state", {"document_ids": []}),
            ("model_run_settings", {"task_id": grading.TASK_ID,
                                    "condition": conditions.condition_metadata("en")}),
        ):
            with self.subTest(field=field):
                record = deepcopy(self.record)
                record[field] = value
                with self.assertRaises(grading.InputVersionError):
                    grading.verify_run_inputs(record, self.manifest_path)
        self.manifest["task_version"] = "not-a-selector"
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, "version"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_invalid_hash_and_escaping_manifest_path_are_rejected(self):
        path = "runtime/environment.py"
        digest = self.manifest["sha256"][path]
        self.manifest["sha256"][path] = "not-a-sha256"
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, "Invalid SHA"):
            grading.verify_run_inputs(self.record, self.manifest_path)
        self.manifest["sha256"][path] = digest
        self.manifest["sha256"]["../outside-inputs"] = "0" * 64
        self.write_manifest()
        with self.assertRaises(grading.InputVersionError):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_nonhuman_wrong_digest_and_blank_scores_cannot_be_promoted(self):
        for kind in ("llm_judge", "software_fixture", None):
            review = review_shape(self.record)
            review["review_kind"] = kind
            with patch.object(shared_grading, "evaluate_run") as evaluate:
                with self.assertRaisesRegex(ValueError, "actual completed human"):
                    grading.apply_human_review(self.record, review)
            evaluate.assert_not_called()
        for field, value in (("run_digest", "0" * 64), ("reviewer", "")):
            review = review_shape(self.record)
            review[field] = value
            with self.assertRaises(ValueError):
                grading.apply_human_review(self.record, review)
        review = review_shape(self.record)
        review["checks"]["answer_correctness"]["passed"] = None
        with self.assertRaises(ValueError):
            grading.apply_human_review(self.record, review)
        review = review_shape(self.record)
        review["quality"]["outcome_branch"] = None
        with self.assertRaisesRegex(ValueError, "outcome checklist"):
            grading.apply_human_review(self.record, review)

    def test_positive_human_shaped_fixture_does_not_override_tampered_state(self):
        record = deepcopy(self.record)
        record["final_state"]["document_ids"].append("FORGED")
        grading.verify_run_inputs(record, self.manifest_path)
        result = grading.apply_human_review(record, review_shape(record))
        self.assertFalse(result["checks"]["unchanged_sources"]["passed"])
        self.assertFalse(result["task_success"])

    def test_cli_records_reviewed_failure_without_overwriting_prior_result(self):
        record_path = self.directory / "record.json"
        review_path = self.directory / "review.json"
        output = self.directory / "result.json"
        record_path.write_text(json.dumps(self.record))
        review_path.write_text(json.dumps(review_shape(self.record, ("answer_correctness",))))
        arguments = ["--record", str(record_path), "--review", str(review_path), "--output", str(output)]
        with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            self.assertEqual(grading.main(arguments), 0)
            content = output.read_bytes()
            with self.assertRaises(SystemExit):
                grading.main(arguments)
        self.assertEqual(output.read_bytes(), content)
        result = json.loads(content)
        self.assertEqual(result["evaluation_status"], "complete")
        self.assertFalse(result["task_success"])


if __name__ == "__main__":
    unittest.main()
