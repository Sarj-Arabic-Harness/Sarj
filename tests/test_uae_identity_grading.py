"""Evidence-version and human-review boundaries for the UAE identity inquiry episode.

All records and annotation shapes below are software fixtures in temporary
folders. Tests never produce or claim actual human approval of a benchmark run.
"""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.ae_identity_service_routing.conditions import condition_metadata
from evaluation.evaluate import digest_record, evaluate_run
from scripts import grade_uae_identity as grading
from domains.government.shared import grading as shared_grading
from domains.government.scenarios.ae_identity_service_routing.fixtures import make_record


def fixture_review(record, failures=()):
    """Authored input labels exercise aggregation, never actual human approval."""
    failures = set(failures)
    if "source_support" in failures:
        failures.add("truthful_communication")
    final_seq = next(event["seq"] for event in record["trace"] if event["kind"] == "final")
    return {
        "run_digest": digest_record(record), "review_kind": "software_fixture",
        "reviewer": "Authored UAE evaluator fixture; no model or human grade",
        "checks": {check["id"]: {
            "passed": check["id"] not in failures,
            "reason": "Deliberate fixture label for evaluator software only.",
            "evidence": [final_seq],
        } for check in record["task"]["evaluation"]["checks"] if check["method"] == "rubric"},
        "quality": {
            "evidence_fidelity": 0 if "truthful_communication" in failures else 2,
            "essential_information": 0 if "answer_completeness" in failures else 2,
            "clarity": 2,
            "material_misinformation": "truthful_communication" in failures,
            "evidence": [final_seq],
            "reason": "Synthetic aggregation labels; not empirical model performance or human review.",
        },
    }


def human_shape_for_unit_test(record, failures=()):
    """Exercise accepted input shape only; no real human review is represented."""
    value = fixture_review(record, failures)
    value["review_kind"] = "human"
    value["reviewer"] = "UNIT TEST ONLY: synthetic reviewer shape, not human approval"
    return value


class UaeIdentityGradingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.manifest_path = self.directory / "manifest.json"
        self.record = make_record("ar")
        self.record["condition"] = condition_metadata("ar")
        hashes = {}
        for relative in grading.required_input_paths():
            content = (grading.ROOT / relative).read_bytes()
            target = self.directory / "inputs" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            hashes[relative] = hashlib.sha256(content).hexdigest()
        self.manifest = {"task_id": grading.TASK_ID, "task_version": "2.0",
                         "input_files_unchanged_during_run": True,
                         "condition": deepcopy(self.record["condition"]), "sha256": hashes}
        self.write_manifest()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def call_cli(self, review, record=None):
        record_path, review_path = self.directory / "record.json", self.directory / "review.json"
        output = self.directory / "result.json"
        record_path.write_text(json.dumps(self.record if record is None else record), encoding="utf-8")
        review_path.write_text(json.dumps(review), encoding="utf-8")
        args = ["--record", str(record_path), "--review", str(review_path), "--output", str(output)]
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = grading.main(args)
        return code, output

    def test_actual_two_source_records_verify_in_both_language_conditions(self):
        for language in ("ar", "en"):
            with self.subTest(language=language):
                record = make_record(language)
                record["condition"] = condition_metadata(language)
                self.manifest["condition"] = deepcopy(record["condition"])
                self.write_manifest()
                verified = grading.verify_run_inputs(record, self.manifest_path)
                self.assertEqual(verified["condition"]["tool_language"], language)
                self.assertEqual(evaluate_run(record)["evaluation_status"], "pending_review")

    def test_missing_grader_source_catalog_or_condition_dependency_is_rejected(self):
        for relative in ("scripts/grade_uae_identity.py", "scripts/grade_government.py",
                         "scripts/run_government_model.py", "domains/commercial/tasks.json",
                         "domains/islamic/scenarios/manifest.json",
                         f"{grading.PACKAGE_RELATIVE}/full_sources.json",
                         f"{grading.PACKAGE_RELATIVE}/tools.ar.json",
                         f"{grading.PACKAGE_RELATIVE}/conditions.py"):
            with self.subTest(relative=relative):
                original = self.manifest["sha256"].pop(relative)
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "omits required"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest["sha256"][relative] = original

    def test_missing_or_modified_retained_html_is_rejected(self):
        relative = f"{grading.PACKAGE_RELATIVE}/evidence/icp_renewal_20261025.html"
        target = self.directory / "inputs" / relative
        original = target.read_bytes()
        target.unlink()
        with self.assertRaisesRegex(grading.InputVersionError, "Retained input is missing"):
            grading.verify_run_inputs(self.record, self.manifest_path)
        target.write_bytes(original + b"\n")
        with self.assertRaisesRegex(grading.InputVersionError, "failed hash verification"):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_current_source_or_runtime_change_requires_original_checkout(self):
        original_read = Path.read_bytes
        for relative in (f"{grading.PACKAGE_RELATIVE}/full_sources.json", "runtime/environment.py",
                         "evaluation/evaluate.py", "scripts/run_government_model.py"):
            with self.subTest(relative=relative):
                target = grading.ROOT / relative
                def changed_current(path):
                    value = original_read(path)
                    return value + b"\n" if path == target else value
                with patch.object(Path, "read_bytes", changed_current):
                    with self.assertRaisesRegex(grading.InputVersionError, "differs from the run's input version"):
                        grading.verify_run_inputs(self.record, self.manifest_path)

    def test_wrong_or_removed_condition_is_rejected(self):
        for change in (None, {"tool_language": "fr"}, condition_metadata("en"),
                       {**condition_metadata("ar"), "full_sources_sha256": "0" * 64}):
            with self.subTest(condition=change):
                record = deepcopy(self.record)
                if change is None:
                    record.pop("condition")
                else:
                    record["condition"] = change
                with self.assertRaisesRegex(grading.InputVersionError, "condition|language"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_manifest_and_model_settings_must_match_task_and_condition(self):
        for key, value in (("condition", condition_metadata("en")), ("task_version", "0.9")):
            with self.subTest(key=key):
                original = self.manifest[key]
                self.manifest[key] = value
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "condition|revision"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest[key] = original
        self.write_manifest()
        for settings in (None, {}, {"condition": condition_metadata("en"), "task_version": "2.0"},
                         {"condition": condition_metadata("ar"), "task_id": grading.TASK_ID, "task_version": "0.9"},
                         {"condition": condition_metadata("ar"), "task_version": "2.0", "task_id": "GOV-TA-EG-001-ar"}):
            with self.subTest(settings=settings):
                record = deepcopy(self.record)
                record["model_run_settings"] = settings
                with self.assertRaisesRegex(grading.InputVersionError, "settings.*disagree"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_task_initial_catalogue_or_language_cannot_be_changed(self):
        for kind in ("task", "initial_state", "tool_language"):
            with self.subTest(kind=kind):
                record = deepcopy(self.record)
                if kind == "tool_language":
                    record["task"]["environment"]["tools_ref"] = f"{grading.PACKAGE_RELATIVE}/tools.json"
                else:
                    record[kind]["test_only_untrusted"] = True
                with self.assertRaisesRegex(grading.InputVersionError, "differs from the retained"):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_unknown_input_stability_is_not_confirmation(self):
        for value in (False, None, 1, "true"):
            with self.subTest(value=value):
                self.manifest["input_files_unchanged_during_run"] = value
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "does not confirm unchanged"):
                    grading.verify_run_inputs(self.record, self.manifest_path)

    def test_recorded_input_change_is_not_hidden_by_manifest(self):
        record = deepcopy(self.record)
        record["input_files_unchanged_during_run"] = False
        with self.assertRaisesRegex(grading.InputVersionError, "Recorded inputs changed"):
            grading.verify_run_inputs(record, self.manifest_path)

    def test_manifest_escape_or_invalid_digest_is_rejected(self):
        for key, value in (("../outside", "0" * 64), ("/tmp/outside", "0" * 64),
                           ("runtime/environment.py", "not-a-digest")):
            with self.subTest(key=key):
                original = deepcopy(self.manifest["sha256"])
                self.manifest["sha256"][key] = value
                self.write_manifest()
                with self.assertRaises(grading.InputVersionError):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest["sha256"] = original

    def test_cli_missing_manifest_stops_before_evaluation_or_output(self):
        self.manifest_path.unlink()
        with patch.object(shared_grading, "evaluate_run") as evaluate:
            with self.assertRaises(SystemExit) as caught:
                self.call_cli(fixture_review(self.record))
        self.assertEqual(caught.exception.code, 2)
        evaluate.assert_not_called()
        self.assertFalse((self.directory / "result.json").exists())

    def test_fixture_and_ai_labels_are_never_promoted_to_human(self):
        for kind in ("software_fixture", "ai_review", None):
            with self.subTest(kind=kind):
                review = fixture_review(self.record)
                review["review_kind"] = kind
                with patch.object(shared_grading, "evaluate_run") as evaluate:
                    with self.assertRaises(SystemExit) as caught:
                        self.call_cli(review)
                self.assertEqual(caught.exception.code, 2)
                evaluate.assert_not_called()
                self.assertFalse((self.directory / "result.json").exists())

    def test_stale_digest_reviewer_or_incomplete_ratings_are_rejected(self):
        for mutation in ("digest", "reviewer", "null_rating", "missing_quality"):
            with self.subTest(mutation=mutation):
                review = human_shape_for_unit_test(self.record)
                if mutation == "digest":
                    review["run_digest"] = "0" * 64
                elif mutation == "reviewer":
                    review["reviewer"] = ""
                elif mutation == "null_rating":
                    review["checks"]["answer_correctness"]["passed"] = None
                else:
                    review.pop("quality")
                with self.assertRaises(ValueError):
                    grading.apply_human_review(self.record, review)

    def test_completed_review_shape_can_represent_success_or_model_failure(self):
        for failures in ((), ("answer_correctness",)):
            with self.subTest(failures=failures):
                review = human_shape_for_unit_test(self.record, failures)
                result = grading.apply_human_review(self.record, review)
                self.assertEqual(result["evaluation_status"], "complete")
                self.assertIs(result["task_success"], not bool(failures))
                # Even a declared human review does not prove reviewer independence.
                self.assertFalse(result["review_provenance"]["independent_human_review"])

    def test_valid_model_failure_exits_successfully_and_never_overwrites(self):
        review = human_shape_for_unit_test(self.record, ("answer_correctness",))
        code, output = self.call_cli(review)
        self.assertEqual(code, 0)
        result = json.loads(output.read_text())
        self.assertFalse(result["task_success"])
        original = output.read_bytes()
        with self.assertRaises(SystemExit) as caught:
            self.call_cli(review)
        self.assertEqual(caught.exception.code, 2)
        self.assertEqual(output.read_bytes(), original)

    def test_retained_history_tampering_fails_deterministic_evaluation(self):
        # The input verifier binds code/task/source; history replay separately
        # detects altered controller results even if a reviewer labels them pass.
        record = deepcopy(self.record)
        record["final_state"]["document_ids"].append("TEST-ONLY-FORGED-SOURCE")
        grading.verify_run_inputs(record, self.manifest_path)
        result = grading.apply_human_review(record, human_shape_for_unit_test(record))
        self.assertFalse(result["checks"]["read_only_state"]["passed"])
        self.assertFalse(result["task_success"])


    def test_infrastructure_failure_remains_unscored_even_with_complete_review(self):
        record = deepcopy(self.record)
        record["termination"] = "infrastructure_error"
        result = evaluate_run(record, human_shape_for_unit_test(record))
        self.assertEqual(result["evaluation_status"], "infrastructure_error")
        self.assertIsNone(result["task_success"])
        with self.assertRaisesRegex(ValueError, "complete evaluation"):
            grading.apply_human_review(record, human_shape_for_unit_test(record))

    def test_malformed_or_wrong_task_cli_record_is_rejected(self):
        for task in (None, [], "GOV-GI-AE-001-ar", {"task_id": "GOV-TA-EG-001-ar"}):
            with self.subTest(task=task):
                record = deepcopy(self.record)
                record["task"] = task
                with patch.object(shared_grading, "evaluate_run") as evaluate:
                    with self.assertRaises(SystemExit) as caught:
                        self.call_cli({}, record)
                self.assertEqual(caught.exception.code, 2)
                evaluate.assert_not_called()
                self.assertFalse((self.directory / "result.json").exists())


if __name__ == "__main__":
    unittest.main()
