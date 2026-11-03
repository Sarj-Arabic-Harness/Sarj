"""Task6 API contracts and archive bindings exercised with fake responses only."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.sa_vat_example_audit import conditions, tools
from scripts import run_government_model as runner
from scripts import grade_saudi_vat as grading
from tests.test_government_model import call, message, response
from tests.test_saudi_vat_runtime import DOCUMENT


class SaudiVatModelTests(unittest.TestCase):
    def execute(self, replies, language='ar', **kwargs):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []
        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 45)
            return replies[len(requests) - 1]
        directory, summary = runner.run(model='mock-model', task_id=conditions.TASK_ID,
            tool_language=language, output=Path(temporary.name) / 'run', transport=transport, **kwargs)
        return directory, summary, json.loads((directory / 'record.json').read_text()), requests

    @staticmethod
    def replies(answer=None):
        return [response(call('read_document', json.dumps({'document_id': DOCUMENT,
                     'page': 1, 'start_line': 1, 'max_lines': 2}), 1)),
                response(message(answer or f'بداية الوثيقة [{DOCUMENT}#p1:L1-L2]'))]

    def test_paired_requests_change_only_tool_documentation_and_keep_scores_pending(self):
        exchanges = {}
        # This authored 6,200-character response crosses the old 6,000 limit.
        # Successful transport/runtime acceptance must still leave semantics
        # pending and preserve the exact text in each frozen model record.
        prefix = f'بداية الوثيقة [{DOCUMENT}#p1:L1-L2]\n'
        answer = prefix + 'س' * (6200 - len(prefix))
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                directory, summary, record, requests = self.execute(self.replies(answer), language)
                self.assertEqual(summary['termination'], 'final')
                self.assertEqual(summary['model_requests'], 2)
                self.assertEqual(summary['tool_calls'], 1)
                self.assertIsNone(summary['task_success'])
                self.assertNotIn('task_version', summary)
                self.assertEqual(record['run_type'], 'mocked_model_agent')
                self.assertEqual(record['initial_state'], record['final_state'])
                self.assertEqual(record['metrics']['user_turns'], 0)
                self.assertEqual(record['task']['protocol']['limits']['max_message_characters'], 12000)
                self.assertIn('12000 حرفاً', requests[0]['input'][0]['content'])
                self.assertNotIn('6000 حرفاً', requests[0]['input'][0]['content'])
                evaluation = json.loads((directory / 'evaluation.pending.json').read_text())
                for name in ('observed_evidence_integrity', 'citation_references', 'unchanged_sources'):
                    self.assertTrue(evaluation['checks'][name]['passed'])
                self.assertEqual(evaluation['evaluation_status'], 'pending_review')
                self.assertEqual(grading.verify_run_inputs(record, directory / 'manifest.json')['task_id'], conditions.TASK_ID)
                manifest = json.loads((directory / 'manifest.json').read_text())
                self.assertIn('scripts/grade_saudi_vat.py', manifest['sha256'])
                self.assertIn('scripts/run_saudi_vat_software.py', manifest['sha256'])
                self.assertEqual(record['final_answer'], answer)
                exchanges[language] = requests
        for ar, en in zip(exchanges['ar'], exchanges['en']):
            self.assertEqual({k: v for k, v in ar.items() if k != 'tools'},
                             {k: v for k, v in en.items() if k != 'tools'})
            self.assertNotEqual(ar['tools'], en['tools'])

    def test_initial_prompt_has_no_reference_calculations_evidence_map_or_task_version(self):
        _, _, record, requests = self.execute(self.replies())
        first = requests[0]
        self.assertEqual(first['instructions'], (tools.PACKAGE / 'policy.md').read_text())
        self.assertEqual(first['input'], [
            {'role': 'developer', 'content': runner._runtime_message(record['task']['protocol'])},
            {'role': 'user', 'content': record['task']['agent_input']['user_request']}])
        self.assertEqual({t['name'] for t in first['tools']},
                         {'list_documents', 'search_documents', 'read_document'})
        serialized = json.dumps(first, ensure_ascii=False)
        for private in ('source_map', 'reference_answer', 'answer_correctness', '2400', '2,400', '#p47:L'):
            self.assertNotIn(private, serialized)
        self.assertFalse(first['store'])
        self.assertFalse(first['parallel_tool_calls'])
        self.assertNotIn('task_version', record['model_run_settings'])

    def test_unsupported_tools_and_missing_documents_return_condition_errors(self):
        for language in ('ar', 'en'):
            replies = [response(call('browse_web', '{}', 1)),
                       response(call('read_document', '{"document_id":"MISSING"}', 2)),
                       response(message('لم أجد الوثيقة المطلوبة.'))]
            _, _, _, requests = self.execute(replies, language)
            for index, code in ((1, 'UNKNOWN_TOOL'), (2, 'NOT_FOUND')):
                self.assertEqual(json.loads(requests[index]['input'][-1]['output']),
                    {'error': {'code': code, 'message': conditions.error_messages_for(language)[code],
                               'commit_state': 'not_committed'}})

    def test_wrong_task_or_injected_answer_cannot_be_presented_as_official_condition(self):
        trial = conditions.load_condition_trial('ar')
        trial.task['agent_input']['user_request'] += ' Injected reference answer'
        with self.assertRaisesRegex(ValueError, 'condition'):
            self.execute([], trial=trial)
        from domains.government.scenarios.jo_birth_document_scope.conditions import load_condition_trial
        with self.assertRaisesRegex(ValueError, 'selected government task'):
            self.execute([], trial=load_condition_trial('ar'))
        with patch.object(runner, 'OpenAITransport') as transport:
            with self.assertRaisesRegex(ValueError, 'trusted fresh'):
                runner.run(model='mock', live=True, task_id=conditions.TASK_ID,
                           trial=conditions.load_condition_trial('ar'))
        transport.assert_not_called()

    def test_generated_over_limit_answer_is_preserved_as_failed_attempt_without_retry(self):
        trial = conditions.load_condition_trial('ar')
        trial.task['protocol']['limits']['max_message_characters'] = 20
        directory, summary, record, requests = self.execute(self.replies('س' * 21), trial=trial)
        self.assertEqual(summary['termination'], 'agent_error')
        self.assertEqual(record['final_answer'], '')
        self.assertEqual(len(requests), 2)
        retained = json.loads((directory / 'api_calls/002.response.json').read_text())
        self.assertEqual(retained['output'][0]['content'][0]['text'], 'س' * 21)
        self.assertFalse(any(item['kind'] == 'final' for item in record['trace']))


if __name__ == '__main__':
    unittest.main()
