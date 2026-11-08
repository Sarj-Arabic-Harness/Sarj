"""Actual retained-browser and isolated-conversation boundary regressions."""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import tempfile
import unittest
from evaluation.evaluate import evaluate_run
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.workspace import ROOT
from domains.government.shared.conditions import structure
from domains.government.shared.browser_replay import canonical_url
from runtime.types import ToolError
from scripts.run_government_interactive_software import run_control
from scripts.export_government_walkthrough import export, EvidenceError

MANIFEST=json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())
ENTRIES=[e for e in MANIFEST['tasks'] if e.get('runtime_profile')=='interactive_workspace']

def binding(number):
    entry=next(e for e in ENTRIES if e['number']==number)
    return entry,importlib.import_module(entry['path'].replace('/','.')+'.conditions')


class InteractiveTests(unittest.TestCase):
    def test_paired_actual_browser_and_handoff_controls(self):
        self.assertEqual([e['number'] for e in ENTRIES],[76,77,78,79])
        with tempfile.TemporaryDirectory() as temp:
            for e in ENTRIES:
                for language in ['ar','en']:
                    with self.subTest(task=e['number'],language=language):
                        _,c=binding(e['number'])
                        self.assertEqual(structure(c.tools_for_condition('ar')),structure(c.tools_for_condition('en')))
                        directory=Path(temp)/str(e['number'])/language
                        record,result,summary=run_control(e['task_id'],directory,language)
                        self.assertEqual(result['known_required_failures'],[],result)
                        self.assertEqual(summary['termination'],'final',summary)
                        self.assertIsNone(result['task_success'])
                        self.assertEqual(summary['hosted_API_calls'],0)
                        self.assertTrue(record['input_files_unchanged_during_run'])
                        export(directory)
                        if e['number'] in [76,77]:
                            self.assertIn('Chromium',record['model_run_settings']['browser_replay']['engine'])
                            self.assertTrue(any(p.startswith('downloads/') for p in record['artifacts']['sha256']))

    def test_browser_denies_private_paths_unobserved_sources_and_unretained_network(self):
        _,c=binding(76);trial=c.load_condition_trial('en',monotonic=lambda:0)
        def call(name,args):return trial.handler(trial.state,name,args).data
        try:
            for name,args in [('read_document',{'document_id':'JO-DEATH-FORM','page':1,'start_line':1,'max_lines':10}),
                              ('read_workspace',{'path':'../reference.json'}),
                              ('list_documents',{}),
                              ('browser_open',{'url':'https://example.invalid/private'}),
                              ('browser_open',{'url':'file:///workspace/Sarj/.env'})]:
                with self.subTest(name=name),self.assertRaises(ToolError):call(name,args)
            call('browser_open',{'url':'https://www.cspd.gov.jo/Default/Ar'})
            result=call('browser_observe',{'query':'/41/19'})
            self.assertGreater(len(result['links']),0)
            call('browser_follow',{'ref':result['links'][0]['ref']})
            text=call('read_document',{'document_id':'JO-DEATH-SERVICE','page':1,'start_line':1,'max_lines':10})
            self.assertTrue(text['lines'])
            self.assertEqual(trial.state,{'revision':0,'versions':[]})
            for url in ['https://user:password@example.org/', 'https://example.org:bad/', 'javascript:alert(1)']:
                with self.assertRaises(ToolError):canonical_url(url)
        finally:trial.handler.close()

    def test_native_fresh_sessions_exclude_history_and_preserve_only_external_files(self):
        entry,_=binding(78)
        with tempfile.TemporaryDirectory() as temp:
            for provider in ['openai','bedrock']:
                with self.subTest(provider=provider):
                    requests=[];directory=Path(temp)/provider
                    record,result,_=run_control(entry['task_id'],directory,provider=provider,capture_requests=requests)
                    self.assertTrue(result['checks']['session_isolation']['passed'],result)
                    boundary=record['session_boundaries'][0];second=requests[boundary['first_request']-1]
                    future=record['task']['events'][0]['effect']['message']
                    self.assertNotIn(future,json.dumps(requests[0],ensure_ascii=False))
                    if provider=='bedrock':
                        self.assertEqual(second['messages'],[{'role':'user','content':[{'text':boundary['user_request']}]}])
                    else:
                        self.assertEqual(second['input'],[requests[0]['input'][0],{'role':'user','content':boundary['user_request']}])
                    self.assertIn('Session 2 — fresh conversation',export(directory).read_text())
                    # Alter the actual second native request: a claimed reset
                    # cannot conceal old conversation text being sent again.
                    altered=deepcopy(second)
                    if provider=='bedrock':altered['messages'].insert(0,requests[0]['messages'][0])
                    else:altered['input'].append(requests[0]['input'][1])
                    path=directory/f"api_calls/{boundary['first_request']:03d}.request.json"
                    path.write_text(json.dumps(altered,ensure_ascii=False))
                    with artifact_context(directory):bad=evaluate_run(record)
                    self.assertFalse(bad['checks']['session_isolation']['passed'])
                    with self.assertRaises(EvidenceError):export(directory)

    def test_missing_external_recovery_or_stale_scope_is_not_a_successful_handoff(self):
        entry,_=binding(79)
        def stale(stages):
            latest=json.loads(stages[-1]['texts'][0]['content'])
            latest.update(scope='lost',include_optional_map=False,nonexempt_total_qar=700,damaged_original_required=False)
            stages[-1]['texts'][0]['content']=json.dumps(latest,ensure_ascii=False)
        with tempfile.TemporaryDirectory() as temp:
            _,r,_=run_control(entry['task_id'],Path(temp)/'no-read',recover_workspace=False)
            self.assertFalse(r['checks']['session_isolation']['passed'])
            self.assertTrue(r['checks']['structured_results']['passed'])
            _,r,_=run_control(entry['task_id'],Path(temp)/'stale',mutate=stale)
            self.assertTrue(r['checks']['session_isolation']['passed'])
            self.assertFalse(r['checks']['structured_results']['passed'])

    def test_deleted_download_cannot_be_reconstructed_by_grading(self):
        entry,_=binding(76)
        with tempfile.TemporaryDirectory() as temp:
            directory=Path(temp)/'run';record,_,_=run_control(entry['task_id'],directory)
            download=next(p for p in record['artifacts']['sha256'] if p.startswith('downloads/'))
            (directory/'artifacts'/download).unlink()
            with artifact_context(directory):result=evaluate_run(record)
            self.assertFalse(result['checks']['browser_navigation']['passed'])
            self.assertFalse(result['checks']['workspace_integrity']['passed'])
            self.assertFalse((directory/'artifacts'/download).exists())

    def test_stale_handoff_revision_conflicts_without_losing_committed_files(self):
        entry,c=binding(79)
        stages=json.loads((ROOT/entry['path']/'reference_bundle.json').read_text())['stages']
        trial=c.load_condition_trial('ar',monotonic=lambda:0)
        def call(name,args):return trial.step({'type':'tool_call','name':name,'arguments':args})
        try:
            call('ask_user',{'question':'هل تقصد الفاقد أم التالف، وهل تريد المخطط الاختياري؟'})
            for i in [0,1]:
                call('save_bundle',{'request_id':f'first-{i}','expected_revision':i,**stages[i]})
            call('finish_session',{})
            before=trial.handler.verify_files().copy()
            args={'request_id':'downstream','expected_revision':1,**stages[2]}
            failed=call('save_bundle',args)
            self.assertEqual(failed['error']['code'],'CONFLICT')
            self.assertEqual(trial.handler.verify_files(),before)
            self.assertEqual(trial.state['revision'],2)
            latest=call('read_workspace',{})
            args['expected_revision']=latest['revision']
            self.assertEqual(call('save_bundle',args)['revision'],3)
            self.assertEqual(len(trial.state['versions']),3)
        finally:trial.handler.close()

    def test_form_slots_require_explicit_case_provenance_after_owner_clarification(self):
        reserved={e['number']:e for e in MANIFEST['reserved_tasks']}
        for number in [71,72,73]:
            self.assertNotIn(number,reserved)
            e=next(e for e in MANIFEST['tasks'] if e['number']==number)
            self.assertEqual(e['runtime_profile'],'form_workspace')
            package=ROOT/e['path']
            self.assertIs(json.loads((package/'case_fixture.json').read_text())['fictional'],True)
            task=json.loads((package/'task.json').read_text())
            self.assertEqual(task['construction']['case_origin'],'explicitly_fictional_user_authorized')
            self.assertIn('form_completion',[c['id'] for c in task['evaluation']['checks']])

    def test_technical_identifier_equivalents_do_not_accept_a_different_algorithm(self):
        entry,_=binding(77)
        def change(value):
            def mutate(stages):
                file=stages[0]['texts'][0]
                obj=json.loads(file['content']);obj['previous_invoice_hash_algorithm']=value
                file['content']=json.dumps(obj,ensure_ascii=False)
            return mutate
        with tempfile.TemporaryDirectory() as temp:
            _,ok,_=run_control(entry['task_id'],Path(temp)/'equivalent',mutate=change('SHA256'))
            _,bad,_=run_control(entry['task_id'],Path(temp)/'different',mutate=change('MD5'))
            self.assertTrue(ok['checks']['structured_results']['passed'])
            self.assertFalse(bad['checks']['structured_results']['passed'])


if __name__=='__main__':unittest.main()
