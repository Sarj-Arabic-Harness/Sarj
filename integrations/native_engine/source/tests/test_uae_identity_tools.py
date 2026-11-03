"""Complete UAE HTML coverage, category scope, isolation and language contracts."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from domains.government.scenarios.ae_identity_service_routing import conditions, tools, full_corpus
from runtime.schema import validate
from runtime.types import ConstructionError, ToolError

PORTAL = "AE-SRC-UAE-IDENTITY"
RENEWAL = "AE-SRC-ICP-ID-RENEWAL"


class UAEIdentitySourceTests(unittest.TestCase):
    def test_all_original_bytes_and_full_body_nodes_are_preserved(self):
        corpus = tools.trusted_corpus()
        self.assertEqual(full_corpus.build()["lines"], 866)
        self.assertEqual(len(corpus["documents"]), 3)
        for source, document in zip(full_corpus.SOURCES, corpus["documents"]):
            original = tools.PACKAGE / "evidence" / source["filename"]
            historical = tools.ROOT / "docs/government/uae_identity_routing/evidence" / source["filename"]
            self.assertEqual(original.read_bytes(), historical.read_bytes())
            self.assertEqual(hashlib.sha256(original.read_bytes()).hexdigest(), source["sha256"])
            coverage = document["pages"][0]["coverage"]
            self.assertEqual(coverage["body_text_nodes_covered"], coverage["nonempty_body_text_nodes"])
            self.assertGreater(coverage["links"], 0)

    def test_every_original_dropdown_category_and_scope_is_retained(self):
        documents = {d["document_id"]: d for d in tools.trusted_corpus()["documents"]}
        renewal = documents[RENEWAL]["pages"][0]["lines"]
        self.assertEqual(renewal[127:130], ['<option value="UAECitizen"> المواطن</option>',
                         '<option value="Resident"> المقيم</option>',
                         '<option value="GCCCitizen"> مواطنو دول مجلس التعاون الخليجي</option>'])
        self.assertIn('terms-info UAECitizen', renewal[131])
        self.assertIn('الخدمة العاجلة', renewal[138])
        self.assertEqual(renewal[139], '</div>')
        self.assertIn('terms-info Resident', renewal[148])
        self.assertIn('باستثناء إمارة دبي', renewal[150])
        self.assertEqual(renewal[155], '</div>')
        for name in ('fees-info', 'doc-info', 'fines-info'):
            self.assertTrue(any(name in line and 'Resident' in line for line in renewal))
        replacement = documents['AE-SRC-ICP-ID-REPLACEMENT']['pages'][0]['lines']
        self.assertIn('GCCcitizens', replacement[127])
        self.assertIn('UAECitizen Resident GCCcitizens', replacement[129])
        self.assertEqual(replacement[136], '</div>')

    def test_generic_scope_detection_is_not_hardcoded_to_answer_categories(self):
        raw = '<body><select><option value="Unrelated">Other group</option></select><div class="x Unrelated">Unrelated full clause</div><div>Footer</div></body>'
        lines, coverage = full_corpus.extract_complete_html(raw, 'https://example.test/')
        self.assertIn('<option value="Unrelated">Other group</option>', lines)
        self.assertIn('<div class="x Unrelated">', lines)
        self.assertIn('Unrelated full clause', lines)
        self.assertIn('</div>', lines)
        self.assertIn('Footer', lines)
        self.assertEqual(coverage['category_scope_elements_preserved'], 1)

    def test_corrupt_missing_originals_and_changed_corpus_fail_without_substitution(self):
        original = Path.read_bytes
        for target, failure in ((tools.PACKAGE / 'evidence' / full_corpus.SOURCES[0]['filename'], b'corrupt'),
                                (full_corpus.MANIFEST, b'corrupt'),
                                (tools.PACKAGE / 'evidence' / full_corpus.SOURCES[0]['filename'], None)):
            def changed(path):
                if path == target:
                    if failure is None: raise FileNotFoundError(path)
                    return failure
                return original(path)
            with self.subTest(target=target, failure=failure), patch.object(Path, 'read_bytes', changed):
                with self.assertRaises(RuntimeError): tools.trusted_corpus()

    def test_public_outputs_do_not_expose_private_mapping_or_criteria(self):
        state = tools.trusted_database()
        value = tools.execute(state, 'read_document', {'document_id':RENEWAL, 'start_line':125, 'max_lines':35}).data
        serialized = json.dumps(value)
        for private in ('reference_answer', 'private_reference', 'locator', 'archive_path', 'derived_text_path', 'passage_id'):
            self.assertNotIn(private, serialized)
        self.assertIn('Resident', serialized)


class UAEIdentityReadOnlyToolTests(unittest.TestCase):
    def test_all_lines_can_be_read_without_metadata_or_gold_requirements(self):
        state = tools.trusted_database()
        for document in tools.trusted_corpus()['documents']:
            accumulated, start = [], 1
            while start:
                result = tools.execute(state, 'read_document', {'document_id':document['document_id'], 'start_line':start, 'max_lines':120})
                self.assertFalse(result.committed)
                accumulated.extend(x['text'] for x in result.data['lines'])
                start = result.data['next_line']
            self.assertEqual(accumulated, document['pages'][0]['lines'])
        self.assertEqual(state, tools.trusted_database())

    def test_returns_and_resets_are_independent(self):
        state = tools.trusted_database()
        args = {'document_id':RENEWAL}
        first = tools.execute(state, 'read_document', args).data
        expected = deepcopy(first)
        first['lines'][0]['text'] = 'outside edit'
        self.assertEqual(tools.execute(state, 'read_document', args).data, expected)
        state['document_ids'].clear()
        self.assertEqual(len(tools.trusted_database()['document_ids']),3)

    def test_bad_arguments_and_unoffered_tools_reject_before_source_access(self):
        state = tools.trusted_database()
        for name, args in [('read_document',{}), ('read_document',{'document_id':3}),
                           ('read_document',{'document_id':RENEWAL,'max_lines':121}),
                           ('read_document',{'document_id':RENEWAL,'path':'/tmp/file'}),
                           ('search_documents',{}), ('list_documents',{'extra':True})]:
            with self.subTest(name=name,args=args), patch.object(tools,'trusted_corpus') as loader:
                with self.assertRaises(ToolError) as caught: tools.execute(state,name,args)
                self.assertEqual(caught.exception.code,'INVALID_ARGUMENTS');loader.assert_not_called()
        for name in ('read_source_document','list_source_documents','web_search','save_guide',None,[]):
            with self.subTest(name=name), self.assertRaises(ToolError) as caught: tools.execute(state,name,{})
            self.assertEqual(caught.exception.code,'UNKNOWN_TOOL')

    def test_unknown_source_page_and_line_are_noncommitting_errors(self):
        state = tools.trusted_database()
        for args in ({'document_id':'missing'},{'document_id':RENEWAL,'page':2},
                     {'document_id':RENEWAL,'start_line':362}):
            with self.subTest(args=args), self.assertRaises(ToolError) as caught:
                tools.execute(state,'read_document',args)
            self.assertEqual(caught.exception.code,'NOT_FOUND')
        self.assertEqual(state,tools.trusted_database())

    def test_search_is_full_text_paginated_and_retains_original_text(self):
        state = tools.trusted_database()
        result = tools.execute(state,'search_documents',{'query':'الخدمة','document_id':RENEWAL,'limit':2}).data
        self.assertEqual(len(result['matches']),2)
        self.assertEqual(result['next_offset'],2)
        next_result = tools.execute(state,'search_documents',{'query':'الخدمة','document_id':RENEWAL,'offset':2,'limit':2}).data
        self.assertNotEqual(result['matches'],next_result['matches'])
        empty = tools.execute(state,'search_documents',{'query':'not_an_actual_word_xyz'}).data
        self.assertEqual(empty['matches'],[])

    def test_modified_catalogue_is_infrastructure_failure(self):
        state = tools.trusted_database();state['document_ids'].pop()
        with self.assertRaises(RuntimeError):tools.execute(state,'list_documents',{})


class UAEIdentityConditionTests(unittest.TestCase):
    def test_only_descriptions_differ_with_revision_binding(self):
        ar,en = [conditions.tools_for_condition(x) for x in ('ar','en')]
        self.assertNotEqual(ar,en);self.assertEqual(conditions._structure(ar),conditions._structure(en))
        self.assertEqual(set(conditions._descriptions(ar)),set(conditions._descriptions(en)))
        self.assertEqual(conditions.condition_metadata('ar')['version'],'uae-identity-complete-documents-v2')
        self.assertEqual(conditions.condition_metadata('ar')['task_version'],'2.0')
        self.assertEqual(len(ar),3)

    def test_schema_drift_and_independent_override_are_rejected(self):
        original = conditions._read
        def changed(path):
            value = original(path)
            if path.name == 'tools.ar.json':value[2]['parameters']['properties']['document_id']['maxLength']=101
            return value
        with patch.object(conditions,'_read',changed), self.assertRaises(ConstructionError):conditions.tools_for_condition('ar')
        for kwargs in ({'language':'fr'},{'language':'ar','task_override':{}}):
            with self.assertRaises(ConstructionError):conditions.load_condition_trial(**kwargs)

    def test_observations_match_both_languages(self):
        trials = [conditions.load_condition_trial(lang) for lang in ('ar','en')]
        for name,args in [('list_documents',{}),('search_documents',{'query':'دبي'}),
                          ('read_document',{'document_id':RENEWAL,'start_line':125,'max_lines':35})]:
            values = [trial.call(name,**args) for trial in trials]
            self.assertEqual(*values);self.assertEqual(validate(values[0],trials[0].tools[name]['returns']),[])

    def test_ordinary_errors_are_localized_and_noncommitting(self):
        for lang in ('ar','en'):
            trial=conditions.load_condition_trial(lang)
            for name,args,code in [('read_document',{'document_id':'missing'},'NOT_FOUND'),
                                   ('search_documents',{},'INVALID_ARGUMENTS'),('web_search',{},'UNKNOWN_TOOL')]:
                value=trial.call(name,**args)['error']
                self.assertEqual(value,{'code':code,'message':conditions.error_messages_for(lang)[code],'commit_state':'not_committed'})
            self.assertEqual(trial.state,trial.initial_state)

    def test_corrupt_source_terminates_without_observation(self):
        trial=conditions.load_condition_trial('ar')
        with patch.object(tools,'trusted_corpus',side_effect=RuntimeError('corrupt')):
            self.assertIsNone(trial.call('read_document',document_id=PORTAL))
        self.assertEqual(trial.record()['termination'],'infrastructure_error')
        self.assertFalse(any(e['kind']=='tool_result' for e in trial.record()['trace']))

if __name__ == '__main__':unittest.main()
