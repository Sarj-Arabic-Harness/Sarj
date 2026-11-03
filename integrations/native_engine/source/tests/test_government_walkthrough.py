"""The walkthrough reports retained exchanges, never reconstructed task outputs."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.export_government_walkthrough import EvidenceError, export


class GovernmentWalkthroughTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'api_calls').mkdir()
        self.write('settings.json', {'requested_model': 'mock-model'})
        self.write('record.json', {'task': {'task_id': 'GOV-TA-EG-001-ar', 'task_version': '1.0',
                   'reference_solutions': ['PRIVATE-GOLD']}, 'condition': {'id': 'tools-ar'},
                   'run_type': 'mocked_model_agent', 'termination': 'final',
                   'metrics': {'total_tokens': 23}, 'input_files_unchanged_during_run': True,
                   'final_state': {'private': 'PRIVATE-STATE'}})
        self.write('attempts.json', [{'number': 1, 'status': 'processed'}, {'number': 2, 'status': 'processed'}])
        self.call = {'type': 'function_call', 'call_id': 'call1', 'name': 'save_guide', 'arguments': '{"title":"دليل"}'}
        self.opaque = {'type': 'reasoning', 'encrypted_content': 'DO-NOT-PRINT-ENCRYPTED'}
        self.request1 = {'model': 'mock-model', 'instructions': 'تعليمات عامة',
                         'tools': [{'type': 'function', 'name': 'save_guide', 'description': 'احفظ'}],
                         'input': [{'role': 'developer', 'content': 'حدود التنفيذ'}, {'role': 'user', 'content': 'الطلب الأول'}],
                         'store': False}
        self.result = {'type': 'function_call_output', 'call_id': 'call1', 'output': '{"revision":1}'}
        self.update = {'role': 'user', 'content': 'التصحيح اللاحق: ورقية'}
        self.request2 = deepcopy(self.request1)
        self.request2['input'] += [self.opaque, self.call, self.result, self.update]
        self.write('api_calls/001.request.json', self.request1)
        self.write('api_calls/001.response.json', {'status': 'completed', 'model': 'mock-model',
                                                  'output': [self.opaque, self.call], 'usage': {'total_tokens': 10}})
        self.write('api_calls/002.request.json', self.request2)
        self.write('api_calls/002.response.json', {'status': 'completed', 'model': 'mock-model',
                  'output': [{'type': 'message', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': 'تم الحفظ'}]}]})

    def write(self, relative, value):
        (self.root / relative).write_text(json.dumps(value, ensure_ascii=False))

    def test_exact_ordered_results_update_and_output_without_private_material(self):
        text = export(self.root).read_text()
        self.assertIn('GOV-TA-EG-001-ar', text)
        self.assertIn('تم الحفظ', text)
        self.assertIn('Task revision: `1.0`.', text)
        self.assertIn('001.request.json', text)
        self.assertIn('002.response.json', text)
        call2 = text.split('## API call 2')[1]
        self.assertLess(call2.index('{"revision":1}'), call2.index('التصحيح اللاحق: ورقية'))
        self.assertNotIn('التصحيح اللاحق', text.split('## API call 2')[0])
        self.assertEqual(text.count('### Exact offered tool definitions'), 1)
        for forbidden in ('PRIVATE-GOLD', 'PRIVATE-STATE', 'DO-NOT-PRINT-ENCRYPTED'):
            self.assertNotIn(forbidden, text)

    def test_full_document_window_and_model_chosen_citation_are_reported_verbatim(self):
        self.write('record.json', {'task': {'task_id': 'GOV-GI-LB-001-ar'},
                                  'run_type': 'mocked_model_agent', 'termination': 'final'})
        self.request1['tools'] = [{'type': 'function', 'name': 'read_document',
                                  'description': 'اقرأ نطاق أسطر تختاره من الوثيقة.'}]
        selected_call = {'type': 'function_call', 'call_id': 'call1', 'name': 'read_document',
                         'arguments': '{"document_id":"DOC","page":2,"start_line":12,"max_lines":1}'}
        window = {'document': {'document_id': 'DOC'}, 'page': 2, 'start_line': 12, 'end_line': 12,
                  'lines': [{'line': 12, 'text': 'نص اختاره النموذج للقراءة'}]}
        returned = {'type': 'function_call_output', 'call_id': 'call1',
                    'output': json.dumps(window, ensure_ascii=False)}
        self.request2 = deepcopy(self.request1)
        self.request2['input'] += [selected_call, returned]
        self.write('api_calls/001.request.json', self.request1)
        self.write('api_calls/001.response.json', {'status': 'completed', 'output': [selected_call]})
        self.write('api_calls/002.request.json', self.request2)
        answer = 'استشهد النموذج بهذا السطر [DOC#p2:L12-L12].'
        self.write('api_calls/002.response.json', {'status': 'completed', 'output': [
            {'type': 'message', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': answer}]}]})
        text = export(self.root).read_text()
        self.assertIn('GOV-GI-LB-001-ar', text)
        self.assertNotIn('Task revision:', text)
        self.assertIn(json.dumps(selected_call, ensure_ascii=False, indent=2), text)
        self.assertIn(returned['output'], text)
        self.assertIn(answer, text)

    def test_rewritten_prior_user_message_is_rejected(self):
        self.request2['input'][1]['content'] = 'REWRITTEN'
        self.write('api_calls/002.request.json', self.request2)
        with self.assertRaisesRegex(EvidenceError, 'rewrites'):
            export(self.root)
        self.assertFalse((self.root / 'api_walkthrough.md').exists())

    def test_missing_received_response_is_not_reconstructed(self):
        (self.root / 'api_calls/002.response.json').unlink()
        with self.assertRaisesRegex(EvidenceError, 'missing its retained response'):
            export(self.root)

    def test_sanitized_infrastructure_failure_without_response_is_reported(self):
        (self.root / 'api_calls/002.response.json').unlink()
        self.write('attempts.json', [{'number': 1, 'status': 'processed'},
                   {'number': 2, 'status': 'infrastructure_error', 'error': {'category': 'http_error', 'http_status': 503}}])
        text = export(self.root).read_text()
        self.assertIn('No model output can be reconstructed', text)
        self.assertIn('http_error', text)
        self.assertNotIn('تم الحفظ', text)

    def test_history_cannot_replace_prior_provider_output(self):
        self.request2['input'][3]['name'] = 'forged_tool'
        self.write('api_calls/002.request.json', self.request2)
        with self.assertRaisesRegex(EvidenceError, 'preceding provider output'):
            export(self.root)

    def test_missing_numbered_request_is_rejected(self):
        (self.root / 'api_calls/001.request.json').unlink()
        with self.assertRaisesRegex(EvidenceError, 'contiguous'):
            export(self.root)

    def test_markup_inside_exact_messages_cannot_escape_fence(self):
        self.request1['instructions'] = '```\n# source-looking heading\n```'
        self.write('api_calls/001.request.json', self.request1)
        text = export(self.root).read_text()
        self.assertIn('````text\n```\n# source-looking heading\n```\n````', text)


if __name__ == '__main__':
    unittest.main()
