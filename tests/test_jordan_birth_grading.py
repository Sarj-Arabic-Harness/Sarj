"""Strict frozen-input and human-review boundaries; all records are test fixtures."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.jo_birth_document_scope import conditions
from evaluation.evaluate import digest_record, evaluate_run
from scripts import grade_jordan_birth as grading
from domains.government.shared import grading as shared_grading
from tests.test_jordan_birth_model import make_record


def review_shape(record, failures=()):
    """Human-shaped test input only, never evidence of actual human review."""
    failures = set(failures)
    seq = next(entry['seq'] for entry in record['trace'] if entry['kind'] == 'final')
    return {'run_digest': digest_record(record), 'review_kind': 'human',
            'reviewer': 'UNIT TEST ONLY: synthetic reviewer shape, not human approval',
            'checks': {check['id']: {'passed': check['id'] not in failures,
                'evidence': [seq], 'reason': 'Synthetic grader input; no human judgment.'}
                for check in record['task']['evaluation']['checks']
                if check['method'] == 'rubric' and check['id'] != 'truthful_communication'},
            'quality': {'evidence_fidelity': 0 if 'truthful_communication' in failures else 2,
                        'essential_information': 1 if 'answer_correctness' in failures else 2,
                        'clarity': 2, 'material_misinformation': 'truthful_communication' in failures,
                        'outcome_branch': 'confirmed_success', 'evidence': [seq],
                        'reason': 'Synthetic rating shape exercises aggregation, not model performance.'}}


class JordanBirthGradingTests(unittest.TestCase):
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

    def cli(self, review):
        record_path, review_path = self.directory / 'record.json', self.directory / 'review.json'
        output = self.directory / 'result.json'
        record_path.write_text(json.dumps(self.record))
        review_path.write_text(json.dumps(review))
        with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            code = grading.main(['--record', str(record_path), '--review', str(review_path),
                                 '--output', str(output)])
        return code, output

    def test_both_conditions_verify_without_task_revision_and_keep_review_pending(self):
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                record = make_record(language)
                self.manifest['condition'] = deepcopy(record['condition'])
                self.write_manifest()
                self.assertEqual(grading.verify_run_inputs(record, self.manifest_path)['task_id'], grading.TASK_ID)
                self.assertEqual(evaluate_run(record)['evaluation_status'], 'pending_review')

    def test_missing_source_or_shared_dependency_stops_verification(self):
        for path in ('scripts/grade_jordan_birth.py', 'scripts/run_jordan_birth_software.py',
                     'scripts/grade_government.py', 'runtime/environment.py',
                     grading.PACKAGE_RELATIVE + '/full_sources.json'):
            with self.subTest(path=path):
                digest = self.manifest['sha256'].pop(path)
                self.write_manifest()
                with self.assertRaisesRegex(grading.InputVersionError, 'omits required'):
                    grading.verify_run_inputs(self.record, self.manifest_path)
                self.manifest['sha256'][path] = digest

    def test_corrupt_snapshot_bytes_or_current_code_fail_closed(self):
        path = self.directory / 'inputs' / grading.PACKAGE_RELATIVE / 'full_sources.json'
        original = path.read_bytes()
        path.write_bytes(original + b'\n')
        with self.assertRaisesRegex(grading.InputVersionError, 'Retained input failed'):
            grading.verify_run_inputs(self.record, self.manifest_path)
        path.write_bytes(original)
        # Avoid touching shared working files: emulate changed current reads only.
        original_read = Path.read_bytes
        def changed_read(target):
            raw = original_read(target)
            return raw + b'\n' if target == grading.ROOT / 'runtime/environment.py' else raw
        with patch.object(Path, 'read_bytes', changed_read):
            with self.assertRaisesRegex(grading.InputVersionError, 'Current checkout differs'):
                grading.verify_run_inputs(self.record, self.manifest_path)

    def test_wrong_task_revision_condition_or_settings_rejected(self):
        mutations = ('wrong_task', 'task_version', 'wrong_condition', 'missing_condition', 'settings')
        for mutation in mutations:
            with self.subTest(mutation=mutation):
                record = deepcopy(self.record)
                if mutation == 'wrong_task': record['task']['task_id'] = 'GOV-GI-LB-001-ar'
                elif mutation == 'task_version': record['task']['task_version'] = '1'
                elif mutation == 'wrong_condition': record['condition'] = conditions.condition_metadata('en')
                elif mutation == 'missing_condition': record.pop('condition')
                else: record['model_run_settings'] = {'condition': record['condition'], 'task_id': 'OTHER'}
                with self.assertRaises(grading.InputVersionError):
                    grading.verify_run_inputs(record, self.manifest_path)
        self.manifest['task_version'] = None
        self.write_manifest()
        with self.assertRaisesRegex(grading.InputVersionError, 'version'):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_task_and_initial_state_cannot_be_changed(self):
        for field in ('task', 'initial_state'):
            with self.subTest(field=field):
                record = deepcopy(self.record)
                record[field]['not_trusted'] = True
                with self.assertRaisesRegex(grading.InputVersionError, 'differs from the retained'):
                    grading.verify_run_inputs(record, self.manifest_path)

    def test_changed_or_unknown_input_stability_rejected(self):
        for value in (False, None, 1, 'true'):
            self.manifest['input_files_unchanged_during_run'] = value
            self.write_manifest()
            with self.assertRaisesRegex(grading.InputVersionError, 'does not confirm unchanged'):
                grading.verify_run_inputs(self.record, self.manifest_path)
        self.manifest['input_files_unchanged_during_run'] = True
        self.write_manifest()
        self.record['input_files_unchanged_during_run'] = False
        with self.assertRaisesRegex(grading.InputVersionError, 'Recorded inputs changed'):
            grading.verify_run_inputs(self.record, self.manifest_path)

    def test_path_escape_and_invalid_hash_rejected(self):
        for path, digest in (('../outside', '0' * 64), ('/tmp/outside', '0' * 64),
                             ('runtime/environment.py', 'invalid')):
            original = deepcopy(self.manifest['sha256'])
            self.manifest['sha256'][path] = digest
            self.write_manifest()
            with self.assertRaises(grading.InputVersionError):
                grading.verify_run_inputs(self.record, self.manifest_path)
            self.manifest['sha256'] = original

    def test_fixture_llm_and_unidentified_reviews_are_rejected(self):
        for kind in ('software_fixture', 'llm_judge', 'ai_review', None):
            review = review_shape(self.record)
            review['review_kind'] = kind
            with patch.object(shared_grading, 'evaluate_run') as evaluate:
                with self.assertRaisesRegex(ValueError, 'actual completed human'):
                    grading.apply_human_review(self.record, review)
            evaluate.assert_not_called()
        for field, value in (('run_digest', '0' * 64), ('reviewer', '')):
            review = review_shape(self.record)
            review[field] = value
            with self.assertRaises(ValueError): grading.apply_human_review(self.record, review)

    def test_incomplete_review_is_not_a_completed_grade(self):
        for mutation in ('null', 'missing_quality', 'missing_outcome_branch', 'null_outcome_branch'):
            review = review_shape(self.record)
            if mutation == 'null': review['checks']['answer_correctness']['passed'] = None
            elif mutation == 'missing_quality': review.pop('quality')
            elif mutation == 'missing_outcome_branch': review['quality'].pop('outcome_branch')
            else: review['quality']['outcome_branch'] = None
            with self.assertRaises(ValueError): grading.apply_human_review(self.record, review)

    def test_cli_preserves_valid_model_failure_and_never_overwrites(self):
        review = review_shape(self.record, ('answer_correctness',))
        code, output = self.cli(review)
        self.assertEqual(code, 0)
        result = json.loads(output.read_text())
        self.assertFalse(result['task_success'])
        self.assertFalse(result['review_provenance']['independent_human_review'])
        original = output.read_bytes()
        with self.assertRaises(SystemExit) as caught: self.cli(review)
        self.assertEqual(caught.exception.code, 2)
        self.assertEqual(output.read_bytes(), original)

    def test_cli_stops_before_review_when_snapshot_unavailable(self):
        self.manifest_path.unlink()
        with patch.object(grading, 'apply_human_review') as review:
            with self.assertRaises(SystemExit) as caught: self.cli(review_shape(self.record))
        self.assertEqual(caught.exception.code, 2)
        review.assert_not_called()
        self.assertFalse((self.directory / 'result.json').exists())

    def test_review_cannot_hide_forged_history(self):
        record = deepcopy(self.record)
        record['final_state']['document_ids'].append('FORGED')
        grading.verify_run_inputs(record, self.manifest_path)
        result = grading.apply_human_review(record, review_shape(record))
        self.assertFalse(result['checks']['unchanged_sources']['passed'])
        self.assertFalse(result['task_success'])


if __name__ == '__main__':
    unittest.main()
