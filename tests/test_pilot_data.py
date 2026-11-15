"""Importer software fixtures only; these are not benchmark task examples."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from integrations.pilot_data.prepare import (
    ARRAY_REF, DataPreparationError, OUTPUT_REF, PACK_MANIFEST_REF,
    PILOT_MANIFEST_REF, REGISTRY_REF, SELECTION_REF, SOURCE_MANIFEST_REF,
    digest, export_data, inspect_data, object_digest, prepare_data,
)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


class PilotDataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repository"
        self.source = Path(self.temp.name) / "teammate"
        self.root.mkdir(); self.source.mkdir()
        self.tasks = []
        self.registry = {"families": {}}
        self.rows = []
        self.curated_files = {}
        self.expansion_files = {}
        self.transforms = []
        self.cache_ref = "runs/expansion-100-20261031/sources-qualified/manifest.json"
        cache = {"files": {}}
        for tid, domain, family, group in [
            ("SOFTWARE-ED-ar", "education", "ES2", "software:education"),
            ("SOFTWARE-HC-ar", "healthcare", "HC1", "medagentbench:patient:SOFTWARE1"),
            ("SOFTWARE-HC-ADAPT-X-ar", "healthcare", "HC2", "medagentbench:patient:SOFTWARE2"),
        ]:
            cid = tid.removesuffix("-ar")
            state = (f"packs/agent500/state/ar/{tid}.json" if domain == "education" else
                     f"runs/expansion-100-20261031/compiled/fixtures/{cid}.json" if "ADAPT" in tid else
                     f"runs/curated-fhir/fixtures/{cid}.json")
            content = encoded({"software_fixture": True, "facts": [cid]})
            self.write(self.root if domain == "education" else self.source, state, content)
            hashes = self.expansion_files if "ADAPT" in tid else self.curated_files
            hashes[state] = digest(content)
            if domain == "education":
                self.transforms.append({"state_ref": state, "state_sha256": digest(content)})
            task = {"task_id": tid, "domain": domain, "domain_context": {"pilot_family": family},
                    "benchmark_metadata": {"source_group_id": group, "underlying_case_id": cid,
                                           "capability_profile": {"kind": "normal"}},
                    "environment": {"policy_ref": "software/policy.md", "tools_ref": "software/tools.json", "db_ref": state},
                    "evaluation": {}}
            if domain == "healthcare":
                patient = group.split(":")[-1]
                prefix = str(Path(self.cache_ref).parent) if "ADAPT" in tid else "runs/curated-fhir"
                observation = f"{prefix}/observations/{patient}-GLU.json"
                data = encoded({"software_fixture": True, "pages": []})
                self.write(self.source, observation, data)
                if "ADAPT" in tid:
                    cache["files"][f"observations/{patient}-GLU.json"] = digest(data)
                else:
                    self.curated_files[observation] = digest(data)
                task["evaluation"] = {"source_material": {"source_observations_ref": observation}}
            self.tasks.append(task)
            entry = {"underlying_case_id": cid, "task_ids": {"ar": tid}, "family": family,
                     "case_ref": ARRAY_REF, "source_group_id": group}
            self.registry["families"].setdefault(family, {"cases": []})["cases"].append(entry)
            self.rows.append({"task_id": tid, "domain": domain, "family": family, "source_group_id": group,
                              "source_path": ARRAY_REF, "registry_entry_sha256": object_digest(entry), "profile": "normal"})
        self.write(self.source, self.cache_ref, encoded(cache))
        self.cache_hash = digest(encoded(cache))
        self.write(self.root, "software/policy.md", b"Software fixture, not benchmark policy.\n")
        self.write(self.root, "software/tools.json", b"[]\n")
        self.write(self.root, "packs/agent500/references.json", b"{}\n")
        self.write(self.root, PACK_MANIFEST_REF, encoded({
            "schema_version": "sarj-pack-v1", "pack_id": "sarj-agent500-ar", "pack_version": "software-fixture",
            "status": "engineering_fixture_not_benchmark", "tasks_ref": ARRAY_REF,
            "references_ref": "packs/agent500/references.json", "sources_ref": SOURCE_MANIFEST_REF,
            "family_modes": {"ES2": "agent_workflow", "HC1": "agent_workflow", "HC2": "agent_workflow"},
            "required_capabilities": ["text"], "human_validation": "pending"}))
        self.pin()

    @staticmethod
    def write(root, ref, content):
        path = root / ref
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def pin(self):
        raw = encoded(self.tasks)
        self.write(self.source, ARRAY_REF, raw)
        self.write(self.root, REGISTRY_REF, encoded(self.registry))
        for row in self.rows:
            row.update(source_array_sha256=digest(raw), registry_source_sha256=digest(encoded(self.registry)))
        self.write(self.root, SELECTION_REF, encoded({"selection_id": "software-only", "tasks": self.rows}))
        self.write(self.root, SOURCE_MANIFEST_REF, encoded({
            "task_array": ARRAY_REF, "task_array_sha256": digest(raw), "transformations": self.transforms}))
        self.write(self.root, "curated/manifest.json", encoded({"files": self.curated_files}))
        self.write(self.root, "expansion/100/manifest.json", encoded({"files": self.expansion_files,
            "source_cache_manifest": self.cache_ref, "source_cache_manifest_sha256": self.cache_hash}))

    def test_missing_report_is_precise_and_read_only(self):
        report = inspect_data(self.root)
        self.assertEqual(report["status"], "missing_data")
        self.assertFalse(report["task_definitions_verified"])
        self.assertEqual(report["selected_task_count"], 3)
        self.assertIn(ARRAY_REF, [x["path"] for x in report["missing"]])
        self.assertFalse((self.root / OUTPUT_REF).exists())
        self.assertEqual(report["verified_file_count"], 1)

    def test_import_preserves_exact_task_objects_and_is_idempotent(self):
        report = prepare_data(self.root, source_root=self.source)
        self.assertEqual(report["status"], "ready")
        self.assertTrue(report["prepared"])
        subset = json.loads((self.root / OUTPUT_REF / "tasks.ar.json").read_text())
        self.assertEqual(subset, self.tasks)
        receipt = (self.root / OUTPUT_REF / "receipt.json").read_bytes()
        again = prepare_data(self.root)
        self.assertTrue(again["prepared"])
        self.assertEqual(receipt, (self.root / OUTPUT_REF / "receipt.json").read_bytes())
        self.assertEqual(again["files_to_import"], [])

    def test_inspection_of_available_source_does_not_copy(self):
        report = inspect_data(self.root, source_root=self.source)
        self.assertEqual(report["status"], "ready")
        self.assertFalse((self.root / ARRAY_REF).exists())

    def test_export_roundtrip_copies_selected_dependencies_only(self):
        self.write(self.source, "runs/unselected/private.json", b'{"private":true}')
        destination = Path(self.temp.name) / "export"
        report = export_data(self.root, destination, source_root=self.source)
        self.assertTrue(report["exported"])
        self.assertFalse((destination / "runs/unselected").exists())
        self.assertFalse((self.root / ARRAY_REF).exists())
        prepared = prepare_data(self.root, source_root=destination)
        self.assertTrue(prepared["prepared"])

    def test_export_blocked_without_source_cache(self):
        destination = Path(self.temp.name) / "export"
        report = export_data(self.root, destination)
        self.assertEqual(report["status"], "missing_data")
        self.assertFalse(destination.exists())

    def test_export_conflict_is_detected_before_writes(self):
        destination = Path(self.temp.name) / "export"
        self.write(destination, ARRAY_REF, b"[]")
        with self.assertRaisesRegex(DataPreparationError, "different exported data"):
            export_data(self.root, destination, source_root=self.source)
        self.assertFalse((destination / self.cache_ref).exists())

    def test_wrong_array_bytes_are_rejected_before_import(self):
        with (self.source / ARRAY_REF).open("ab") as handle:
            handle.write(b" ")
        with self.assertRaisesRegex(DataPreparationError, "digest mismatch"):
            prepare_data(self.root, source_root=self.source)
        self.assertFalse((self.root / ARRAY_REF).exists())
        self.assertFalse((self.root / self.cache_ref).exists())

    def test_conflicting_existing_state_is_not_overwritten(self):
        ref = self.tasks[1]["environment"]["db_ref"]
        self.write(self.root, ref, b'{"changed":true}')
        with self.assertRaisesRegex(DataPreparationError, "digest mismatch"):
            prepare_data(self.root, source_root=self.source)
        self.assertEqual((self.root / ref).read_bytes(), b'{"changed":true}')
        self.assertFalse((self.root / ARRAY_REF).exists())

    def test_unselected_cache_files_are_not_copied(self):
        self.write(self.source, "runs/unselected/private.json", b'{"private":true}')
        prepare_data(self.root, source_root=self.source)
        self.assertFalse((self.root / "runs/unselected").exists())

    def test_missing_required_snapshot_prevents_partial_import(self):
        ref = self.tasks[1]["evaluation"]["source_material"]["source_observations_ref"]
        (self.source / ref).unlink()
        report = prepare_data(self.root, source_root=self.source)
        self.assertEqual(report["status"], "missing_data")
        self.assertEqual([item["path"] for item in report["missing"]], [ref])
        self.assertFalse((self.root / ARRAY_REF).exists())

    def test_source_symlink_escape_is_rejected(self):
        ref = self.tasks[1]["environment"]["db_ref"]
        outside = Path(self.temp.name) / "outside.json"
        outside.write_bytes((self.source / ref).read_bytes())
        (self.source / ref).unlink(); (self.source / ref).symlink_to(outside)
        with self.assertRaisesRegex(DataPreparationError, "leaves its checkout"):
            inspect_data(self.root, source_root=self.source)

    def test_task_dependency_path_traversal_is_rejected(self):
        self.tasks[1]["environment"]["db_ref"] = "../outside.json"
        self.pin()
        with self.assertRaisesRegex(DataPreparationError, "safe repository-relative"):
            prepare_data(self.root, source_root=self.source)

    def test_cache_manifest_traversal_is_rejected_even_when_unselected(self):
        raw = encoded({"files": {"../outside.json": "a" * 64}})
        self.write(self.source, self.cache_ref, raw)
        self.cache_hash = digest(raw); self.pin()
        with self.assertRaisesRegex(DataPreparationError, "safe repository-relative"):
            inspect_data(self.root, source_root=self.source)

    def test_cache_manifest_hash_is_checked_before_using_entries(self):
        self.write(self.source, self.cache_ref, b'{"files":{}}')
        with self.assertRaisesRegex(DataPreparationError, "digest mismatch"):
            inspect_data(self.root, source_root=self.source)

    def test_wrong_task_profile_is_not_silently_relabelled(self):
        self.tasks[1]["benchmark_metadata"]["capability_profile"]["kind"] = "correction"
        self.pin()
        with self.assertRaisesRegex(DataPreparationError, "identity/profile differs"):
            inspect_data(self.root, source_root=self.source)

    def test_missing_selected_task_rejected(self):
        self.tasks.pop()
        self.pin()
        with self.assertRaisesRegex(DataPreparationError, "does not contain selected"):
            inspect_data(self.root, source_root=self.source)

    def test_duplicate_task_ids_rejected(self):
        self.tasks.append(deepcopy(self.tasks[0])); self.pin()
        with self.assertRaisesRegex(DataPreparationError, "duplicated task IDs"):
            inspect_data(self.root, source_root=self.source)

    def test_registry_change_rejected(self):
        self.write(self.root, REGISTRY_REF, encoded({"families": {}}))
        with self.assertRaisesRegex(DataPreparationError, "registry identity changed"):
            inspect_data(self.root, source_root=self.source)

    def test_existing_subset_conflict_prevents_source_import(self):
        self.write(self.root, PILOT_MANIFEST_REF, b'{"changed":true}')
        with self.assertRaisesRegex(DataPreparationError, "different prepared subset"):
            prepare_data(self.root, source_root=self.source)
        self.assertFalse((self.root / ARRAY_REF).exists())

    def test_unpinned_missing_executable_is_never_imported(self):
        self.tasks[1]["environment"]["policy_ref"] = "software/teammate.py"
        self.write(self.source, "software/teammate.py", b"raise RuntimeError('must never run')\n")
        self.pin()
        with self.assertRaisesRegex(DataPreparationError, "unpinned data or executable"):
            prepare_data(self.root, source_root=self.source)

    def test_pack_keeps_canonical_case_identity_and_native_grader(self):
        from unittest.mock import patch, sentinel
        from integrations.pilot_data.pack import register
        from integrations.pilot_data.conversational_grading import checks
        from runtime.packs import PackRegistry
        prepare_data(self.root, source_root=self.source)
        registry = PackRegistry(); register(registry, self.root)
        pack = registry.get("sarj-pilot-agent40-ar")
        pack.validate_agent({"type": "reference"})
        self.assertIs(pack.checker, checks)
        for metadata in ({}, {'user_simulator': {'mode': 'scripted'}},
                         {'user_simulator': {'mode': 'hybrid'}}):
            with self.subTest(metadata=metadata), patch(
                    'integrations.pilot_data.conversational_grading.legacy_checks',
                    return_value=sentinel.legacy_result) as native_checks:
                self.assertIs(pack.checker(self.tasks[0], metadata), sentinel.legacy_result)
                native_checks.assert_called_once_with(self.tasks[0], metadata)
        self.assertEqual(pack.execution_key(self.tasks[0]), ("sarj-agent500-ar", self.tasks[0]["task_id"]))
        self.assertEqual(pack.execution_key(self.tasks[1]), ("sarj-curated-ar", self.tasks[1]["task_id"]))

    def test_modified_subset_and_receipt_cannot_bypass_source_check(self):
        from integrations.pilot_data.pack import register
        from runtime.packs import PackRegistry
        prepare_data(self.root, source_root=self.source)
        tasks = deepcopy(self.tasks); tasks[0]["extra_answer"] = "tampered"
        self.write(self.root, OUTPUT_REF + "/tasks.ar.json", encoded(tasks))
        receipt = json.loads((self.root / OUTPUT_REF / "receipt.json").read_text())
        receipt["selected_task_sha256"] = {t["task_id"]: object_digest(t) for t in tasks}
        self.write(self.root, OUTPUT_REF + "/receipt.json", encoded(receipt))
        with self.assertRaisesRegex(DataPreparationError, "differs from its selected source"):
            register(PackRegistry(), self.root)


if __name__ == "__main__":
    unittest.main()
