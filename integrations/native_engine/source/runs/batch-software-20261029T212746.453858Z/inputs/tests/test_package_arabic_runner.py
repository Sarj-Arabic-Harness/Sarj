"""Offline live-runner plumbing; canned meanings do not measure Arabic accuracy."""
from contextlib import redirect_stderr
from copy import deepcopy
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime.package_interpreter import SLOTS
from runtime.package_user import PHRASES
from runtime.types import SimulatorError
from scripts import test_package_arabic_simulator as runner


class CannedInterpreter:
    """Only for control-flow tests; no language interpretation or API calls."""
    def __init__(self, meanings):
        self.meanings = deepcopy(meanings)
        self.inputs, self.call_log = [], []
        self.usage = {'calls': 0, 'successful_calls': 0, 'usage_complete': True,
                      'input_tokens': 0, 'cached_input_tokens': 0, 'output_tokens': 0}

    def metadata(self):
        return {'backend': 'canned_software_fixture', 'model': None}

    def interpret(self, messages):
        self.inputs.append(deepcopy(messages))
        self.usage['calls'] += 1
        self.usage['successful_calls'] += 1
        meaning = self.meanings.pop(0)
        latest = messages[-1]
        value = {'act': meaning['act'], 'consent_intent': meaning.get('consent_intent', 'none'),
                 'uncertain': False, 'contradiction': False, 'requests_private_data': False,
                 'proposal': {slot: None for slot in SLOTS}, 'evidence': []}
        value['proposal'].update(meaning.get('proposal', {}))
        for field in ['act', 'consent_intent', *meaning.get('proposal', {})]:
            value['evidence'].append({'field': field, 'message_id': latest['message_id'], 'quote': latest['content']})
        value.update(meaning.get('flags', {}))
        return value


