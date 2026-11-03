"""Construction and snapshot drift tests; no agent/provider calls are needed."""
from copy import deepcopy
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts import benchmark_data as data
# Keep both trusted handler modules bound to this checkout before temporary
# fixture roots enter the runtime import path; deleted temp packages must never
# remain the Python package's origin between tests.
import domains.education.tools
import domains.healthcare.tools


ROOT = Path(__file__).resolve().parents[1]


class BenchmarkDataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for folder in ("benchmark", "runtime", "evaluation", "domains", "scripts", "templates"):
            shutil.copytree(ROOT / folder, self.root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for name in ("pyproject.toml", "uv.lock"):
            shutil.copyfile(ROOT / name, self.root / name)
        manifest = self.root / "benchmark/manifest.json"
        if manifest.exists():
            manifest.unlink()
        self.git_patch = patch.object(data, "_git_head", return_value="5" * 40)
        self.git_patch.start()
        self.addCleanup(self.git_patch.stop)

    def tasks(self, domain="education"):
        return data.load_json(self.root / f"benchmark/{domain}/tasks.json")

    def write_tasks(self, tasks, domain="education"):
        data._write_json(self.root / f"benchmark/{domain}/tasks.json", tasks)

    def test_current_corpus_compiles_and_sources_verify_offline(self):
        with patch("urllib.request.urlopen", side_effect=AssertionError("No network")):
            result = data.validate_corpus(self.root)
        self.assertEqual(result["task_count"], 48)
        self.assertEqual(result["scenario_count"], 36)
        self.assertEqual(result["families"], {"ES2": 12, "ET1": 12, "HP1": 12, "HC1": 12})
        self.assertEqual(result["source_import"]["verified_records"], 8)
        self.assertEqual(result["manifest"]["status"], "absent")

    def test_duplicate_task_id_is_rejected(self):
        tasks = self.tasks()
        tasks[1]["task_id"] = tasks[0]["task_id"]
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "Duplicate task_id"):
            data.validate_corpus(self.root, False)

    def test_duplicate_request_is_rejected_even_with_whitespace_changes(self):
        tasks = self.tasks()
        tasks[2]["agent_input"]["user_request"] = "  " + tasks[0]["agent_input"]["user_request"].replace("\n", "  ")
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "Duplicate normalized user request"):
            data.validate_corpus(self.root, False)

    def test_role_and_language_variants_cannot_cross_splits(self):
        tasks = self.tasks()
        tasks[0]["split"] = "test"
        self.write_tasks(tasks)
        path = self.root / "benchmark/education/translations.json"
        drafts = data.load_json(path)
        drafts["variants"][0]["split"] = "test"
        data._write_json(path, drafts)
        with self.assertRaisesRegex(ValueError, "Cross-split"):
            data.validate_corpus(self.root, False)

    def test_mathdial_qid_lineage_cannot_be_relabelled(self):
        tasks = self.tasks()
        task = next(task for task in tasks if task["benchmark_metadata"]["source_sample_id"])
        meta = task["benchmark_metadata"]
        meta["source_group_id"] = "mathdial:train:qid:999999"
        meta["lineage"]["source_group_id"] = meta["source_group_id"]
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "source lineage"):
            data.validate_corpus(self.root, False)

    def test_claimed_import_requires_the_real_selected_sample(self):
        tasks = self.tasks()
        task = next(task for task in tasks if task["benchmark_metadata"]["source_sample_id"])
        task["benchmark_metadata"]["source_sample_id"] = "mathdial-invented"
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "source sample lineage"):
            data.validate_corpus(self.root, False)

    def test_reference_coverage_and_tool_schemas_are_checked(self):
        path = self.root / "benchmark/healthcare/references.json"
        refs = data.load_json(path)
        refs["HP1-DEV-001-ar"][0]["arguments"]["date"] = "not-a-date"
        data._write_json(path, refs)
        with self.assertRaisesRegex(ValueError, "Reference tool schema"):
            data.validate_corpus(self.root, False)

    def test_reference_map_rejects_extra_task(self):
        path = self.root / "benchmark/education/references.json"
        refs = data.load_json(path)
        refs["INVENTED"] = deepcopy(next(iter(refs.values())))
        data._write_json(path, refs)
        with self.assertRaisesRegex(ValueError, "cover exactly"):
            data.validate_corpus(self.root, False)

    def test_formal_task_schema_is_enforced(self):
        tasks = self.tasks()
        tasks[0]["schema_version"] = "0.4-draft"
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "Task schema error"):
            data.validate_corpus(self.root, False)

    def test_duplicate_json_keys_are_not_silently_accepted(self):
        path = self.root / "benchmark/education/cases/ES2-EDU-001-ar/rubric.json"
        path.write_text('{"review_status":"draft","review_status":"reviewed"}')
        with self.assertRaisesRegex(ValueError, "Duplicate JSON key"):
            data.validate_corpus(self.root, False)

    def test_missing_and_escaping_paths_are_rejected(self):
        tasks = self.tasks()
        tasks[0]["environment"]["db_ref"] = "../outside.json"
        self.write_tasks(tasks)
        with self.assertRaisesRegex(ValueError, "escaping corpus path"):
            data.validate_corpus(self.root, False)

    def test_gold_labelled_fixture_identifier_is_rejected(self):
        task = self.tasks("healthcare")[0]
        path = self.root / task["environment"]["db_ref"]
        fixture = data.load_json(path)
        slot = next(iter(fixture["slots"].values()))
        slot["slot_id"] += "-GOLD"
        data._write_json(path, fixture)
        with self.assertRaisesRegex(ValueError, "gold ID cue"):
            data.validate_corpus(self.root, False)

    def test_inspection_has_all_complete_private_cards_and_catalog(self):
        result = data.inspection(self.root)
        doc = (self.root / result["inspection"]).read_text()
        rows = [data.parse_json(line) for line in (self.root / result["catalog"]).read_text().splitlines()]
        self.assertEqual(len(rows), 48)
        self.assertEqual(doc.count("### Exact active Arabic request"), 48)
        self.assertEqual(doc.count("### Inactive English request draft"), 48)
        self.assertEqual(doc.count("### Complete private starting values"), 48)
        self.assertIn('"private_final_answer": 54', doc)
        self.assertIn('"expected_status_if_absent": "not_found"', doc)
        self.assertIn("never send it to an evaluated agent", doc)

    def test_freeze_records_provenance_and_detects_fixture_drift(self):
        result = data.freeze(self.root)
        self.assertEqual(result["task_count"], 48)
        self.assertEqual(data.validate_corpus(self.root)["manifest"]["status"], "verified")
        manifest = data.load_json(self.root / result["manifest"])
        self.assertEqual(manifest["base_head"], "5" * 40)
        self.assertEqual(manifest["checked_latest_team_commit"], data.LATEST_TEAM_COMMIT)
        task = self.tasks()[1]
        path = self.root / task["environment"]["db_ref"]
        fixture = data.load_json(path)
        next(iter(fixture["assignments"].values()))["title"] = "A changed neutral title"
        data._write_json(path, fixture)
        with self.assertRaisesRegex(ValueError, "content drift"):
            data.validate_corpus(self.root)

    def test_freeze_detects_added_runtime_and_data_files(self):
        data.freeze(self.root)
        for relative in ("runtime/new_adapter.py", "benchmark/new_rows.json", "translations/new_revision.json"):
            path = self.root / relative
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text("{}" if path.suffix == ".json" else "# new code\n")
            with self.assertRaisesRegex(ValueError, "inventory drift"):
                data.validate_corpus(self.root)
            path.unlink()

    def test_freeze_detects_removed_and_changed_implementation(self):
        data.freeze(self.root)
        path = self.root / "evaluation/healthcare.py"
        original = path.read_bytes()
        path.write_bytes(original + b"\n# changed grader\n")
        with self.assertRaisesRegex(ValueError, "content drift"):
            data.validate_corpus(self.root)
        path.unlink()
        with self.assertRaisesRegex(ValueError, "inventory drift"):
            data.validate_corpus(self.root)

    def test_manifest_cannot_claim_unearned_validation_or_counts(self):
        data.freeze(self.root)
        path = self.root / "benchmark/manifest.json"
        manifest = data.load_json(path)
        manifest["human_validation"] = "complete"
        data._write_json(path, manifest)
        with self.assertRaisesRegex(ValueError, "provenance/review"):
            data.validate_corpus(self.root)
        manifest["human_validation"] = "pending"
        manifest["task_count"] = 999
        data._write_json(path, manifest)
        with self.assertRaisesRegex(ValueError, "counts disagree"):
            data.validate_corpus(self.root)

    def test_failed_validation_does_not_replace_existing_freeze(self):
        data.freeze(self.root)
        path = self.root / "benchmark/manifest.json"
        original = path.read_bytes()
        tasks = self.tasks()
        tasks[1]["task_id"] = tasks[0]["task_id"]
        self.write_tasks(tasks)
        with self.assertRaises(ValueError):
            data.freeze(self.root)
        self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
