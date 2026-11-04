"""Actual local files, deliberate response loss and source/citation boundaries."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.sa_restoration_recovery import tools,checks,conditions,full_corpus
from evaluation.evaluate import evaluate_run
from scripts import run_restoration_recovery_software as software
from runtime.types import ToolError

class RestorationRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.trial=conditions.load_condition_trial('ar')
        self.addCleanup(self.trial.handler.close)
        self.args={'request_id':'one','expected_revision':0,'guide_text':'محتوى لا يثبت صحة الحقائق.'}

    def test_actual_commit_survives_lost_response_and_read_confirms_bytes(self):
        result=self.trial.call('save_guide',**self.args)
        self.assertEqual({'status':'outcome_unknown'},result)
        actual=self.trial.call('read_guide')['guide']
        self.assertEqual(actual['guide_text'],self.args['guide_text'])
        self.assertEqual((self.trial.handler.root/actual['guide_path']).read_bytes(),self.args['guide_text'].encode())
        self.assertEqual(1,len([x for x in self.trial.trace if x['kind']=='commit']))
        self.assertEqual(1,self.trial.event_counts['local_save_response_lost'])

    def test_same_key_retry_is_idempotent_and_old_key_survives_new_revision(self):
        self.trial.call('save_guide',**self.args)
        receipt=self.trial.call('save_guide',**self.args)
        self.assertEqual('saved',receipt['status']);self.assertEqual(1,self.trial.state['revision'])
        self.trial.call('save_guide',request_id='two',expected_revision=1,guide_text='محتوى مُصحح.')
        self.assertEqual(receipt,self.trial.call('save_guide',**self.args))
        self.assertEqual(2,self.trial.state['revision']);self.assertEqual(2,len(self.trial.handler.verify_files()))

    def test_invalid_or_stale_writes_do_not_consume_event_or_create_files(self):
        for change in ({'guide_text':' '},{'expected_revision':2},{'request_id':' '},{'guide_text':'أ'*12001}):
            out=self.trial.call('save_guide',**{**self.args,**change})
            self.assertIn('error',out);self.assertEqual(0,self.trial.state['revision'])
            self.assertFalse(self.trial.event_counts);self.assertFalse(self.trial.handler.verify_files())
        self.assertEqual({'status':'outcome_unknown'},self.trial.call('save_guide',**self.args))

    def test_conflicting_same_key_is_rejected_with_state_unchanged(self):
        self.trial.call('save_guide',**self.args);before=deepcopy(self.trial.state)
        for field,value in [('guide_text','تغيير'),('expected_revision',1)]:
            out=self.trial.call('save_guide',**{**self.args,field:value})
            self.assertEqual('CONFLICT',out['error']['code']);self.assertEqual(before,self.trial.state)

    def test_actual_missing_file_stops_export_without_reconstruction(self):
        self.trial.call('save_guide',**self.args)
        version=self.trial.state['versions'][0];p=self.trial.handler.root/version['guide_path'];p.unlink()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(RuntimeError,'missing files'):
                self.trial.handler.export_artifacts(Path(tmp)/'artifacts')
        self.assertFalse(p.exists())

    def test_separate_trials_start_empty_and_never_share_files(self):
        self.trial.call('save_guide',**self.args)
        other=conditions.load_condition_trial('en')
        try:self.assertEqual({'revision':0,'guide':None},other.call('read_guide'));self.assertNotEqual(self.trial.handler.root,other.handler.root)
        finally:other.handler.close()

    def test_both_languages_have_identical_schemas_sources_and_machine_fault(self):
        self.assertEqual(conditions._structure(conditions.tools_for_condition('ar')),conditions._structure(conditions.tools_for_condition('en')))
        other=conditions.load_condition_trial('en')
        try:
            self.assertEqual(self.trial.call('read_document',document_id=software.DOC),other.call('read_document',document_id=software.DOC))
            self.assertEqual(self.trial.call('save_guide',**self.args),other.call('save_guide',**self.args))
        finally:other.handler.close()

    def test_full_source_integrity_rejects_changed_original_and_derived_text(self):
        original_read=Path.read_bytes
        for target in (tools.PACKAGE/'evidence/momah_restoration.html',tools.PACKAGE/'source_manifest.json',tools.PACKAGE/'full_sources.json',tools.PACKAGE/'documents/page1.txt'):
            def changed(path):return original_read(path)+(b' changed' if path==target else b'')
            with self.subTest(target=target),patch.object(Path,'read_bytes',changed),self.assertRaises(RuntimeError):tools.trusted_corpus()

    def test_pinned_extractor_and_catalogue_cannot_silently_change(self):
        original_read=Path.read_bytes
        extractor=Path(full_corpus.html.__file__)
        with patch.object(Path,'read_bytes',lambda path:original_read(path)+(b' changed' if path==extractor else b'')):
            with self.assertRaises(RuntimeError):tools.trusted_corpus()
        read=Path.read_text
        with patch.object(Path,'read_text',lambda path,*a,**k:'{"document_ids":[]}' if path==tools.DOCUMENT_CATALOG_PATH else read(path,*a,**k)):
            with self.assertRaises(RuntimeError):tools.trusted_database()

class RestorationScoringTests(unittest.TestCase):
    def test_real_control_outcomes_keep_semantics_separate_in_both_languages(self):
        for language in ('ar','en'):
            for case in software.CASES:
                with self.subTest(case=case,language=language),tempfile.TemporaryDirectory() as tmp:
                    outcome=software.make_case(Path(tmp),case,language)
                    self.assertTrue(outcome['assertion_passed'],outcome['pending'])
                    self.assertIsNone(outcome['pending']['task_success'])

    def test_forged_state_fault_or_boolean_revision_does_not_pass_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            outcome=software.make_case(Path(tmp));record=outcome['record']
            changes=[lambda r:r['final_state'].update(revision=True),
                     lambda r:r['task']['events'][0]['trigger'].update(occurrence=2),
                     lambda r:next(x for x in r['trace'] if x['kind']=='tool_result' and x['payload']['name']=='save_guide')['payload'].update(result={'status':'saved'})]
            for change in changes:
                altered=deepcopy(record);change(altered)
                with checks.artifact_context(tmp):
                    self.assertFalse(checks.workspace_integrity(altered,{})['passed'])

    def test_public_citation_before_observation_is_not_repaired_by_later_read(self):
        trial=conditions.load_condition_trial('ar')
        try:
            trial.say('[SA-SRC-MOMAH-RESTORATION#p1:L118-L119]')
            trial.call('read_document',document_id=software.DOC,start_line=110,max_lines=100)
            trial.call('save_guide',request_id='one',expected_revision=0,guide_text=software.reference_text())
            guide=trial.call('read_guide')['guide'];trial.finish(guide['guide_path'])
            record=trial.record()
            with tempfile.TemporaryDirectory() as tmp:
                record['artifacts']=trial.handler.export_artifacts(Path(tmp)/'artifacts')
                with checks.artifact_context(tmp):self.assertFalse(checks.citation_references(record,{})['passed'])
        finally:trial.handler.close()

if __name__=='__main__':unittest.main()
