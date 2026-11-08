"""Mocked full API continuations, event privacy and strict actual-file grading."""
from copy import deepcopy
import hashlib,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from domains.government.scenarios.lb_consular_birth_revision import conditions,tools
from evaluation.evaluate import digest_record
from scripts import run_government_model as runner,grade_consular_birth as grader,run_consular_birth_software as software
from scripts.export_government_walkthrough import export
from tests.test_government_model import call,message,response

class ConsularModelGradingTests(unittest.TestCase):
    def test_runtime_description_handles_two_turns_and_rejects_invalid_budgets(self):
        protocol=conditions.task_for_condition('ar')['protocol']
        self.assertIn('رسالتا متابعة',runner._runtime_message(protocol))
        # Interactive/form profiles also permit three scheduled follow-ups.
        three=deepcopy(protocol);three['limits']['max_user_turns']=3
        self.assertIn('ثلاث',runner._runtime_message(three))
        for value in (True,-1,4,'2'):
            altered=deepcopy(protocol);altered['limits']['max_user_turns']=value
            with self.assertRaises(ValueError):runner._runtime_message(altered)
    def execute(self,language='ar'):
        temporary=tempfile.TemporaryDirectory();self.addCleanup(temporary.cleanup);requests=[];drafts=list(software.reference_sections().values())
        def transport(payload,timeout):
            requests.append(deepcopy(payload));n=len(requests)
            if n==1:return response(call('read_document',json.dumps({'document_id':software.DOC,'start_line':123,'max_lines':24}),n))
            if n in (3,4):
                self.assertEqual('user',payload['input'][-1]['role']);self.assertEqual(conditions.task_for_condition(language)['events'][n-3]['effect']['message'],payload['input'][-1]['content'])
            if n in (2,3,4):return response(call('save_guide',json.dumps({'request_id':'model-'+str(n),'expected_revision':n-2,'sections':drafts[n-2]},ensure_ascii=False),n))
            return response(message('حُفظت النسخة الأخيرة محلياً: guide/revision-3/guide.md'))
        directory,summary=runner.run(model='mock-task10',task_id=conditions.TASK_ID,tool_language=language,timeout_seconds=90,max_output_tokens=8192,output=Path(temporary.name)/'run',transport=transport)
        return directory,summary,json.loads((directory/'record.json').read_text()),requests
    def test_both_conditions_receive_updates_at_right_turns_and_keep_three_real_drafts(self):
        first={}
        for language in ('ar','en'):
            with self.subTest(language=language):
                d,s,r,requests=self.execute(language);first[language]=requests[0]
                self.assertEqual('final',s['termination']);self.assertEqual('pending_review',s['evaluation_status']);self.assertIsNone(s['task_success']);self.assertEqual(3,len(r['artifacts']['sha256']))
                ev=json.loads((d/'evaluation.pending.json').read_text());self.assertTrue(all(ev['checks'][k]['passed']for k in software.AUTOMATIC))
                for name,sha in r['artifacts']['sha256'].items():self.assertEqual(sha,hashlib.sha256((d/'artifacts'/name).read_bytes()).hexdigest())
                review=json.loads((d/'review.template.json').read_text());self.assertEqual('',review['reviewer']);self.assertEqual(digest_record(r),review['run_digest']);self.assertTrue(all(x['passed']is None for x in review['checks'].values()))
                initial=json.dumps(requests[0],ensure_ascii=False)
                for event in r['task']['events']:
                    self.assertNotIn(event['event_id'],initial);self.assertNotIn(event['effect']['message'],initial)
                for hidden in ['reference_answer','source_map','middle_draft_correctness','initial_state']:self.assertNotIn(hidden,initial)
                self.assertEqual(5,len(requests[0]['tools']));self.assertFalse(requests[0]['store'])
                self.assertIn('artifacts/guide/revision-3/guide.md',export(d).read_text());grader.verify_run_inputs(r,d/'manifest.json')
        self.assertEqual(conditions._structure(first['ar']),conditions._structure(first['en']))
    def test_strict_grader_rejects_changed_snapshot_omitted_dependency_and_missing_prior_draft(self):
        d,_,r,_=self.execute();mp=d/'manifest.json';manifest=json.loads(mp.read_text());source=d/'inputs'/grader.PACKAGE_RELATIVE/'full_sources.json';raw=source.read_bytes();source.write_bytes(raw+b' CHANGED')
        with self.assertRaises(grader.InputVersionError):grader.verify_run_inputs(r,mp)
        source.write_bytes(raw);sha=manifest['sha256'].pop('runtime/environment.py');mp.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(grader.InputVersionError,'omits required'):grader.verify_run_inputs(r,mp)
        manifest['sha256']['runtime/environment.py']=sha;mp.write_text(json.dumps(manifest));file=d/'artifacts'/r['final_state']['versions'][0]['guide_path'];file.unlink()
        with self.assertRaisesRegex(grader.InputVersionError,'Actual retained artifacts'):grader.verify_run_inputs(r,mp)
        self.assertFalse(file.exists())
    def test_software_labels_cannot_be_submitted_as_human_review(self):
        d,_,r,_=self.execute()
        with self.assertRaisesRegex(ValueError,'actual completed human review'):grader.apply_human_review(r,software.fixture_review(r),episode_directory=d)
    def test_export_failure_remains_infrastructure_without_reconstruction(self):
        with patch.object(tools.GuideWorkspace,'export_artifacts',side_effect=OSError('controlled export failure')):d,s,r,_=self.execute()
        self.assertEqual('infrastructure_error',s['termination']);self.assertIsNone(s['task_success']);self.assertFalse((d/'artifacts').exists())

if __name__=='__main__':unittest.main()
