"""Strict version, actual-file and human-review boundaries; all labels are fixtures."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from evaluation.evaluate import evaluate_run
from domains.government.scenarios.jo_amman_demolition_preparation.checks import artifact_context
from scripts import grade_amman_preparation as grading
from scripts.run_amman_preparation_software import build_case, fixture_review


def human_shape(record, failures=()):
    review = fixture_review(record, set(failures))
    review["review_kind"] = "human"
    review["reviewer"] = "UNIT TEST ONLY: authored human-shaped input, no human approval"
    return review


class AmmanPreparationGradingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name) / "episode"
        _, self.record, _, _, _, _ = build_case(self.directory)
        self.manifest_path = self.directory / "manifest.json"
        hashes = {}
        for relative in grading.required_input_paths():
            raw = (grading.ROOT / relative).read_bytes()
            path = self.directory / "inputs" / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
            hashes[relative] = hashlib.sha256(raw).hexdigest()
        self.manifest = {"task_id": grading.TASK_ID,
                         "input_files_unchanged_during_run": True,
                         "condition": deepcopy(self.record["condition"]), "sha256": hashes}
        self.write_manifest()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def cli(self, review):
        record_path, review_path = self.directory / "record.json", self.directory / "review.json"
        output = self.directory / "result.json"
        record_path.write_text(json.dumps(self.record), encoding="utf-8")
        review_path.write_text(json.dumps(review), encoding="utf-8")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = grading.main(["--record", str(record_path), "--review", str(review_path),
                                 "--output", str(output)])
        return code, output

    def test_actual_snapshot_and_files_verify_without_human_approval(self):
        grading.verify_run_inputs(self.record, self.manifest_path)
        with artifact_context(self.directory):
            evaluation = evaluate_run(self.record)
        self.assertEqual(evaluation["evaluation_status"], "pending_review", evaluation)
        self.assertIsNone(evaluation["task_success"])
        self.assertFalse(evaluation["review_provenance"]["independent_human_review"])

    def test_critical_input_omissions_are_rejected(self):
        for relative in ("scripts/grade_amman_preparation.py", "scripts/grade_government.py",
                         "scripts/run_amman_preparation_software.py",
                         "domains/government/scenarios/lb_identity_replacement/workspace.py",
                         "domains/government/scenarios/lb_identity_replacement/source_data.py",
                         "scripts/run_government_model.py", "runtime/runner.py",
                         grading.PACKAGE_RELATIVE + "/workspace.py",
                         grading.PACKAGE_RELATIVE + "/source_data.py",
                         grading.PACKAGE_RELATIVE + "/tools.ar.json"):
            with self.subTest(relative=relative):
                original = self.manifest["sha256"].pop(relative)
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, "omits required"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest["sha256"][relative] = original

    def test_version_selectors_and_wrong_task_are_rejected(self):
        for mutation in ("record_version", "manifest_version", "wrong_task"):
            with self.subTest(mutation=mutation):
                record = deepcopy(self.record)
                if mutation == "record_version": record["task"]["task_version"] = "invented"
                elif mutation == "manifest_version":
                    self.manifest["task_version"] = "invented"
                    self.write_manifest()
                else: record["task"]["task_id"] = "GOV-TA-LB-002-ar"
                with self.assertRaises(grading.InputVersionError):
                    grading.verify_run_inputs(record, self.manifest_path)
                self.manifest.pop("task_version", None)
                self.write_manifest()

    def test_retained_source_and_current_runtime_bytes_must_match(self):
        relative = grading.PACKAGE_RELATIVE + "/evidence/amman_demolition_card.pdf"
        path = self.directory / "inputs" / relative
        original = path.read_bytes()
        path.write_bytes(original + b"corrupt fixture")
        with self.assertRaisesRegex(grading.InputVersionError, "failed hash verification"):
            grading.verify_run_inputs(self.record, self.manifest_path)
        path.write_bytes(original)
        original_read = Path.read_bytes
        target = grading.ROOT / "runtime/runner.py"
        def changed_current(path):
            value = original_read(path)
            return value + b"\n" if path == target else value
        with patch.object(Path, "read_bytes", changed_current):
            with self.assertRaisesRegex(grading.InputVersionError, "Current checkout differs"):
                grading.verify_run_inputs(self.record, self.manifest_path)

    def test_actual_export_missing_changed_and_extra_files_rejected(self):
        root = self.directory / "artifacts"
        relative = next(name for name in self.record["artifacts"]["sha256"] if name.endswith(".pdf"))
        path = root / relative
        original = path.read_bytes()
        for mutation in ("missing", "changed", "extra", "symlink"):
            with self.subTest(mutation=mutation):
                extra = root / "unexpected"
                if mutation == "missing":
                    path.unlink()
                elif mutation == "changed":
                    path.write_bytes(original + b"corruption")
                elif mutation == "extra":
                    extra.write_bytes(b"unlisted artifact")
                else:
                    extra.symlink_to(path)
                with self.assertRaisesRegex(grading.InputVersionError, "artifacts failed integrity"):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                path.write_bytes(original)
                if extra.exists() or extra.is_symlink():
                    extra.unlink()

    def test_artifact_map_escape_and_condition_tampering_rejected(self):
        for mutation in ("path", "root", "condition", "task", "initial"):
            record = deepcopy(self.record)
            with self.subTest(mutation=mutation):
                if mutation == "path":
                    record["artifacts"]["sha256"]["../outside"] = "0" * 64
                    record["artifacts"]["bytes"]["../outside"] = 0
                elif mutation == "root":
                    record["artifacts"]["root"] = "/tmp"
                elif mutation == "condition":
                    record["condition"]["tool_language"] = "en"
                elif mutation == "task":
                    record["task"]["agent_input"]["user_request"] += "modified"
                else:
                    record["initial_state"]["workspace"]["current_revision"] = 1
                with self.assertRaises(grading.InputVersionError):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_fixture_or_incomplete_human_ratings_cannot_be_applied(self):
        for mutation in ("fixture", "digest", "reviewer", "null", "quality", "outcome_branch"):
            review = human_shape(self.record)
            with self.subTest(mutation=mutation):
                if mutation == "fixture": review["review_kind"] = "software_fixture"
                elif mutation == "digest": review["run_digest"] = "0" * 64
                elif mutation == "reviewer": review["reviewer"] = ""
                elif mutation == "null": review["checks"]["packet_correctness"]["passed"] = None
                elif mutation == "quality": review.pop("quality")
                else: review["quality"].pop("outcome_branch")
                with self.assertRaises(ValueError):
                    grading.apply_human_review(self.record, review, episode_directory=self.directory)

    def test_human_shaped_inputs_allow_success_and_failure_without_claiming_independence(self):
        for failures in ((), ("packet_correctness",)):
            with self.subTest(failures=failures):
                report = grading.apply_human_review(self.record, human_shape(self.record, failures),
                                                   episode_directory=self.directory)
                self.assertIs(report["task_success"], not bool(failures), report)
                self.assertFalse(report["review_provenance"]["independent_human_review"])

    def test_review_digest_binds_artifact_inventory(self):
        review = human_shape(self.record)
        record = deepcopy(self.record)
        record["artifacts"]["bytes"][next(iter(record["artifacts"]["bytes"]))] += 1
        with self.assertRaisesRegex(ValueError, "exact run digest"):
            grading.apply_human_review(record, review, episode_directory=self.directory)

    def test_cli_reports_valid_model_failure_and_does_not_overwrite(self):
        code, output = self.cli(human_shape(self.record, ("packet_correctness",)))
        self.assertEqual(code, 0)
        self.assertFalse(json.loads(output.read_text())["task_success"])
        original = output.read_bytes()
        with self.assertRaises(SystemExit):
            self.cli(human_shape(self.record))
        self.assertEqual(output.read_bytes(), original)

    def test_trace_tamper_remains_failure_even_with_positive_review_shape(self):
        record = deepcopy(self.record)
        record["final_state"]["workspace"]["current_revision"] = 99
        grading.verify_run_inputs(record, self.manifest_path)
        evaluated = grading.apply_human_review(record, human_shape(record), episode_directory=self.directory)
        self.assertFalse(evaluated["checks"]["packet_history_integrity"]["passed"])
        self.assertFalse(evaluated["task_success"])

    def test_missing_context_is_unscored_and_no_file_reconstruction_occurs(self):
        result = evaluate_run(self.record)
        self.assertEqual(result["evaluation_status"], "evaluator_error")
        self.assertIsNone(result["task_success"])
        path = self.directory / "artifacts" / next(iter(self.record["artifacts"]["sha256"]))
        path.unlink()
        with artifact_context(self.directory):
            result = evaluate_run(self.record)
        self.assertFalse(result["checks"]["packet_history_integrity"]["passed"])
        self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
