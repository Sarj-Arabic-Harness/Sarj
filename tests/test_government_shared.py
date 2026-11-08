"""Cross-package guards for the shared government cleanup."""
import importlib
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.shared.grading import InputVersionError
from scripts import grade_attestation, grade_government, grade_uae_identity
from scripts import run_attestation_software, run_uae_identity_software
from scripts.audit_government_tasks import audit, render_index, INDEX, ROOT
from scripts import audit_government_tasks as task_audit
from runtime.catalog import list_profiles


class SharedGovernmentTests(unittest.TestCase):
    def test_every_grader_captures_the_shared_code_it_executes(self):
        entries = json.loads((ROOT / 'domains/government/scenarios/manifest.json').read_text())['tasks']
        helpers = {'domains/government/shared/__init__.py',
                   'domains/government/shared/conditions.py',
                   'domains/government/shared/grading.py'}
        for entry in entries:
            with self.subTest(task=entry['task_id']):
                grader = importlib.import_module(entry['grader_ref'][:-3].replace('/', '.'))
                required = (grader.required_input_paths(entry['task_id'])
                            if entry['grader_ref'] == 'scripts/grade_government_workspace.py'
                            else grader.required_input_paths())
                self.assertTrue(helpers <= required)

    def test_exporters_capture_every_strict_grading_dependency(self):
        for exporter, grader in ((run_attestation_software, grade_attestation),
                                 (run_uae_identity_software, grade_uae_identity)):
            captured = {p.relative_to(ROOT).as_posix() for p in exporter.input_paths()}
            self.assertTrue(grader.required_input_paths() <= captured)

    def test_changed_run_inputs_are_rejected_before_source_or_semantic_grading(self):
        # Task1 previously enforced this only in its CLI; imported verification
        # must enforce the same boundary as every other strict grader.
        manifest = {'task_id': grade_government.TASK_ID,
                    'input_files_unchanged_during_run': True}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'manifest.json'
            path.write_text(json.dumps(manifest))
            with patch.object(grade_government, 'required_input_paths', return_value=set()):
                with self.assertRaisesRegex(InputVersionError, 'Recorded inputs changed'):
                    grade_government.verify_run_inputs({'input_files_unchanged_during_run': False}, path)

    def test_task_index_agrees_with_actual_sources_checks_and_registry(self):
        result = audit()
        registered = {p['task']['task_id'] for p in list_profiles() if p['domain'] == 'government'}
        self.assertEqual({row['task_id'] for row in result['tasks']}, registered)
        self.assertEqual(INDEX.read_text(), render_index(result))
        self.assertTrue(all(row['source_integrity'] == 'verified' for row in result['tasks']))
        self.assertTrue(all(row['human_review'] == 'pending' for row in result['tasks']))

    def test_construction_audit_does_not_require_a_model_pilot(self):
        original = task_audit.read_json

        def without_pilot(path):
            value = original(path)
            if path == task_audit.MANIFEST:
                value = deepcopy(value)
                value['tasks'][0].pop('pilot_report_ref')
            return value

        with patch.object(task_audit, 'read_json', side_effect=without_pilot):
            result = audit()
        self.assertIsNone(result['tasks'][0]['pair_path'])
        self.assertIsNone(result['tasks'][0]['frozen_commit'])
        self.assertIn('No selected API pilot.', render_index(result))


if __name__ == '__main__':
    unittest.main()
