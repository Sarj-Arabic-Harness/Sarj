"""Task6 grading rejects changed evidence and nonhuman review attribution."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.sa_vat_example_audit import conditions
from evaluation.evaluate import digest_record, evaluate_run
from scripts import grade_saudi_vat as grading
from domains.government.shared import grading as shared_grading
from tests.test_saudi_vat_runtime import make_record
from tests.test_jordan_birth_grading import review_shape


class SaudiVatGradingTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.record = make_record()
        hashes = {}
        for relative in grading.required_input_paths():
            content = (grading.ROOT / relative).read_bytes()
            target = self.directory / 'inputs' / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            hashes[relative] = hashlib.sha256(content).hexdigest()
        self.manifest_path = self.directory / 'manifest.json'
        self.manifest = {'task_id': grading.TASK_ID, 'condition': deepcopy(self.record['condition']),
                         'input_files_unchanged_during_run': True, 'sha256': hashes}
        self.write_manifest()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest))

    def test_required_source_and_code_hashes_verify_and_review_remains_pending(self):
        self.assertEqual(grading.verify_run_inputs(self.record, self.manifest_path)['task_id'], conditions.TASK_ID)
        self.assertEqual(evaluate_run(self.record)['evaluation_status'], 'pending_review')
        for relative in ('scripts/grade_saudi_vat.py', 'scripts/run_saudi_vat_software.py',
                         grading.PACKAGE_RELATIVE + '/full_sources.json'):
            digest = self.manifest['sha256'].pop(relative)
            self.write_manifest()
            with self.assertRaisesRegex(grading.InputVersionError, 'omits required'):
                grading.verify_run_inputs(self.record, self.manifest_path)
            self.manifest['sha256'][relative] = digest

    def test_tampered_snapshot_or_current_code_is_rejected(self):
        source = self.directory / 'inputs' / grading.PACKAGE_RELATIVE / 'full_sources.json'
        original = source.read_bytes()
        source.write_bytes(original + b'\n')
        with self.assertRaisesRegex(grading.InputVersionError, 'Retained input failed'):
            grading.verify_run_inputs(self.record, self.manifest_path)
        source.write_bytes(original)
        read = Path.read_bytes
        def changed(path):
            raw = read(path)
            return raw + b'\n' if path == grading.ROOT / 'runtime/environment.py' else raw
        with patch.object(Path, 'read_bytes', changed):
            with self.assertRaisesRegex(grading.InputVersionError, 'Current checkout differs'):
                grading.verify_run_inputs(self.record, self.manifest_path)

    def test_changed_task_condition_or_catalog_is_rejected(self):
        for field, value in [('task', {'task_id': 'GOV-GI-JO-001-ar'}),
                             ('condition', conditions.condition_metadata('en')),
                             ('initial_state', {'document_ids': []})]:
            record = deepcopy(self.record)
            record[field] = value
            with self.assertRaises(grading.InputVersionError):
                grading.verify_run_inputs(record, self.manifest_path)
        self.manifest['task_version'] = '1'
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, 'version'):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_nonhuman_wrong_digest_and_incomplete_review_cannot_be_promoted(self):
        for kind in ('llm_judge', 'software_fixture', None):
            review = review_shape(self.record)
            review['review_kind'] = kind
            with patch.object(shared_grading, 'evaluate_run') as evaluate:
                with self.assertRaisesRegex(ValueError, 'actual completed human'):
                    grading.apply_human_review(self.record, review)
            evaluate.assert_not_called()
        for field, value in [('run_digest', '0' * 64), ('reviewer', '')]:
            review = review_shape(self.record)
            review[field] = value
            with self.assertRaises(ValueError): grading.apply_human_review(self.record, review)
        review = review_shape(self.record)
        review['checks']['answer_correctness']['passed'] = None
        with self.assertRaises(ValueError): grading.apply_human_review(self.record, review)

    def test_human_shaped_test_rating_does_not_override_forged_state(self):
        record = deepcopy(self.record)
        record['final_state']['document_ids'].append('FORGED')
        grading.verify_run_inputs(record, self.manifest_path)
        result = grading.apply_human_review(record, review_shape(record))
        self.assertFalse(result['checks']['unchanged_sources']['passed'])
        self.assertFalse(result['task_success'])


if __name__ == '__main__':
    unittest.main()
