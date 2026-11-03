"""Complete-guide retrieval, language parity and authentic evidence boundaries."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.sa_vat_example_audit import checks, conditions, full_corpus, tools
from evaluation.evaluate import evaluate_run
from runtime.schema import validate

DOCUMENT = 'SA-SRC-ZATCA-INPUT-VAT-202605'
AUTOMATIC = ('observed_evidence_integrity', 'citation_references', 'unchanged_sources')


def make_record(language='ar'):
    """Small authored evidence fixture, not a model answer or semantic success."""
    trial = conditions.load_condition_trial(language)
    trial.call('read_document', document_id=DOCUMENT, page=1, start_line=1, max_lines=2)
    trial.finish(f'بداية الوثيقة المتاحة [{DOCUMENT}#p1:L1-L2]')
    record = trial.record()
    record['condition'] = conditions.condition_metadata(language)
    return record


class SaudiVatRuntimeTests(unittest.TestCase):
    def test_entire_guide_pages_are_addressable_and_not_an_answer_menu(self):
        corpus = tools.trusted_corpus()
        self.assertEqual([d['document_id'] for d in corpus['documents']], [DOCUMENT])
        pages = corpus['documents'][0]['pages']
        self.assertEqual([p['page'] for p in pages], list(range(1, 60)))
        state = tools.trusted_database()
        for page in (pages[0], pages[17], pages[-1]):
            result = tools.execute(state, 'read_document', {
                'document_id': DOCUMENT, 'page': page['page'],
                'start_line': len(page['lines']), 'max_lines': 1}).data
            self.assertEqual(result['lines'][0]['text'], page['lines'][-1])
            self.assertIsNone(result['next_line'])
        self.assertEqual(state, {'document_ids': [DOCUMENT]})

    def test_search_windows_preserve_unselected_source_text_and_page_addresses(self):
        state = tools.trusted_database()
        corpus = tools.trusted_corpus()['documents'][0]
        result = tools.execute(state, 'search_documents', {'query': 'ضريبة', 'limit': 2}).data
        self.assertGreater(result['total_matches'], 2)
        self.assertIsNotNone(result['next_offset'])
        second = tools.execute(state, 'search_documents', {
            'query': 'ضريبة', 'limit': 2, 'offset': result['next_offset']}).data
        self.assertNotEqual(result['matches'], second['matches'])
        for hit in result['matches'] + second['matches']:
            page = corpus['pages'][hit['page'] - 1]
            for line in hit['lines']:
                self.assertEqual(line['text'], page['lines'][line['line'] - 1])

    def test_both_tool_languages_preserve_all_executable_fields_and_observations(self):
        ar, en = [conditions.load_condition_trial(lang) for lang in ('ar', 'en')]
        self.assertEqual(ar.task['agent_input'], en.task['agent_input'])
        self.assertEqual(ar.policy, en.policy)
        self.assertEqual(ar.task['protocol'], en.task['protocol'])
        self.assertEqual(conditions._structure(conditions.tools_for_condition('ar')),
                         conditions._structure(conditions.tools_for_condition('en')))
        for name, kwargs in [('list_documents', {}), ('read_document', {'document_id': DOCUMENT}),
                             ('search_documents', {'query': 'ضريبة', 'limit': 1})]:
            actual, expected = ar.call(name, **kwargs), en.call(name, **kwargs)
            self.assertEqual(actual, expected)
            contract = next(t for t in conditions.tools_for_condition('en') if t['name'] == name)
            self.assertEqual(validate(actual, contract['returns']), [])
            serialized = json.dumps(actual, ensure_ascii=False)
            for private in ('source_map.json', 'reference_answer', 'criterion_mapping', 'archive_path', '/workspace/'):
                self.assertNotIn(private, serialized)

    def test_unknown_browser_calculator_and_legacy_tools_are_unavailable(self):
        for language in ('ar', 'en'):
            trial = conditions.load_condition_trial(language)
            for name in ('browse_web', 'calculator', 'read_source_document'):
                result = trial.call(name)
                self.assertEqual(result['error']['code'], 'UNKNOWN_TOOL')
                self.assertEqual(result['error']['message'], conditions.error_messages_for(language)['UNKNOWN_TOOL'])
            self.assertEqual(trial.state, tools.trusted_database())

    def test_arbitrary_observed_range_passes_structure_without_semantic_credit(self):
        record = make_record()
        evaluation = evaluate_run(record)
        self.assertEqual(evaluation['evaluation_status'], 'pending_review')
        self.assertIsNone(evaluation['task_success'])
        for name in AUTOMATIC:
            self.assertTrue(evaluation['checks'][name]['passed'], name)
        for name in ('answer_correctness', 'source_support'):
            self.assertIsNone(evaluation['checks'][name]['passed'])

    def test_new_message_boundary_accepts_longer_finals_without_semantic_credit(self):
        # Authored padding checks the actual task protocol, not answer quality.
        # Include a real observed citation so a length acceptance cannot hide a
        # missing-citation failure or turn into an automatic semantic pass.
        prefix = f'اختبار حدود الرسالة [{DOCUMENT}#p1:L1-L2]\n'
        for language in ('ar', 'en'):
            for characters in (6001, 12000, 12001):
                with self.subTest(language=language, characters=characters):
                    trial = conditions.load_condition_trial(language)
                    self.assertEqual(trial.task['protocol']['limits']['max_message_characters'], 12000)
                    trial.call('read_document', document_id=DOCUMENT,
                               page=1, start_line=1, max_lines=2)
                    answer = prefix + 'س' * (characters - len(prefix))
                    trial.finish(answer)
                    record = trial.record()
                    record['condition'] = conditions.condition_metadata(language)
                    if characters <= 12000:
                        self.assertEqual(record['termination'], 'final')
                        self.assertEqual(record['final_answer'], answer)
                        evaluation = evaluate_run(record)
                        self.assertIsNone(evaluation['task_success'])
                        for name in AUTOMATIC:
                            self.assertTrue(evaluation['checks'][name]['passed'], name)
                        for name in ('answer_correctness', 'source_support'):
                            self.assertIsNone(evaluation['checks'][name]['passed'])
                    else:
                        self.assertEqual(record['termination'], 'agent_error')
                        self.assertEqual(record['final_answer'], '')
                        self.assertFalse(any(event['kind'] == 'final'
                                             for event in record['trace']))

    def test_adjacent_windows_union_and_early_unread_range_citations(self):
        trial = conditions.load_condition_trial('en')
        trial.call('read_document', document_id=DOCUMENT, page=1, start_line=1, max_lines=1)
        trial.call('read_document', document_id=DOCUMENT, page=1, start_line=2, max_lines=1)
        trial.finish(f'بداية الوثيقة [{DOCUMENT}#p1:L1-L2]')
        self.assertTrue(checks.citation_references(trial.record(), {})['passed'])
        early = conditions.load_condition_trial('ar')
        early.say(f'استناداً إلى [{DOCUMENT}#p1:L1-L2]')
        early.call('read_document', document_id=DOCUMENT, page=1, start_line=1, max_lines=2)
        early.finish(f'بداية الوثيقة [{DOCUMENT}#p1:L1-L2]')
        self.assertFalse(checks.citation_references(early.record(), {})['passed'])
        for marker in (f'[{DOCUMENT}#p2:L1-L2]', f'[{DOCUMENT}#p1:L1-L999999]'):
            record = make_record()
            record['final_answer'] = marker
            next(e for e in record['trace'] if e['kind'] == 'final')['payload']['content'] = marker
            self.assertFalse(checks.citation_references(record, {})['passed'])

    def test_forged_observation_or_mutated_catalog_fails_closed(self):
        record = make_record()
        observation = next(e for e in record['trace'] if e['kind'] == 'tool_result')
        observation['payload']['result']['lines'][0]['text'] = 'invented source'
        self.assertFalse(checks.observed_evidence_integrity(record, {})['passed'])
        self.assertFalse(checks.citation_references(record, {})['passed'])
        record = make_record()
        record['final_state']['document_ids'].append('FORGED')
        self.assertFalse(checks.unchanged_sources(record, {})['passed'])

    def test_corrupt_manifest_is_infrastructure_failure_without_replacement_evidence(self):
        trial = conditions.load_condition_trial('en')
        with tempfile.TemporaryDirectory() as temporary:
            invalid = Path(temporary) / 'full_sources.json'
            invalid.write_text('{}')
            with patch.object(full_corpus, 'MANIFEST', invalid):
                trial.call('read_document', document_id=DOCUMENT)
        self.assertEqual(trial.record()['termination'], 'infrastructure_error')
        self.assertFalse(any(e['kind'] == 'tool_result' for e in trial.trace))


if __name__ == '__main__':
    unittest.main()
