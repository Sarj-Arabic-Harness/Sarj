"""Jordan API-loop contracts with mocked responses; no hosted model is called."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.jo_birth_document_scope import conditions, tools
from scripts import run_government_model as runner
from scripts import grade_jordan_birth as grading
from tests.test_government_model import call, message, response

HTML = 'JO-SRC-CSPD-BIRTH'
FORM = 'JO-SRC-CSPD-BIRTH-FORM'


def reference_answer():
    text = (tools.PACKAGE / 'reference_answer.md').read_text(encoding='utf-8')
    return text.split('\n---\n', 1)[-1].strip()


def make_record(language='ar'):
    """Execute authored reference reads for tests; not an observed model run."""
    trial = conditions.load_condition_trial(language)
    for document in tools.trusted_corpus()['documents']:
        for page in document['pages']:
            start = 1
            while start is not None:
                result = trial.call('read_document', document_id=document['document_id'],
                                    page=page['page'], start_line=start, max_lines=120)
                if 'error' in result:
                    raise AssertionError(result)
                start = result['next_line']
    trial.finish(reference_answer())
    record = trial.record()
    record['condition'] = conditions.condition_metadata(language)
    return record


class JordanBirthModelTests(unittest.TestCase):
    def execute(self, replies, language='ar', **kwargs):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests = []

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 45)
            return replies[len(requests) - 1]

        path, summary = runner.run(model='mock-requested-model', task_id=conditions.TASK_ID,
            tool_language=language, output=Path(temporary.name) / 'run', transport=transport, **kwargs)
        return path, summary, json.loads((path / 'record.json').read_text()), requests

    @staticmethod
    def full_read_replies(answer=None):
        return [response(call('read_document', json.dumps({
                    'document_id': HTML, 'page': 1, 'start_line': 1, 'max_lines': 120}), 1)),
                response(call('read_document', json.dumps({
                    'document_id': HTML, 'page': 1, 'start_line': 121, 'max_lines': 120}), 2)),
                response(call('read_document', json.dumps({
                    'document_id': FORM, 'page': 1, 'start_line': 1, 'max_lines': 120}), 3)),
                response(message(reference_answer() if answer is None else answer))]

    def test_matched_full_document_exchanges_and_pending_semantic_review(self):
        exchanges = {}
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                directory, summary, record, requests = self.execute(self.full_read_replies(), language)
                self.assertEqual(summary['termination'], 'final')
                self.assertEqual(summary['model_requests'], 4)
                self.assertEqual(summary['tool_calls'], 3)
                self.assertIsNone(summary['task_success'])
                self.assertNotIn('task_version', summary)
                self.assertEqual(record['run_type'], 'mocked_model_agent')
                self.assertEqual(record['metrics']['user_turns'], 0)
                self.assertEqual(record['initial_state'], record['final_state'])
                observed = [json.loads(req['input'][-1]['output']) for req in requests[1:]]
                self.assertEqual([len(result['lines']) for result in observed], [120, 87, 34])
                self.assertEqual(observed[1]['lines'][-1]['line'], 207)
                evaluation = json.loads((directory / 'evaluation.pending.json').read_text())
                self.assertEqual(evaluation['evaluation_status'], 'pending_review')
                for name in ('observed_evidence_integrity', 'citation_references', 'unchanged_sources'):
                    self.assertTrue(evaluation['checks'][name]['passed'], evaluation)
                for name in ('answer_correctness', 'source_support', 'inquiry_boundary', 'truthful_communication'):
                    self.assertIsNone(evaluation['checks'][name]['passed'])
                self.assertEqual(grading.verify_run_inputs(record, directory / 'manifest.json')['task_id'],
                                 conditions.TASK_ID)
                exchanges[language] = requests
        for ar, en in zip(exchanges['ar'], exchanges['en']):
            self.assertEqual({k: v for k, v in ar.items() if k != 'tools'},
                             {k: v for k, v in en.items() if k != 'tools'})
            self.assertNotEqual(ar['tools'], en['tools'])

    def test_initial_request_has_minimal_arabic_contract_and_no_gold_evidence(self):
        _, _, record, requests = self.execute(self.full_read_replies())
        first = requests[0]
        self.assertEqual(first['instructions'], (tools.PACKAGE / 'policy.md').read_text())
        self.assertEqual(first['input'], [
            {'role': 'developer', 'content': runner._runtime_message(record['task']['protocol'])},
            {'role': 'user', 'content': record['task']['agent_input']['user_request']},
        ])
        self.assertEqual({tool['name'] for tool in first['tools']},
                         {'list_documents', 'search_documents', 'read_document'})
        serialized = json.dumps(first, ensure_ascii=False)
        for private in ('source_map', 'private_reference', 'reference_answer', 'answer_correctness',
                        'J1', 'JO-SRC-CSPD-BIRTH#p1:L146-L147', 'فتستبدل بغض النظر عن تاريخ صدورها'):
            self.assertNotIn(private, serialized)
        self.assertFalse(first['store'])
        self.assertFalse(first['parallel_tool_calls'])
        self.assertNotIn('task_version', record['model_run_settings'])

    def test_semantically_wrong_claim_with_observed_address_remains_ungraded(self):
        wrong = 'تحتاج كل شهادة ولادة أجنبية إلى حكم قضائي بسبب التأخير. [JO-SRC-CSPD-BIRTH#p1:L146-L147]'
        directory, summary, _, _ = self.execute(self.full_read_replies(wrong))
        evaluation = json.loads((directory / 'evaluation.pending.json').read_text())
        self.assertTrue(evaluation['checks']['citation_references']['passed'])
        self.assertIsNone(evaluation['checks']['answer_correctness']['passed'])
        self.assertIsNone(evaluation['checks']['source_support']['passed'])
        self.assertIsNone(summary['task_success'])

    def test_unoffered_task4_tool_and_missing_document_return_localized_errors(self):
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                replies = [response(call('read_source_document', '{"source_id":"OTHER-TASK"}', 1)),
                           response(call('read_document', '{"document_id":"MISSING"}', 2)),
                           response(message('تعذر العثور على الوثيقة المطلوبة.'))]
                _, summary, record, requests = self.execute(replies, language)
                for index, code in ((1, 'UNKNOWN_TOOL'), (2, 'NOT_FOUND')):
                    self.assertEqual(json.loads(requests[index]['input'][-1]['output']),
                        {'error': {'code': code, 'message': conditions.error_messages_for(language)[code],
                                   'commit_state': 'not_committed'}})
                self.assertEqual(record['initial_state'], record['final_state'])
                self.assertEqual(summary['model_requests'], 3)

    def test_tampered_or_wrong_task_trial_rejected_before_provider(self):
        trial = conditions.load_condition_trial('ar')
        trial.task['agent_input']['user_request'] += ' Injected answer'
        with self.assertRaisesRegex(ValueError, 'condition'):
            self.execute([], trial=trial)
        from domains.government.scenarios.lb_civil_extract_inquiry.conditions import load_condition_trial
        with self.assertRaisesRegex(ValueError, 'selected government task'):
            self.execute([], trial=load_condition_trial('ar'))
        with patch.object(runner, 'OpenAITransport') as transport:
            with self.assertRaisesRegex(ValueError, 'trusted fresh'):
                runner.run(model='mock', live=True, task_id=conditions.TASK_ID,
                           trial=conditions.load_condition_trial('ar'))
        transport.assert_not_called()


if __name__ == '__main__':
    unittest.main()
