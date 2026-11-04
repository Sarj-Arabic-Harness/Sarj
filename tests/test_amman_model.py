"""Mocked Task 7 API exchanges preserve real local packet artifacts."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.jo_amman_demolition_preparation import conditions, tools
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export
from tests.test_government_model import call, message, response


class AmmanModelTests(unittest.TestCase):
    def execute(self, language='ar', *, trial=None, early_final=False):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        requests, imported = [], []
        corpus = json.loads((tools.PACKAGE / 'full_sources.json').read_text())
        reads = [{'document_id': doc['document_id'], 'page': page['page'], 'max_lines': 120}
                 for doc in corpus['documents'] for page in doc['pages']]
        guide = (tools.PACKAGE / 'reference_answer.md').read_text().split('\n---\n', 1)[1].strip()
        file_ids = ['amman_demolition_card_pdf', 'amman_demolition_manual_pdf']

        def transport(payload, timeout):
            requests.append(deepcopy(payload))
            self.assertGreater(timeout, 0)
            self.assertLessEqual(timeout, 90)
            self.assertEqual(payload['max_output_tokens'], 8192)
            n = len(requests)
            if early_final:
                return response(message('لم أحفظ حزمة محلية بعد.'))
            if n <= len(reads):
                return response(call('read_document', json.dumps(reads[n - 1]), n))
            if n == len(reads) + 1:
                return response(call('import_source_file', json.dumps({'file_id': file_ids[0]}), n))
            result = json.loads(payload['input'][-1]['output'])
            if n == len(reads) + 2:
                imported.append(result['artifact']['id'])
                return response(call('import_source_file', json.dumps({'file_id': file_ids[1]}), n))
            if n == len(reads) + 3:
                imported.append(result['artifact']['id'])
                return response(call('save_packet', json.dumps({
                    'checklist_text': guide, 'attachment_ids': imported}, ensure_ascii=False), n))
            return response(message('حُفظت الحزمة المرجعية المحلية في ' + result['checklist_path']))

        destination, summary = runner.run(
            model='mock-task7-model', task_id=conditions.TASK_ID, tool_language=language,
            timeout_seconds=90, max_output_tokens=8192,
            output=Path(temporary.name) / 'run', transport=transport, trial=trial)
        return destination, summary, json.loads((destination / 'record.json').read_text()), requests

    def test_paired_contracts_export_exact_PDFs_and_keep_human_scores_pending(self):
        first = {}
        for language in ('ar', 'en'):
            with self.subTest(language=language):
                directory, summary, record, requests = self.execute(language)
                first[language] = requests[0]
                self.assertEqual(summary['termination'], 'final')
                self.assertEqual(summary['evaluation_status'], 'pending_review')
                self.assertIsNone(summary['task_success'])
                evaluation = json.loads((directory / 'evaluation.pending.json').read_text())
                for name in ('observed_evidence_integrity', 'citation_references',
                             'packet_history_integrity', 'actual_file_attachment', 'final_artifact_bound'):
                    self.assertTrue(evaluation['checks'][name]['passed'], name)
                self.assertIsNone(evaluation['checks']['packet_correctness']['passed'])
                for relative, expected in record['artifacts']['sha256'].items():
                    self.assertEqual(hashlib.sha256((directory / 'artifacts' / relative).read_bytes()).hexdigest(), expected)
                pdfs = list((directory / 'artifacts').rglob('*.pdf'))
                expected = {hashlib.sha256((tools.PACKAGE / 'evidence' / name).read_bytes()).hexdigest()
                            for name in ('amman_demolition_card.pdf', 'amman_demolition_manual.pdf')}
                self.assertEqual({hashlib.sha256(path.read_bytes()).hexdigest() for path in pdfs}, expected)
                self.assertEqual(len(pdfs), 2)
                template = json.loads((directory / 'review.template.json').read_text())
                self.assertEqual(template['reviewer'], '')
                self.assertTrue(all(x['passed'] is None for x in template['checks'].values()))
                walkthrough = export(directory).read_text()
                self.assertIn('Actual saved workspace artifacts', walkthrough)
                for relative in record['artifacts']['sha256']:
                    self.assertIn('artifacts/' + relative, walkthrough)
                self.assertNotIn('task_version', summary)
                serialized = json.dumps(requests[0], ensure_ascii=False)
                for private in ('reference_answer', 'source_map', 'packet_correctness', 'A1', '6000 دينار'):
                    self.assertNotIn(private, serialized)
                self.assertIn('12000 حرفاً', requests[0]['input'][0]['content'])
                self.assertEqual({x['name'] for x in requests[0]['tools']}, runner.TASK_BINDINGS[conditions.TASK_ID][1])
                self.assertFalse(requests[0]['store'])
                self.assertFalse(requests[0]['parallel_tool_calls'])
        self.assertEqual({k: v for k, v in first['ar'].items() if k != 'tools'},
                         {k: v for k, v in first['en'].items() if k != 'tools'})
        self.assertNotEqual(first['ar']['tools'], first['en']['tools'])

    def test_missing_packet_is_preserved_as_model_failure_not_infrastructure(self):
        directory, summary, record, _ = self.execute(early_final=True)
        self.assertEqual(summary['termination'], 'final')
        self.assertEqual(summary['evaluation_status'], 'pending_review')
        self.assertEqual(record['artifacts']['sha256'], {})
        evaluated = json.loads((directory / 'evaluation.pending.json').read_text())
        self.assertFalse(evaluated['checks']['actual_file_attachment']['passed'])
        self.assertFalse(evaluated['checks']['final_artifact_bound']['passed'])

    def test_actual_export_failure_is_unscored_and_not_reconstructed(self):
        trial = conditions.load_condition_trial('ar')
        with patch.object(trial.handler, 'export_artifacts', side_effect=FileNotFoundError('lost local output')):
            directory, summary, record, _ = self.execute(trial=trial)
        self.assertEqual(summary['termination'], 'infrastructure_error')
        self.assertEqual(summary['evaluation_status'], 'infrastructure_error')
        self.assertIsNone(summary['task_success'])
        self.assertNotIn('artifacts', record)
        self.assertFalse((directory / 'artifacts').exists())


if __name__ == '__main__':
    unittest.main()
