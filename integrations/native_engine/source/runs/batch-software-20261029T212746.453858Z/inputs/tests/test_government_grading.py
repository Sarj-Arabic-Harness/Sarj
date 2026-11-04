"""Historical grading must verify source/code versions before judging a run.

Snapshots below copy actual task/code/source files. No human review is created.
Corruptions are test-only copies and never alter retained government sources.
"""
from contextlib import redirect_stderr
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import grade_government as grading
from tests.test_government_evaluation import reference_record
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import condition_metadata


class GovernmentGradingVersionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = reference_record()
        cls.record["condition"] = condition_metadata("en")

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.manifest_path = self.directory / "manifest.json"
        hashes = {}
        for relative in grading.required_input_paths():
            content = (grading.ROOT / relative).read_bytes()
            copy = self.directory / "inputs" / relative
            copy.parent.mkdir(parents=True, exist_ok=True)
            copy.write_bytes(content)
            hashes[relative] = hashlib.sha256(content).hexdigest()
        self.manifest = {"task_id": grading.TASK_ID,
                         "condition": deepcopy(self.record["condition"]),
                         "input_files_unchanged_during_run": True, "sha256": hashes}
        self.write_manifest()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_original_snapshot_and_current_version_match(self):
        verified = grading.verify_run_inputs(self.record, self.manifest_path)
        self.assertEqual(verified["task_id"], grading.TASK_ID)
        self.assertTrue(verified["input_files_unchanged_during_run"])

    def test_missing_required_source_or_grader_entry_is_rejected(self):
        for relative in ("scripts/grade_government.py", f"{grading.PACKAGE_RELATIVE}/db.json",
                         f"{grading.PACKAGE_RELATIVE}/tools.ar.json",
                         f"{grading.PACKAGE_RELATIVE}/conditions.json",
                         f"{grading.PACKAGE_RELATIVE}/conditions.py",
                         f"{grading.PACKAGE_RELATIVE}/full_sources.json",
                         f"{grading.PACKAGE_RELATIVE}/full_corpus.py",
                         f"{grading.PACKAGE_RELATIVE}/build_full_corpus.py",
                         "domains/islamic/tasks.json", "scripts/run_government_model.py"):
            with self.subTest(relative=relative):
                original = self.manifest["sha256"].pop(relative)
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "omits required"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest["sha256"][relative] = original

    def condition_record(self, language):
        from domains.government.scenarios.lb_civil_extract_inquiry.conditions import (
            condition_metadata, load_condition_trial,
        )
        from scripts.run_government_software import read_documents, reference_answer
        trial = load_condition_trial(language)
        read_documents(trial)
        trial.finish(reference_answer())
        record = trial.record()
        record["condition"] = condition_metadata(language)
        self.manifest["condition"] = deepcopy(record["condition"])
        self.write_manifest()
        return record

    def test_both_conditions_verify_after_actual_source_reads(self):
        from evaluation.evaluate import evaluate_run
        records = []
        for language in ("ar", "en"):
            with self.subTest(language=language):
                record = self.condition_record(language)
                verified = grading.verify_run_inputs(record, self.manifest_path)
                self.assertEqual(verified["condition"]["tool_language"], language)
                result = evaluate_run(record)
                self.assertEqual(result["evaluation_status"], "pending_review")
                self.assertIsNone(result["task_success"])
                for check in ("observed_evidence_integrity", "citation_references", "unchanged_sources"):
                    self.assertTrue(result["checks"][check]["passed"])
                records.append(record)
        self.assertEqual(records[0]["initial_state"], records[1]["initial_state"])
        self.assertEqual(records[0]["final_answer"], records[1]["final_answer"])

    def test_wrong_condition_language_identifier_or_hash_is_rejected(self):
        original = self.condition_record("en")
        for field, value in (("tool_language", "fr"), ("tool_language", "ar"),
                             ("id", "tools-ar"), ("tools_sha256", "0" * 64),
                             ("error_messages_sha256", "0" * 64),
                             ("conditions_sha256", "0" * 64)):
            with self.subTest(field=field, value=value):
                record = deepcopy(original)
                record["condition"][field] = value
                with self.assertRaisesRegex(grading.InputVersionError, "condition|language"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_condition_cannot_relabel_a_different_task_interface(self):
        original = self.condition_record("ar")
        for change in ("tools_ref", "tool_descriptions", "tool_error_messages"):
            with self.subTest(change=change):
                record = deepcopy(original)
                if change == "tools_ref":
                    record["task"]["environment"][change] = f"{grading.PACKAGE_RELATIVE}/tools.json"
                else:
                    record["task"]["language"][change] = "en"
                with self.assertRaisesRegex(grading.InputVersionError, "Recorded task differs"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_manifest_and_model_settings_must_match_recorded_condition(self):
        from domains.government.scenarios.lb_civil_extract_inquiry.conditions import condition_metadata
        record = self.condition_record("ar")
        self.manifest["condition"] = condition_metadata("en")
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, "manifest.*condition disagree"):
            grading.verify_run_inputs(record, self.manifest_path)
        self.manifest["condition"] = deepcopy(record["condition"])
        self.write_manifest()
        for settings in ({}, {"condition": condition_metadata("en")}, None):
            with self.subTest(settings=settings):
                record["model_run_settings"] = settings
                with self.assertRaisesRegex(grading.InputVersionError, "settings.*condition disagree"):
                    grading.verify_run_inputs(record, self.manifest_path)
        record["model_run_settings"] = {"condition": deepcopy(record["condition"])}
        grading.verify_run_inputs(record, self.manifest_path)

    def test_any_episode_cannot_drop_condition_labels(self):
        record = self.condition_record("en")
        record.pop("condition")
        for keep_manifest in (True, False):
            with self.subTest(keep_manifest=keep_manifest):
                if not keep_manifest:
                    self.manifest.pop("condition")
                    self.write_manifest()
                for kind in ("model_agent", "mocked_model_agent", None):
                    if kind is None:
                        record.pop("run_type", None)
                    else:
                        record["run_type"] = kind
                    with self.assertRaisesRegex(grading.InputVersionError, "requires.*condition"):
                        grading.verify_run_inputs(record, self.manifest_path)

    def test_missing_retained_original_is_rejected(self):
        relative = next(name for name in self.manifest["sha256"] if name.endswith("leaflet.pdf"))
        (self.directory / "inputs" / relative).unlink()
        with self.assertRaisesRegex(grading.InputVersionError, "Retained input is missing"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_omitting_any_complete_derived_page_from_snapshot_is_rejected(self):
        relatives = [name for name in self.manifest["sha256"] if "/documents/" in name]
        self.assertTrue(relatives, "full-source derived pages must be retained")
        relative = relatives[0]
        (self.directory / "inputs" / relative).unlink()
        with self.assertRaisesRegex(grading.InputVersionError, "Retained input is missing"):
            grading.verify_run_inputs(self.record, self.manifest_path)
        self.manifest["sha256"].pop(relative)
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, "omits required"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_snapshot_corruption_is_rejected(self):
        relative = f"{grading.PACKAGE_RELATIVE}/db.json"
        with (self.directory / "inputs" / relative).open("ab") as stream:
            stream.write(b"\n")
        with self.assertRaisesRegex(grading.InputVersionError, "failed hash verification"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_newer_source_or_code_is_a_version_error_not_a_model_failure(self):
        original_read = Path.read_bytes
        targets = [grading.ROOT / grading.PACKAGE_RELATIVE / "db.json",
                   grading.ROOT / "evaluation/evaluate.py"]
        for target in targets:
            with self.subTest(target=target):
                def changed_current(path):
                    original = original_read(path)
                    return original + b"\n" if path == target else original
                with patch.object(Path, "read_bytes", changed_current):
                    with self.assertRaisesRegex(grading.InputVersionError, "differs from the run's input version"):
                        grading.verify_run_inputs(self.record, self.manifest_path)

    def test_changed_or_unconfirmed_run_inputs_are_rejected(self):
        for status in (False, None, "true", 1):
            with self.subTest(status=status):
                self.manifest["input_files_unchanged_during_run"] = status
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "does not confirm unchanged"):
                    grading.verify_run_inputs(self.record, self.manifest_path)

    def test_manifest_cannot_escape_snapshot_or_checkout(self):
        self.manifest["sha256"]["../outside"] = "0" * 64
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, "checkout-relative"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_record_cannot_supply_different_source_state_or_task(self):
        for field in ("initial_state", "task"):
            with self.subTest(field=field):
                record = deepcopy(self.record)
                record[field]["test_only_untrusted_field"] = True
                with self.assertRaisesRegex(grading.InputVersionError, "differs from the retained"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_explicit_batch_manifest_works_for_nested_case_records(self):
        case_dir = self.directory / "reference"
        case_dir.mkdir()
        record_path = case_dir / "record.json"
        record_path.write_text(json.dumps(self.record), encoding="utf-8")
        self.assertFalse((record_path.parent / "manifest.json").exists())
        grading.verify_run_inputs(json.loads(record_path.read_text()), self.manifest_path)

    def test_actual_software_export_manifest_verifies(self):
        from scripts.run_government_software import run
        for language in ("ar", "en"):
            with self.subTest(language=language):
                destination, summary = run(self.directory / f"software-export-{language}",
                                           tool_language=language)
                self.assertTrue(summary["all_assertions_passed"], summary)
                record = json.loads((destination / "reference/record.json").read_text(encoding="utf-8"))
                manifest = grading.verify_run_inputs(record, destination / "manifest.json")
                self.assertIn("scripts/run_government_software.py", manifest["sha256"])
                self.assertIn("scripts/grade_government.py", manifest["sha256"])
                self.assertEqual(record["condition"]["tool_language"], language)
                self.assertEqual(record["condition"], manifest["condition"])
                self.assertEqual(record["condition"], summary["condition"])

    def test_cli_rejects_missing_manifest_before_evaluation_or_output(self):
        record_path = self.directory / "record.json"
        review_path = self.directory / "review.fixture.json"
        output = self.directory / "result.json"
        record_path.write_text(json.dumps(self.record), encoding="utf-8")
        review_path.write_text(json.dumps({"review_kind": "software_fixture"}), encoding="utf-8")
        self.manifest_path.unlink()
        with patch.object(grading, "evaluate_run") as evaluate, redirect_stderr(io.StringIO()) as errors:
            with self.assertRaises(SystemExit) as caught:
                grading.main(["--record", str(record_path), "--review", str(review_path), "--output", str(output)])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("Input-version verification failed", errors.getvalue())
        evaluate.assert_not_called()
        self.assertFalse(output.exists())

    def test_verified_sources_do_not_promote_fixture_labels_to_human_review(self):
        record_path = self.directory / "record.json"
        review_path = self.directory / "review.fixture.json"
        output = self.directory / "result.json"
        record_path.write_text(json.dumps(self.record), encoding="utf-8")
        review_path.write_text(json.dumps({"review_kind": "software_fixture"}), encoding="utf-8")
        with patch.object(grading, "evaluate_run") as evaluate, redirect_stderr(io.StringIO()) as errors:
            with self.assertRaises(SystemExit):
                grading.main(["--record", str(record_path), "--review", str(review_path), "--output", str(output)])
        self.assertIn("actual completed human review", errors.getvalue())
        evaluate.assert_not_called()
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
