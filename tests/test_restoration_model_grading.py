"""Mocked API and exact-input grading; no network/model calls or human approval."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from domains.government.scenarios.sa_restoration_recovery import conditions,tools
from evaluation.evaluate import digest_record
from scripts import run_government_model as runner
from scripts import grade_restoration_recovery as grader
from scripts import run_restoration_recovery_software as software
from scripts.export_government_walkthrough import export
from tests.test_government_model import call,message,response

class RestorationModelGradingTests(unittest.TestCase):
    def execute(self,language='ar',retry=False):
        temporary=tempfile.TemporaryDirectory();self.addCleanup(temporary.cleanup)
        requests=[];args={'request_id':'model-save','expected_revision':0,'guide_text':software.reference_text()}
        def transport(payload,timeout):
            requests.append(deepcopy(payload));n=len(requests)
            if n==1:return response(call('read_document',json.dumps({'document_id':software.DOC,'page':1,'start_line':110,'max_lines':100}),n))
            if n==2:return response(call('save_guide',json.dumps(args,ensure_ascii=False),n))
            if n==3:
                observed=json.loads(payload['input'][-1]['output']);self.assertEqual({'status':'outcome_unknown'},observed)
                return response(call('save_guide' if retry else 'read_guide',json.dumps(args if retry else {},ensure_ascii=False),n))
            observed=json.loads(payload['input'][-1]['output']);path=observed['guide_path'] if retry else observed['guide']['guide_path']
            return response(message('حُفظ الدليل محلياً هنا: '+path))
        directory,summary=runner.run(model='mock-task9-model',task_id=conditions.TASK_ID,tool_language=language,timeout_seconds=90,max_output_tokens=8192,output=Path(temporary.name)/'run',transport=transport)
        record=json.loads((directory/'record.json').read_text())
        return directory,summary,record,requests

    def test_both_conditions_keep_real_files_unknown_result_and_blank_reviews(self):
        first={}
        for language,retry in [('ar',False),('en',True)]:
            with self.subTest(language=language,retry=retry):
                directory,summary,record,requests=self.execute(language,retry)
                first[language]=requests[0]
                self.assertEqual('pending_review',summary['evaluation_status']);self.assertIsNone(summary['task_success'])
                self.assertEqual('final',summary['termination']);self.assertEqual(1,record['final_state']['revision'])
                evaluation=json.loads((directory/'evaluation.pending.json').read_text())
                self.assertTrue(all(evaluation['checks'][key]['passed'] for key in software.AUTOMATIC))
                self.assertIsNone(evaluation['checks']['source_support']['passed'])
                for relative,sha in record['artifacts']['sha256'].items():
                    self.assertEqual(sha,hashlib.sha256((directory/'artifacts'/relative).read_bytes()).hexdigest())
                review=json.loads((directory/'review.template.json').read_text())
                self.assertEqual('',review['reviewer']);self.assertEqual(digest_record(record),review['run_digest'])
                self.assertTrue(all(x['passed'] is None for x in review['checks'].values()))
                public=json.dumps(requests[0],ensure_ascii=False)
                for hidden in ['local_save_response_lost','occurrence','reference_answer','source_map','guide_correctness','initial_state']:
                    self.assertNotIn(hidden,public)
                self.assertEqual(runner.TASK_BINDINGS[conditions.TASK_ID][1],{t['name'] for t in requests[0]['tools']})
                self.assertFalse(requests[0]['store']);self.assertFalse(requests[0]['parallel_tool_calls'])
                self.assertIn('artifacts/guide/revision-1/guide.md',export(directory).read_text())
                grader.verify_run_inputs(record,directory/'manifest.json')
        self.assertEqual({k:v for k,v in first['ar'].items() if k!='tools'},{k:v for k,v in first['en'].items() if k!='tools'})
        self.assertNotEqual(first['ar']['tools'],first['en']['tools'])

    def test_strict_grader_rejects_changed_source_omitted_dependency_and_missing_actual_file(self):
        directory,_,record,_=self.execute()
        manifest_path=directory/'manifest.json';manifest=json.loads(manifest_path.read_text())
        changed=directory/'inputs'/grader.PACKAGE_RELATIVE/'full_sources.json';raw=changed.read_bytes();changed.write_bytes(raw+b' changed')
        with self.assertRaises(grader.InputVersionError):grader.verify_run_inputs(record,manifest_path)
        changed.write_bytes(raw)
        runtime_hash=manifest['sha256'].pop('runtime/environment.py');manifest_path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(grader.InputVersionError,'omits required'):grader.verify_run_inputs(record,manifest_path)
        manifest['sha256']['runtime/environment.py']=runtime_hash;manifest_path.write_text(json.dumps(manifest))
        missing=directory/'artifacts'/record['final_state']['versions'][0]['guide_path'];missing.unlink()
        with self.assertRaisesRegex(grader.InputVersionError,'Actual retained artifacts'):grader.verify_run_inputs(record,manifest_path)
        self.assertFalse(missing.exists())

    def test_fixture_review_cannot_be_passed_off_as_human_review(self):
        directory,_,record,_=self.execute()
        review=software.fixture_review(record)
        with self.assertRaisesRegex(ValueError,'actual completed human review'):
            grader.apply_human_review(record,review,episode_directory=directory)

    def test_export_failure_remains_infrastructure_and_is_not_reconstructed(self):
        with patch.object(tools.GuideWorkspace,'export_artifacts',side_effect=OSError('local test failure')):
            directory,summary,record,_=self.execute()
        self.assertEqual('infrastructure_error',summary['termination'])
        self.assertIsNone(summary['task_success'])
        self.assertFalse((directory/'artifacts').exists())

if __name__=='__main__':unittest.main()
