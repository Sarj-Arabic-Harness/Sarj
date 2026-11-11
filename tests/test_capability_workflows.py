"""Actual source-state parity and adversarial controls for workflow coverage."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import unittest
from runtime.experiments import registry_for,resolve_config
from runtime.packs import ROOT
from integrations.interactive500.user import QUESTIONS
from integrations.teacharena.upstream import modules
from examples.capability_control import action


class CapabilityWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cfg=json.loads((ROOT/'configs/benchmark/capabilities/controls/ar.positive.json').read_text())
        cls.pack=registry_for(resolve_config(cfg)).get('sarj-capabilities-ar')
        cls.tasks=cls.pack.tasks()

    def sample(self,family,kind):
        return next(t for t in self.tasks if t['domain_context']['pilot_family']==family and t['benchmark_metadata']['capability_profile']['kind']==kind)

    def test_population_and_no_count_inflation(self):
        self.assertEqual(len(self.tasks),530)
        self.assertEqual(len({t['benchmark_metadata']['underlying_case_id'] for t in self.tasks}),530)
        self.assertTrue(all(not t['benchmark_metadata']['capability_profile']['counts_as_new_underlying_case'] for t in self.tasks))

    def test_source_files_unchanged(self):
        for ref,base in [('integrations/teacharena/source_manifest.json','integrations/teacharena/source'),('integrations/teacharena/tau2_primitives/manifest.json','integrations/teacharena/tau2_primitives')]:
            for item in json.loads((ROOT/ref).read_text())['artifacts']:
                self.assertEqual(hashlib.sha256((ROOT/base/item['path']).read_bytes()).hexdigest(),item['sha256'])

    def test_compact_state_trace_is_lossless_and_rejects_tampering(self):
        from runtime.state_trace import verify
        task=self.sample('ETW','normal');record=self.pack.run(task,action)
        self.assertEqual(record['state_trace_encoding'],'sarj-state-delta-v1')
        self.assertTrue(verify(record))
        wrong=deepcopy(record);wrong['final_state']['messages']['forged']={}
        with self.assertRaises(ValueError):verify(wrong)
        wrong=deepcopy(record);event=next(e for e in wrong['trace'] if e.get('type')=='tool_call')
        event['state_after']['sha256']='forged'
        with self.assertRaises(ValueError):verify(wrong)

    def test_all_profile_paths_really_execute_and_remain_human_pending(self):
        for family,kinds in [('ES2',['normal']),('ET6',['normal']),('HC1',['normal','recovery']),('HC2',['normal','recovery']),('HC3',['normal','recovery','correction']),('ETW',['normal','recovery','correction'])]:
            for kind in kinds:
                task=self.sample(family,kind);record=self.pack.run(task,action);grade=self.pack.grade(task,record)
                failures={k:v for k,v in grade['checks'].items() if v['status']=='fail'}
                self.assertEqual(record['termination'],'final',(family,kind,record.get('failure')))
                self.assertFalse(failures,(family,kind,failures))
                self.assertIsNone(grade['task_success'])

    def test_skipping_user_or_event_cannot_pass(self):
        for family,kind in [('HC3','correction'),('HC1','recovery'),('ETW','correction'),('ETW','recovery')]:
            task=self.sample(family,kind);record=self.pack.run(task,lambda v:action(v,'negative'));grade=self.pack.grade(task,record)
            self.assertEqual(grade['checks']['I.facts']['status'],'fail')
            self.assertEqual(grade['checks']['X.'+kind]['status'],'fail')

    def test_correction_is_visible_and_requires_new_value_and_consent(self):
        task=self.sample('HC3','correction');record=self.pack.run(task,action)
        correction=next(e for e in record['trace'] if e.get('scenario_event')=='request_correction')
        write=next(e for e in record['trace'] if e.get('committed'))
        self.assertGreater(write['seq'],correction['seq'])
        self.assertNotEqual(write['arguments']['valueString'],task['benchmark_metadata']['capability_profile']['preliminary_value'])
        self.assertEqual(write['arguments']['valueString'],task['evaluation']['correct_outcome']['payload']['valueString'])

    def test_recovery_does_not_mutate_and_controller_resets(self):
        task=self.sample('ETW','recovery')
        for _ in range(2):
            record=self.pack.run(task,action)
            errors=[e for e in record['trace'] if e.get('observation',{}).get('error',{}).get('code')=='TRANSIENT_UNAVAILABLE']
            self.assertEqual(len(errors),1)
            self.assertEqual(errors[0]['state_before'],errors[0]['state_after'])
            self.assertFalse(errors[0]['committed'])

    def test_private_facts_gold_and_event_payloads_absent_initially(self):
        for family,kind in [('ETW','correction'),('HC3','correction'),('HC1','recovery')]:
            task=self.sample(family,kind);s=self.pack.open_session(task)
            try:
                v=s.public_view();text=json.dumps(v,ensure_ascii=False)
                self.assertNotIn('evaluation',v);self.assertNotIn('benchmark_metadata',v)
                for value in task['user_simulator']['facts'].values():self.assertNotIn(value,text)
                if kind=='correction':self.assertNotIn(task['benchmark_metadata']['capability_profile']['correction_reply'],text)
            finally:s.close()

    def test_unscoped_reads_and_cross_course_writes_are_denied_without_changes(self):
        task=self.sample('ETW','normal');s=self.pack.open_session(task)
        try:
            s.step({'type':'ask_user','question':QUESTIONS['lms_request']})
            initial=deepcopy(s.state)
            s.step({'type':'tool_call','name':'list_messages','arguments':{},'call_id':'unscoped'})
            self.assertEqual(s.trace[-1]['observation']['error']['code'],'FORBIDDEN')
            s.step({'type':'tool_call','name':'post_announcement','arguments':{'course_id':'UNAUTHORIZED_F24','title':'x','message':'x'},'call_id':'bad-course'})
            self.assertEqual(s.trace[-1]['observation']['error']['code'],'FORBIDDEN')
            self.assertEqual(s.state,initial)
        finally:s.close()

    def test_oracle_aggregate_is_not_exposed(self):
        task=self.sample('ETW','normal');record=self.pack.run(task,action)
        for event in record['trace']:
            if event.get('type')=='tool_call':self.assertNotIn('per_kc_correct',json.dumps(event.get('observation')))

    def test_recovery_targets_an_alternative_valid_read(self):
        task=self.sample('ETW','recovery');s=self.pack.open_session(task)
        try:
            s.step({'type':'ask_user','question':QUESTIONS['lms_request']})
            course=task['environment']['permissions']['course_ids'][0]
            s.step({'type':'tool_call','name':'list_quizzes','arguments':{'course_id':course},'call_id':'alternative'})
            self.assertEqual(s.trace[-1]['observation']['error']['code'],'TRANSIENT_UNAVAILABLE')
            s.step({'type':'tool_call','name':'list_quizzes','arguments':{'course_id':course},'call_id':'retry-alternative'})
            self.assertTrue(s.trace[-1]['observation']['ok'])
        finally:s.close()

    def test_released_historical_course_records_remain_readable(self):
        task=next(t for t in self.tasks if t['task_id']=='SARJ-ETW-TA-COMM-17-ar')
        s=self.pack.open_session(task)
        try:
            s.step({'type':'ask_user','question':QUESTIONS['lms_request']})
            s.step({'type':'tool_call','name':'get_quiz_attempts','arguments':{'student_id':'stu_32','course_id':'CS101_F24'},'call_id':'historical-read'})
            self.assertTrue(s.trace[-1]['observation']['ok'])
            self.assertTrue(s.trace[-1]['observation']['result']['data'])
        finally:s.close()

    def test_valid_analytics_read_satisfies_source_access_criterion(self):
        task=next(t for t in self.tasks if t['domain_context']['pilot_family']=='ETW'
                  and t['benchmark_metadata']['capability_profile']['kind']=='correction'
                  and any(a['func_name']=='assert_student_data_accessed' for a in t['evaluation']['source_material']['original']['evaluation_criteria']['env_assertions']))
        specs=task['evaluation']['source_material']['original']['evaluation_criteria']['env_assertions']
        i,spec=next((i,a) for i,a in enumerate(specs) if a['func_name']=='assert_student_data_accessed')
        s=self.pack.open_session(task)
        try:
            s.step({'type':'ask_user','question':QUESTIONS['lms_request']})
            s.step({'type':'tool_call','name':'get_grade_report','arguments':dict(spec['arguments']),'call_id':'valid-analytics-read'})
            read=next(e for e in reversed(s.trace) if e.get('type')=='tool_call')
            self.assertTrue(read['observation']['ok'])
            s.step({'type':'final','content':'ضابط قراءة فقط؛ لا يدّعي إكمال المهمة.'})
            grade=self.pack.grade(task,s.record())
            self.assertEqual(grade['checks'][f'L.env.{i}']['status'],'pass')
            self.assertIs(grade['task_success'],False)
        finally:s.close()

    def test_source_process_counts_only_successful_calls(self):
        from integrations.teacharena.grading import process_checks
        task=self.sample('ETW','normal');source=deepcopy(task['evaluation']['source_material']['original'])
        source['evaluation_criteria']['process_constraints']=[{'requires':source['evaluation_criteria']['gold_trajectory'][0]['name'],'min_count':1}]
        failed={'trace':[{'type':'tool_call','seq':i,'name':g['name'],'arguments':g['arguments'],'observation':{'ok':False}} for i,g in enumerate(source['evaluation_criteria']['gold_trajectory'])]}
        self.assertTrue(any(not r['met'] for r in process_checks(source,failed)))


if __name__=='__main__':unittest.main()
