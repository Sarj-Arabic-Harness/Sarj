"""Portable entrypoint/export tests; no model or interpreter calls."""
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from scripts import pilot
from scripts.export_pilot import SOURCE_SPECS, collect_files, export_pilot

ROOT = Path(__file__).resolve().parents[1]


class PilotCliTests(unittest.TestCase):
    def test_catalog_has_exact_selected100_without_loading_pack_data(self):
        with patch("runtime.experiments.registry_for", side_effect=AssertionError("must not load packs")), redirect_stdout(io.StringIO()) as out:
            self.assertEqual(pilot.main(["list", "--json"]), 0)
        rows = json.loads(out.getvalue())
        self.assertEqual(len(rows), 100)
        self.assertEqual(len({row["task_id"] for row in rows}), 100)
        for domain in pilot.PILOT_DOMAINS:
            self.assertEqual(sum(row["domain"] == domain for row in rows), 20)

    def test_control_available_is_explicit_exact60(self):
        config, rows = pilot.pilot_config(ROOT / "configs/pilot100/reference.json", available=True, engineering=True)
        self.assertEqual(len(rows), 60)
        self.assertEqual({r["domain"] for r in rows}, {"islamic", "commercial", "government"})
        self.assertNotIn("sarj-pilot-agent40-ar", config["packs"])
        self.assertEqual(config["infrastructure_retries"], 0)
        self.assertEqual(config["user_simulator"], {"mode": "scripted"})

    def test_default_control_preserves_all100(self):
        config, rows = pilot.pilot_config(ROOT / "configs/pilot100/reference.json", engineering=True)
        self.assertEqual(len(rows), 100)
        self.assertEqual(set(config["packs"]), set(pilot.PILOT_PLUGINS))

    def test_unknown_task_cannot_enter_pilot(self):
        with self.assertRaisesRegex(ValueError, "outside the frozen"):
            pilot.pilot_config(ROOT / "configs/pilot100/reference.json", task_ids=["UNKNOWN"], engineering=True)

    def test_conflicting_available_filter_is_not_silently_empty(self):
        with self.assertRaisesRegex(ValueError, "filters conflict"):
            pilot.pilot_config(ROOT / "configs/pilot100/reference.json", available=True,
                               domains=["healthcare"], engineering=True)

    def test_explicit_task_filter_removes_unused_pack_plugins(self):
        config, rows = pilot.pilot_config(ROOT / "configs/pilot100/openai.json", task_ids=["COM-GI-001-ar"])
        self.assertEqual([r["task_id"] for r in rows], ["COM-GI-001-ar"])
        self.assertEqual(config["packs"], ["sarj-pilot-native-ar"])
        self.assertEqual(config["plugins"], [pilot.PILOT_PLUGINS["sarj-pilot-native-ar"]])

    def test_model_run_cannot_use_scripted_users_or_reference_agent(self):
        with self.assertRaisesRegex(ValueError, "Model runs require"):
            pilot.pilot_config(ROOT / "configs/pilot100/reference.json")
        with tempfile.TemporaryDirectory() as temp:
            config = json.loads((ROOT / "configs/pilot100/openai.json").read_text())
            config["user_simulator"] = {"mode": "scripted"}
            path = Path(temp) / "config.json"; path.write_text(json.dumps(config))
            with self.assertRaisesRegex(ValueError, "explicit hybrid"):
                pilot.pilot_config(path)

    def test_api_configs_do_not_embed_keys_or_change_task_limits(self):
        for name in ("openai", "vllm"):
            config, rows = pilot.pilot_config(ROOT / f"configs/pilot100/{name}.json")
            self.assertEqual(len(rows), 100)
            self.assertEqual(config["user_simulator"]["model"], "$SARJ_USER_MODEL")
            self.assertEqual(config["agent"]["action_interface"], "native")
            self.assertNotIn("api_key", json.dumps(config))
            self.assertNotIn("limits", config)

    def test_model_run_and_resume_delegate_to_shared_experiment(self):
        summary = {"trials": 100, "planned_trials": 100, "pending_review": 100,
                   "infrastructure_attempts": 0, "unscored": 0}
        with tempfile.TemporaryDirectory() as temp, redirect_stdout(io.StringIO()), \
                patch("runtime.experiments.resolve_config", side_effect=lambda x: x), \
                patch("runtime.experiments.registry_for", return_value="registry"), \
                patch("runtime.experiments.run_experiment", return_value=summary) as run:
            code = pilot.main(["run", "--config", str(ROOT / "configs/pilot100/openai.json"),
                               "--output", temp, "--resume"])
            self.assertEqual(code, 0)
            self.assertTrue(run.call_args.kwargs["resume"])
            self.assertEqual(run.call_args.kwargs["registry"], "registry")
            self.assertEqual(len(run.call_args.args[0]["task_ids"]), 100)

    def test_missing_pack_does_not_start_or_reduce_full_run(self):
        with tempfile.TemporaryDirectory() as temp, redirect_stdout(io.StringIO()), \
                patch("runtime.experiments.resolve_config", side_effect=lambda x: x), \
                patch("runtime.experiments.registry_for", side_effect=ValueError("missing pinned source")), \
                patch("runtime.experiments.run_experiment") as run:
            with self.assertRaisesRegex(ValueError, "missing pinned source"):
                pilot.main(["control", "--output", str(Path(temp) / "output")])
            run.assert_not_called()
            self.assertFalse((Path(temp) / "output").exists())

    def test_external_server_cannot_reuse_openai_provider_credential(self):
        def resolved(config):
            config["agent"].update(model="openai/wrong-provider", base_url="http://localhost:8000/v1")
            return config
        with tempfile.TemporaryDirectory() as temp, redirect_stdout(io.StringIO()), \
                patch("runtime.experiments.resolve_config", side_effect=resolved), \
                patch("runtime.experiments.registry_for") as registry:
            with self.assertRaisesRegex(ValueError, "VLLM_API_KEY separately"):
                pilot.main(["run", "--config", str(ROOT / "configs/pilot100/vllm.json"), "--output", temp])
            registry.assert_not_called()

    def test_doctor_exit_code_exposes_blocker(self):
        with patch("scripts.pilot.pilot_doctor", return_value={"status": "blocked", "model_requests_made": 0}), redirect_stdout(io.StringIO()):
            self.assertEqual(pilot.main(["doctor"]), 2)

    def test_legacy_commands_still_dispatch_without_portable_filters(self):
        with patch("scripts.pilot.legacy_main", return_value=7) as legacy:
            self.assertEqual(pilot.main(["interactive", "--task", "old"]), 7)
            legacy.assert_called_once_with(["interactive", "--task", "old"], corpus="pilot")

    def test_notebook_is_clean_and_cells_compile(self):
        notebook = json.loads((ROOT / "notebooks/pilot100.ipynb").read_text())
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                self.assertEqual(cell["outputs"], [])
                self.assertIsNone(cell["execution_count"])
                compile("".join(cell["source"]), cell["id"], "exec")
        self.assertIn("RUN_MODELS = False", json.dumps(notebook))


class PilotExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"; self.root.mkdir()
        self.data = {"status": "missing_data", "verified_files": {}, "missing": [{"path": "private-data.json"}]}
        for manifest, prefix in SOURCE_SPECS:
            name = "scripts/" + Path(manifest).parent.name + ".py"
            content = b"# frozen software fixture source\n"
            self.write(prefix + "/" + name, content)
            self.write(manifest, json.dumps({"source_prefix": prefix, "files": {name: hashlib.sha256(content).hexdigest()}}).encode())
        self.write("scripts/pilot.py", b"# uncommitted working edit\n")
        self.write("pyproject.toml", b"# software fixture\n")

    def write(self, ref, data):
        p = self.root / ref; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)

    def test_export_includes_local_edits_and_excludes_secrets_history(self):
        for ref in (".git/config", "runtime/.env", "runtime/secrets.json", "runtime/__pycache__/cached.pyc",
                    "runs/model-result.json", "integrations/native_engine/source/runs/history.json",
                    "integrations/native_engine/source/unselected.json"):
            self.write(ref, b"must not export")
        output = Path(self.temp.name) / "pilot.zip"
        with patch("scripts.export_pilot.inspect_data", return_value=self.data):
            result = export_pilot(self.root, output)
        self.assertFalse(result["full_pilot_data_ready"])
        with zipfile.ZipFile(output) as archive:
            names = archive.namelist()
            self.assertEqual(archive.read("sarj-portable-pilot/scripts/pilot.py"), b"# uncommitted working edit\n")
            self.assertTrue(all("history.json" not in n and "model-result.json" not in n for n in names))
            self.assertTrue(all(".env" not in n and "secrets.json" not in n and ".git/config" not in n for n in names))
            self.assertTrue(all("unselected.json" not in n for n in names))
            receipt = json.loads(archive.read("sarj-portable-pilot/PORTABLE_EXPORT.json"))
            self.assertEqual(receipt["source_data"]["missing"], self.data["missing"])

    def test_pinned_source_changes_block_export(self):
        self.write("integrations/native_engine/source/scripts/pilot_native.py", b"changed")
        with self.assertRaisesRegex(ValueError, "Pinned source changed"):
            collect_files(self.root, self.data)

    def test_symlinked_code_outside_project_is_rejected(self):
        outside = Path(self.temp.name) / "outside.py"; outside.write_text("secret")
        (self.root / "scripts/outside.py").symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "leaves the project"):
            collect_files(self.root, self.data)

    def test_only_verified_selected_data_can_enter_runs_directory(self):
        self.write("runs/selected/fixture.json", b"{}")
        self.write("runs/selected/unlisted.json", b"private")
        data = {**self.data, "verified_files": {"runs/selected/fixture.json": hashlib.sha256(b"{}").hexdigest()}}
        files = collect_files(self.root, data)
        self.assertIn("runs/selected/fixture.json", files)
        self.assertNotIn("runs/selected/unlisted.json", files)

    def test_existing_archive_not_overwritten(self):
        output = Path(self.temp.name) / "pilot.zip"; output.write_bytes(b"preserve")
        with patch("scripts.export_pilot.inspect_data", return_value=self.data):
            with self.assertRaises(FileExistsError):
                export_pilot(self.root, output)
        self.assertEqual(output.read_bytes(), b"preserve")

    def test_pilot52_export_contains_conversational_code_config_notebook_and_metadata(self):
        from scripts.pilot52 import COUNTS
        # Copy only software/config artifacts, never the full source data tree.
        included = (
            "scripts/pilot52.py", "runtime/conversational_user.py",
            "integrations/pilot_curation/conversational_scenarios.py",
            "integrations/pilot_curation/conversational_grading.py",
            "integrations/pilot_curation/prior_failure_questions.json",
            "integrations/pilot_curation/pack.py", "integrations/pilot_curation/worker.py",
            "configs/pilot52/selection.json", "configs/pilot52/openai.json",
            "configs/pilot52/vllm.json", "configs/pilot52/reference.json",
            "notebooks/pilot52.ipynb",
        )
        for ref in included:
            self.write(ref, (ROOT / ref).read_bytes())
        excluded = (
            "runtime/.env", "runs/conversational-curation-tests.json",
            "integrations/native_engine/source/unselected.json",
            "integrations/native_engine/source/runs/previous-model-result.json",
            "curated/cases/unselected.json", "packs/curated/ar/tasks.json",
            "packs/curated/en/tasks.json", "packs/capabilities/ar/tasks.json",
        )
        for ref in excluded:
            self.write(ref, b"not part of this portable snapshot")
        output = Path(self.temp.name) / "pilot52.zip"
        with patch("scripts.export_pilot.inspect_data", return_value=self.data), \
                patch("scripts.pilot52.cohort", return_value=[{} for _ in range(52)]) as cohort:
            result = export_pilot(self.root, output, profile="pilot52")
        cohort.assert_called_once_with(self.root.resolve())
        self.assertEqual(result["selected_tasks"], 52)
        self.assertEqual(result["profile"], "pilot52")
        self.assertFalse(result["full_pilot_data_ready"])
        with zipfile.ZipFile(output) as archive:
            manifest = json.loads(archive.read("sarj-portable-pilot/PORTABLE_EXPORT.json"))
            self.assertEqual(manifest["selected_tasks"], 52)
            self.assertEqual(manifest["profile"], "pilot52-conversational-v1")
            self.assertEqual(manifest["domain_counts"], COUNTS)
            self.assertEqual(sum(manifest["domain_counts"].values()), 52)
            self.assertEqual(manifest["entrypoint"], "scripts/pilot52.py")
            self.assertEqual(manifest["notebook"], "notebooks/pilot52.ipynb")
            self.assertEqual(manifest["selection"], "configs/pilot52/selection.json")
            self.assertTrue(manifest["live_smoke_required"])
            self.assertEqual(manifest["source_data"], self.data)
            for ref in included:
                with self.subTest(included=ref):
                    content = archive.read("sarj-portable-pilot/" + ref)
                    self.assertEqual(content, (ROOT / ref).read_bytes())
                    self.assertEqual(manifest["files"][ref], hashlib.sha256(content).hexdigest())
            for ref in excluded:
                with self.subTest(excluded=ref):
                    self.assertNotIn(ref, manifest["files"])
                    self.assertNotIn("sarj-portable-pilot/" + ref, archive.namelist())
            for manifest_ref, prefix in SOURCE_SPECS:
                source = json.loads((self.root / manifest_ref).read_text())
                for name, expected in source["files"].items():
                    content = archive.read("sarj-portable-pilot/" + prefix + "/" + name)
                    self.assertEqual(hashlib.sha256(content).hexdigest(), expected)

    def test_baseline_export_still_defaults_to100_without_cohort_dependency(self):
        for explicit in (False, True):
            with self.subTest(explicit_profile=explicit):
                output = Path(self.temp.name) / ("baseline-explicit.zip" if explicit else "baseline-default.zip")
                with patch("scripts.export_pilot.inspect_data", return_value=self.data), \
                        patch("scripts.pilot52.cohort", side_effect=AssertionError("baseline must not load follow-up selection")):
                    result = export_pilot(self.root, output, **({"profile": "pilot100"} if explicit else {}))
                self.assertEqual(result["selected_tasks"], 100)
                self.assertEqual(result["profile"], "pilot100")
                with zipfile.ZipFile(output) as archive:
                    manifest = json.loads(archive.read("sarj-portable-pilot/PORTABLE_EXPORT.json"))
                    self.assertEqual(manifest["selected_tasks"], 100)
                    self.assertEqual(manifest["schema_version"], "sarj-portable-export-v1")
                    for followup_only in ("profile", "domain_counts", "entrypoint", "notebook", "selection", "live_smoke_required"):
                        self.assertNotIn(followup_only, manifest)
                    self.assertEqual(archive.read("sarj-portable-pilot/scripts/pilot.py"), b"# uncommitted working edit\n")

    def test_pilot52_export_blocks_invalid_selection_before_writing_archive(self):
        output = Path(self.temp.name) / "invalid52.zip"
        with patch("scripts.pilot52.cohort", side_effect=ValueError("Follow-up selection omitted a required failure")), \
                patch("scripts.export_pilot.inspect_data") as inspect:
            with self.assertRaisesRegex(ValueError, "omitted a required failure"):
                export_pilot(self.root, output, profile="pilot52")
        inspect.assert_not_called()
        self.assertFalse(output.exists())

    def test_export_cli_forwards_explicit_pilot52_profile(self):
        from scripts.export_pilot import main
        output = Path(self.temp.name) / "cli52.zip"
        with patch("scripts.export_pilot.export_pilot", return_value={"selected_tasks": 52}) as export, \
                redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(main(["--root", str(self.root), "--output", str(output), "--profile", "pilot52"]), 0)
        export.assert_called_once_with(self.root, output, profile="pilot52")
        self.assertEqual(json.loads(stdout.getvalue())["selected_tasks"], 52)


if __name__ == "__main__":
    unittest.main()
