"""Real-source integrity, arbitrary evidence discovery and scoped review boundaries."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.jo_birth_document_scope import checks, conditions, full_corpus, tools
from evaluation.evaluate import evaluate_run
from runtime.schema import validate
from runtime.types import ToolError

HTML = 'JO-SRC-CSPD-BIRTH'
PDF = 'JO-SRC-CSPD-BIRTH-FORM'
AUTOMATIC = ('observed_evidence_integrity', 'citation_references', 'unchanged_sources')


def reference_record(language='en'):
    trial = conditions.load_condition_trial(language)
    for document in tools.trusted_corpus()['documents']:
        for page in document['pages']:
            for start in range(1, len(page['lines']) + 1, 120):
                trial.call('read_document', document_id=document['document_id'], page=page['page'],
                           start_line=start, max_lines=120)
    answer = (tools.PACKAGE / 'reference_answer.md').read_text().split('\n---\n', 1)[1].strip()
    trial.finish(answer)
    return trial.record()


class JordanSourceTests(unittest.TestCase):
    def test_complete_runtime_text_matches_design_without_dependency_on_it(self):
        corpus = tools.trusted_corpus()
        design = json.loads((conditions.ROOT / 'docs/government/jo_birth_document_scope/full_sources.json').read_text())
        self.assertEqual([doc['document_id'] for doc in corpus['documents']], [HTML, PDF])
        self.assertEqual([len(doc['pages'][0]['lines']) for doc in corpus['documents']], [207, 34])
        for actual, expected in zip(corpus['documents'], design['documents']):
            self.assertEqual(actual['pages'][0]['lines'], expected['pages'][0]['lines'])
            self.assertEqual(actual['original']['sha256'], expected['original']['sha256'])
            self.assertTrue(actual['original']['path'].startswith('domains/government/'))
        self.assertEqual(corpus['documents'][0]['pages'][0]['coverage']['body_text_nodes_covered'], 178)
        self.assertEqual(corpus['documents'][0]['pages'][0]['coverage']['tables'], 1)

    def test_missing_page_and_changed_line_or_metadata_fail_closed(self):
        source = json.loads(full_corpus.MANIFEST.read_text())
        variants = []
        changed = deepcopy(source); changed['documents'][0]['pages'][0]['lines'][0] = 'invented'; variants.append(changed)
        changed = deepcopy(source); changed['documents'][1]['pages'] = []; variants.append(changed)
        changed = deepcopy(source); changed['documents'][0]['effective_from'] = '2026-10-25'; variants.append(changed)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'full_sources.json'
            for changed in variants:
                path.write_text(json.dumps(changed, ensure_ascii=False))
                with self.subTest(changed=changed['documents'][0]['effective_from']), patch.object(full_corpus, 'MANIFEST', path):
                    with self.assertRaisesRegex(RuntimeError, 'integrity failure'):
                        tools.trusted_corpus()

    def test_modified_transcript_or_missing_original_cannot_be_generated(self):
        with tempfile.TemporaryDirectory() as tmp:
            transcript = Path(tmp) / 'transcript.txt'; transcript.write_text('invented')
            with patch.object(full_corpus, 'TRANSCRIPT', transcript), self.assertRaises(RuntimeError):
                tools.trusted_corpus()
            with patch.object(full_corpus, 'HERE', Path(tmp)), self.assertRaises(RuntimeError):
                tools.trusted_corpus()

    def test_read_and_search_expose_no_private_map_paths_or_answer(self):
        state = tools.trusted_database()
        schemas = {item['name']: item for item in conditions.tools_for_condition('en')}
        for name, arguments in [('list_documents', {}), ('search_documents', {'query': 'شهادة'}),
                                ('read_document', {'document_id': PDF})]:
            result = tools.execute(state, name, arguments)
            self.assertFalse(result.committed)
            self.assertEqual(validate(result.data, schemas[name]['returns']), [])
            text = json.dumps(result.data, ensure_ascii=False)
            for private in ('purpose_private', 'criterion_mapping', 'source_map.json', 'J1', 'archive_path', '/workspace/'):
                self.assertNotIn(private, text)
        self.assertEqual(state, tools.trusted_database())

    def test_search_pagination_and_normalization_preserve_original_lines(self):
        state = tools.trusted_database()
        seen, offset = [], 0
        while True:
            result = tools.execute(state, 'search_documents', {'query': 'الولادة', 'offset': offset, 'limit': 2}).data
            seen.extend(result['matches'])
            if result['next_offset'] is None:
                break
            self.assertGreater(result['next_offset'], offset)
            offset = result['next_offset']
        self.assertEqual(len(seen), result['total_matches'])
        self.assertGreater(len(seen), 2)
        order = [(hit['document']['document_id'], hit['page'], hit['start_line']) for hit in seen]
        self.assertEqual(order, sorted(order, key=lambda v: ([HTML, PDF].index(v[0]), *v[1:])))
        corpus = {doc['document_id']: doc for doc in tools.trusted_corpus()['documents']}
        for hit in seen:
            for line in hit['lines']:
                self.assertEqual(line['text'], corpus[hit['document']['document_id']]['pages'][0]['lines'][line['line'] - 1])
        self.assertEqual(tools.query_terms('إِبْـلاغ ۱۲٣ إبلاغ'), ['ابلاغ', '123'])

    def test_navigation_and_any_form_field_are_accessible(self):
        state = tools.trusted_database()
        for doc, start in [(HTML, 1), (HTML, 200), (PDF, 34)]:
            result = tools.execute(state, 'read_document', {'document_id': doc, 'start_line': start, 'max_lines': 1}).data
            self.assertEqual(result['lines'][0]['line'], start)
        with self.assertRaises(ToolError):
            tools.execute(state, 'read_document', {'document_id': HTML, 'start_line': 208})

    def test_source_and_state_are_fresh_and_protected(self):
        one, two = tools.trusted_corpus(), tools.trusted_corpus()
        one['documents'][0]['pages'][0]['lines'][0] = 'mutated local object'
        self.assertNotEqual(one, two)
        with self.assertRaises(RuntimeError):
            tools.execute({'document_ids': [HTML]}, 'list_documents', {})


class JordanEpisodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = reference_record()

    def assert_automatic(self, record, value=True):
        result = evaluate_run(record)
        for name in AUTOMATIC:
            self.assertIs(result['checks'][name]['passed'], value, (name, result))
        return result

    def test_reference_observations_pass_integrity_without_human_grades(self):
        result = self.assert_automatic(deepcopy(self.reference))
        self.assertEqual(result['evaluation_status'], 'pending_review')
        self.assertIsNone(result['task_success'])
        self.assertIsNone(result['axes']['quality'])
        self.assertIsNone(result['checks']['answer_correctness']['passed'])

    def test_language_conditions_preserve_request_evidence_and_execution(self):
        ar, en = [conditions.load_condition_trial(lang) for lang in ('ar', 'en')]
        self.assertEqual(ar.policy, en.policy)
        self.assertEqual(ar.task['agent_input'], en.task['agent_input'])
        self.assertEqual(ar.task['protocol'], en.task['protocol'])
        for name, kwargs in [('list_documents', {}), ('read_document', {'document_id': PDF}),
                             ('search_documents', {'query': 'شهادة'})]:
            self.assertEqual(ar.call(name, **kwargs), en.call(name, **kwargs))
        ar.state['test-isolation'] = True
        self.assertNotIn('test-isolation', en.state)

    def test_all_ordinary_errors_localized_without_hidden_diagnostic(self):
        for lang in ('ar', 'en'):
            trial = conditions.load_condition_trial(lang)
            for name, args, code in [('read_document', {'document_id': 'missing'}, 'NOT_FOUND'),
                                     ('search_documents', {'query': '---'}, 'INVALID_ARGUMENTS'),
                                     ('unoffered_browser', {}, 'UNKNOWN_TOOL')]:
                result = trial.step({'type': 'tool_call', 'name': name, 'arguments': args})
                self.assertEqual(result['error']['code'], code)
                self.assertEqual(result['error']['message'], conditions.error_messages_for(lang)[code])
            self.assertNotIn('native_message', json.dumps(trial.public_view()))
            trial.call('read_document', document_id=HTML, start_line=1, max_lines=1)
            trial.finish(f'عنوان موثق [{HTML}#p1:L1-L1]')
            self.assert_automatic(trial.record())

    def test_generic_navigation_citation_is_allowed_but_not_semantically_graded(self):
        trial = conditions.load_condition_trial('en')
        trial.call('read_document', document_id=HTML, start_line=1, max_lines=2)
        trial.finish(f'هذه بداية الصفحة [{HTML}#p1:L1-L2]')
        result = self.assert_automatic(trial.record())
        self.assertIsNone(result['checks']['source_support']['passed'])

    def test_search_only_evidence_can_be_cited_without_forced_read(self):
        trial = conditions.load_condition_trial('ar')
        hit = trial.call('search_documents', query='الولادة', limit=1)['matches'][0]
        trial.finish(f"{hit['lines'][0]['text']} [{hit['document']['document_id']}#p1:L{hit['start_line']}-L{hit['end_line']}]")
        self.assert_automatic(trial.record())

    def test_union_of_reads_supports_model_selected_range(self):
        trial = conditions.load_condition_trial('en')
        for start in (1, 3):trial.call('read_document', document_id=HTML, start_line=start, max_lines=2)
        trial.finish(f'بداية الوثيقة [{HTML}#p1:L1-L4]')
        self.assert_automatic(trial.record())

    def test_citation_cannot_be_retroactively_supported(self):
        trial = conditions.load_condition_trial('en')
        trial.say(f'استناداً إلى [{HTML}#p1:L1-L2]')
        trial.call('read_document', document_id=HTML, start_line=1, max_lines=2)
        trial.finish(f'بداية الوثيقة [{HTML}#p1:L1-L2]')
        self.assertFalse(checks.citation_references(trial.record(), {})['passed'])

    def test_partial_unread_and_huge_ranges_fail(self):
        for marker in (f'[{HTML}#p1:L1-L3]', f'[{PDF}#p1:L1-L2]', f'[{HTML}#p1:L1-L999999999999]'):
            trial = conditions.load_condition_trial('en')
            trial.call('read_document', document_id=HTML, start_line=1, max_lines=2)
            trial.finish(marker)
            self.assertFalse(checks.citation_references(trial.record(), {})['passed'])

    def test_forged_observation_and_omitted_line_fail_replay(self):
        for mode in ('modified_text', 'removed_line'):
            record = deepcopy(self.reference)
            observation = next(e for e in record['trace'] if e['kind'] == 'tool_result')
            if mode == 'modified_text':observation['payload']['result']['lines'][0]['text'] = 'invented'
            else:observation['payload']['result']['lines'].pop()
            self.assertFalse(checks.observed_evidence_integrity(record, {})['passed'])
            self.assertFalse(checks.citation_references(record, {})['passed'])

    def test_mutated_catalog_and_duplicate_trace_event_fail(self):
        record = deepcopy(self.reference);record['final_state']['document_ids'].pop()
        self.assertFalse(checks.unchanged_sources(record, {})['passed'])
        self.assertFalse(checks.observed_evidence_integrity(record, {})['passed'])
        record = deepcopy(self.reference);record['trace'].insert(1, deepcopy(record['trace'][1]))
        self.assertFalse(checks.observed_evidence_integrity(record, {})['passed'])

    def test_corrupt_source_is_infrastructure_error_without_synthetic_observation(self):
        trial = conditions.load_condition_trial('en')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'bad.json';path.write_text('{}')
            with patch.object(full_corpus, 'MANIFEST', path):
                trial.call('read_document', document_id=HTML)
        self.assertEqual(trial.record()['termination'], 'infrastructure_error')
        self.assertFalse(any(e['kind'] == 'tool_result' for e in trial.trace))


if __name__ == '__main__':
    unittest.main()