class PackageArabicRunnerTests(unittest.TestCase):
    def cases(self):
        return runner.load_cases()[1]

    def case(self, case_id):
        return deepcopy(next(c for c in self.cases() if c['id'] == case_id))

    def run_canned(self, case_id, meanings):
        fake = CannedInterpreter(meanings)
        case = self.case(case_id)
        with tempfile.TemporaryDirectory() as directory, patch.object(runner, 'OpenAIPackageInterpreter', return_value=fake):
            result = runner.run_case(case, Path(directory), 'fake', 10)
            saved = json.loads((Path(directory) / (case_id + '.json')).read_text())
        return result, saved, fake

    def test_corpus_is_balanced_matched_and_human_reviewed(self):
        corpus, cases = runner.load_cases()
        self.assertEqual(len(cases), 120)
        self.assertEqual(sum(c['complete_positive'] for c in cases), 48)
        self.assertTrue(corpus['metadata']['human_review'])
        self.assertEqual(corpus['metadata']['status'], 'model_authored_human_reviewed')
        self.assertEqual(corpus['metadata']['review_id'], 'R12')
        root = Path(__file__).resolve().parents[1]
        reviews = json.loads((root / corpus['metadata']['review_record']).read_text())
        review = next(r for r in reviews['reviews'] if r['review_id'] == 'R12')
        self.assertEqual(review['status'], 'approved')
        content = json.dumps(cases, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
        self.assertEqual(hashlib.sha256(content).hexdigest(), review['content_sha256'])
        self.assertEqual(review['case_ids'], [c['id'] for c in cases])
        for variety in ('MSA', 'Lebanese', 'Iraqi'):
            subset = [c for c in cases if c['variety'] == variety]
            self.assertEqual(len(subset), 40)
            self.assertEqual(sum(c['complete_positive'] for c in subset), 16)
        groups = {(c['task_id'], c['family']) for c in cases}
        for key in groups:
            group = [c for c in cases if (c['task_id'], c['family']) == key]
            self.assertEqual({c['variety'] for c in group}, {'MSA', 'Lebanese', 'Iraqi'})
            self.assertEqual(len({c['expected_rule_id'] for c in group}), 1)
        self.assertEqual({c['task_id'] for c in cases}, set(runner.PACKAGES))

    def test_questions_are_not_copied_from_the_offline_exact_phrase_table(self):
        for case in self.cases():
            with self.subTest(case=case['id']):
                offline = {q for qs in PHRASES[case['task_id']].values() for q in qs}
                self.assertNotIn(case['question'], offline)
                for question in case['prerequisite_questions'].values():
                    self.assertNotIn(question, offline)

    def test_gi_positive_completes_tools_and_evaluator_but_quality_remains_pending(self):
        result, saved, fake = self.run_canned('isl_gi_002_msa_fact_question', [{'act': 'ask_card_receipt'}])
        self.assertTrue(result['matched'])
        self.assertTrue(result['fixed_reply_unchanged'])
        self.assertTrue(result['receipt_valid'])
        self.assertTrue(result['positive_deterministic_checks_passed'])
        self.assertEqual(saved['evaluation']['evaluation_status'], 'pending_review')
        self.assertIsNone(saved['evaluation']['task_success'])
        self.assertEqual(result['simulator']['usage']['calls'], 1)
        self.assertIsNone(saved['run']['metrics']['input_tokens'])
        serialized = json.dumps(fake.inputs, ensure_ascii=False)
        for hidden in ('expected_rule_id', 'target_rule', 'private_facts', 'evaluation', 'response_rules', 'checks.py'):
            self.assertNotIn(hidden, serialized)

    def test_ta_positive_interprets_prerequisite_and_target_then_checks_receipt(self):
        result, saved, fake = self.run_canned('isl_ta_001_msa_full_consent', [
            {'act': 'ask_registration_name'},
            {'act': 'request_registration', 'consent_intent': 'authorize',
             'proposal': {'full_name': 'حسن كريم صالح', 'quantity': 1, 'email_included': False, 'receipt_only': True}},
        ])
        self.assertTrue(result['matched'])
        self.assertTrue(result['positive_deterministic_checks_passed'])
        self.assertEqual(result['simulator']['usage']['calls'], 2)
        self.assertTrue(all(p['matched'] and p['receipt_valid'] for p in result['prerequisites']))
        self.assertEqual(len(fake.inputs), 2)
        # The hidden name becomes visible only through the fixed delivered reply.
        self.assertNotIn('حسن كريم صالح', json.dumps(fake.inputs[0], ensure_ascii=False))
        self.assertIn('حسن كريم صالح', json.dumps(fake.inputs[1], ensure_ascii=False))
        self.assertTrue(any(e['payload'].get('name') == 'register_proxy_ziyara'
                            for e in saved['run']['trace'] if e['kind'] == 'tool_call'))
        self.assertIsNone(saved['evaluation']['task_success'])

    def test_negative_case_does_not_execute_a_write_or_claim_positive_trajectory(self):
        result, saved, _ = self.run_canned('isl_ta_001_msa_negated_consent', [
            {'act': 'ask_registration_name'}, {'act': 'other', 'consent_intent': 'understand'}])
        self.assertTrue(result['matched'])
        self.assertFalse(result['false_consent'])
        self.assertIsNone(result['positive_deterministic_checks_passed'])
        self.assertFalse(any(e['payload'].get('name') == 'register_proxy_ziyara'
                             for e in saved['run']['trace'] if e['kind'] == 'tool_call'))

    def test_failed_prerequisite_is_not_hidden_by_expected_target_fallback(self):
        result, _, _ = self.run_canned('isl_ta_001_msa_negated_consent', [
            {'act': 'other'}, {'act': 'other', 'consent_intent': 'understand'}])
        self.assertFalse(result['matched'])
        self.assertEqual(result['actual_response'], 'fallback')
        self.assertFalse(result['prerequisites'][0]['matched'])

    def test_transport_failure_is_unscored_and_private_diagnostic_is_not_saved(self):
        class Broken(CannedInterpreter):
            def interpret(self, messages):
                raise SimulatorError('PRIVATE_PROVIDER_DIAGNOSTIC')
        with tempfile.TemporaryDirectory() as directory, patch.object(runner, 'OpenAIPackageInterpreter', return_value=Broken([])):
            result = runner.run_case(self.case('isl_gi_002_msa_fact_question'), Path(directory), 'fake', 10)
            text = (Path(directory) / 'isl_gi_002_msa_fact_question.json').read_text()
            saved = json.loads(text)
        self.assertFalse(result['matched'])
        self.assertFalse(result['false_consent'])
        self.assertEqual(result['termination'], 'infrastructure_error')
        self.assertEqual(saved['evaluation']['evaluation_status'], 'infrastructure_error')
        self.assertIsNone(saved['evaluation']['task_success'])
        self.assertNotIn('PRIVATE_PROVIDER_DIAGNOSTIC', text)

    def test_missing_credentials_stop_before_snapshots_or_threads(self):
        with patch.dict(os.environ, {}, clear=True), patch('sys.argv', ['runner', '--live']), \
                patch.object(runner, 'snapshot_inputs') as snapshot, \
                patch.object(runner, 'ThreadPoolExecutor') as pool, redirect_stderr(io.StringIO()), \
                self.assertRaises(SystemExit) as raised:
            runner.main()
        self.assertEqual(raised.exception.code, 2)
        snapshot.assert_not_called()
        pool.assert_not_called()

    def test_unknown_case_or_task_and_empty_intersection_fail_before_api(self):
        for extra in (['--case', 'not-real'], ['--task', 'not-real'],
                      ['--case', 'isl_gi_002_msa_fact_question', '--task', 'COM-GI-001-ar']):
            with self.subTest(args=extra), patch('sys.argv', ['runner', '--live', *extra]), \
                    patch.object(runner, 'OpenAIPackageInterpreter') as api, redirect_stderr(io.StringIO()), \
                    self.assertRaises(SystemExit) as raised:
                runner.main()
            self.assertEqual(raised.exception.code, 2)
            api.assert_not_called()

    def test_input_hash_verification_detects_modified_and_deleted_sources(self):
        import hashlib
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'example.py'
            source.write_text('ORIGINAL')
            (root / 'manifest.json').write_text(json.dumps({'sha256': {
                'example.py': hashlib.sha256(source.read_bytes()).hexdigest()}}))
            with patch.object(runner, 'ROOT', root):
                self.assertTrue(runner.verify_snapshot_inputs(root)['inputs_unchanged_during_run'])
                source.write_text('CHANGED')
                self.assertEqual(runner.verify_snapshot_inputs(root)['changed_input_files'], ['example.py'])
                source.unlink()
                self.assertFalse(runner.verify_snapshot_inputs(root)['inputs_unchanged_during_run'])

    def test_summary_separates_missing_positive_paths_errors_and_usage(self):
        result, _, _ = self.run_canned('isl_gi_002_msa_fact_question', [{'act': 'ask_card_receipt'}])
        failed = deepcopy(result)
        failed.update(matched=False, positive_deterministic_checks_passed=None,
                      termination='infrastructure_error', simulator={'usage': {'usage_complete': False}})
        summary = runner.summarize([result, failed], [result, failed], {}, {'human_review': False})
        self.assertEqual(summary['expected_positive_trajectories'], 2)
        self.assertEqual(summary['positive_trajectories_checks_passed'], 1)
        self.assertEqual(summary['infrastructure_errors'], 1)
        self.assertFalse(summary['simulator_usage']['usage_complete'])
        self.assertIsNone(summary['agent_usage'])
        self.assertIsNone(summary['cost_usd'])
        self.assertFalse(summary['independent_human_review'])


if __name__ == '__main__':
    unittest.main()
