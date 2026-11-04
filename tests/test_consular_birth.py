"""Meaningful event, file, evidence and review-boundary regressions; no network."""
from copy import deepcopy
import hashlib,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from domains.government.scenarios.lb_consular_birth_revision import conditions,tools,checks,full_corpus
from scripts import run_consular_birth_software as software

class ConsularRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.trial=conditions.load_condition_trial('ar');self.addCleanup(self.trial.handler.close)
        self.drafts=list(software.reference_sections().values())
    def save(self,index):
        return self.trial.call('save_guide',request_id='draft-'+str(index),expected_revision=index,sections=self.drafts[index])
    def test_updates_follow_committed_saves_in_order_and_keep_real_files(self):
        for i in range(3):
            receipt=self.save(i);self.assertEqual('saved',receipt['status'])
            self.assertEqual(min(i+1,2),self.trial.user_turns)
            saved=self.trial.state['versions'][-1];self.assertEqual(tools.render_guide(self.drafts[i]),(self.trial.handler.root/saved['guide_path']).read_text())
        self.assertEqual(3,len(self.trial.handler.verify_files()))
        self.assertEqual(['scope_adult_consular','scope_adult_without_consular'],[e['payload']['event_id']for e in self.trial.trace if e['kind']=='user_message'])
    def test_invalid_stale_and_idempotent_operations_cannot_skip_updates(self):
        bad=deepcopy(self.drafts[0]);bad['route']=' '
        for args in [{'sections':bad,'expected_revision':0},{'sections':self.drafts[0],'expected_revision':1}]:
            self.assertIn('error',self.trial.call('save_guide',request_id='bad',**args));self.assertEqual(0,self.trial.user_turns)
        first=self.save(0);self.assertEqual(first,self.save(0));self.assertEqual(1,self.trial.user_turns)
        conflict=self.trial.call('save_guide',request_id='draft-0',expected_revision=1,sections=self.drafts[1]);self.assertEqual('CONFLICT',conflict['error']['code']);self.assertEqual(1,self.trial.user_turns)
        self.save(1);self.assertEqual(2,self.trial.user_turns)
        self.assertEqual(first,self.save(0));self.assertEqual(2,self.trial.user_turns)
    def test_section_total_limit_and_empty_text_are_real_no_commit_errors(self):
        draft={k:'أ'*4000 for k in self.drafts[0]}
        self.assertIn('error',self.trial.call('save_guide',request_id='large',expected_revision=0,sections=draft));self.assertEqual(0,self.trial.user_turns);self.assertEqual([],self.trial.state['versions'])
    def test_storage_accepts_wrong_scope_without_an_answer_oracle(self):
        wrong={k:'محتوى غير صحيح ولكنه نص محلي.'for k in self.drafts[0]}
        self.assertEqual('saved',self.trial.call('save_guide',request_id='wrong',expected_revision=0,sections=wrong)['status']);self.assertEqual(1,self.trial.user_turns)
    def test_missing_actual_file_is_not_reconstructed(self):
        self.save(0);path=self.trial.handler.root/self.trial.state['versions'][0]['guide_path'];path.unlink()
        with tempfile.TemporaryDirectory()as tmp,self.assertRaises(RuntimeError):self.trial.handler.export_artifacts(Path(tmp)/'artifacts')
        self.assertFalse(path.exists())
    def test_source_manifest_original_derived_and_extractor_are_bound(self):
        read=Path.read_bytes
        for path in [tools.PACKAGE/'evidence/dgcs_expat.html',tools.PACKAGE/'evidence/retrieval.json',tools.PACKAGE/'source_manifest.json',tools.PACKAGE/'full_sources.json',tools.PACKAGE/'documents/page1.txt',Path(full_corpus.html.__file__)]:
            with self.subTest(path=path),patch.object(Path,'read_bytes',lambda p:read(p)+(b' CHANGED'if p==path else b'')),self.assertRaises(RuntimeError):tools.trusted_corpus()
    def test_sources_machine_schema_and_events_match_across_languages(self):
        self.assertEqual(conditions._structure(conditions.tools_for_condition('ar')),conditions._structure(conditions.tools_for_condition('en')))
        self.assertEqual(conditions.task_for_condition('ar')['events'],conditions.task_for_condition('en')['events'])
        other=conditions.load_condition_trial('en')
        try:
            self.assertEqual(self.trial.call('read_document',document_id=software.DOC),other.call('read_document',document_id=software.DOC))
            self.assertNotEqual(self.trial.handler.root,other.handler.root)
        finally:other.handler.close()

class ConsularScoringTests(unittest.TestCase):
    def test_stage_and_citation_violations_cannot_be_erased_by_final_repair(self):
        for case in ['all_three_scopes','changed_then_restored_followup','first_no_citations','middle_unobserved','forged_update','minor_uses_adult_approval','final_uses_with_decision']:
            with self.subTest(case=case),tempfile.TemporaryDirectory()as tmp:
                outcome=software.make_case(tmp,case);self.assertTrue(outcome['assertion_passed'],outcome['pending']);self.assertIsNone(outcome['pending']['task_success'])
    def test_forged_event_task_or_boolean_revision_fails_replay(self):
        with tempfile.TemporaryDirectory()as tmp:
            record=software.make_case(tmp)['record']
            for change in [lambda r:r['task']['events'][1]['trigger'].update(occurrence=3),lambda r:r['final_state'].update(revision=True)]:
                altered=deepcopy(record);change(altered)
                with checks.artifact_context(tmp):self.assertFalse(checks.workspace_integrity(altered,{})['passed'])
    def test_changed_intermediate_file_fails_even_when_final_is_intact(self):
        with tempfile.TemporaryDirectory()as tmp:
            outcome=software.make_case(tmp,'changed_file');self.assertTrue(outcome['assertion_passed'])
            self.assertTrue(outcome['pending']['checks']['citation_references']['passed'])
            self.assertFalse(outcome['pending']['checks']['workspace_integrity']['passed'])

if __name__=='__main__':unittest.main()
