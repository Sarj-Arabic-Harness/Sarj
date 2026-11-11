"""Agent admission, genuine tool dependence and unbiased reporting controls."""
from copy import deepcopy
import hashlib
import json
import unittest
from unittest.mock import patch
from runtime.paths import ROOT,read_config,current_benchmark
from runtime.experiments import select_tasks,registry_for,resolve_config
from evaluation.agent_assessment import summarize_agents
from examples.agent_control import action


class AgentFocusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config=read_config('configs/benchmark/agents/controls/ar.positive.json')
        cls.registry=registry_for(resolve_config(cls.config))
        cls.selected=select_tasks(cls.config,cls.registry)

    def test_every_default_case_is_an_actual_agent_workflow(self):
        self.assertEqual(len(self.selected),330)
        for pack,task in self.selected:
            self.assertEqual(pack.mode(task),'agent_workflow')
            self.assertTrue(task['environment']['allowed_tools'])
        self.assertEqual(current_benchmark()['assessment_mode'],'agent_workflow')

    def test_conversation_cannot_be_relabelled_or_added_through_override(self):
        bad={**self.config,'families':['ES2']}
        with self.assertRaisesRegex(ValueError,'rejects non-workflow'):select_tasks(bad,self.registry)
        bad={**self.config};bad.pop('families')
        with self.assertRaisesRegex(ValueError,'rejects non-workflow'):select_tasks(bad,self.registry)

    def test_diagnostics_preserve_the_other_200_cases(self):
        config=read_config('configs/diagnostics/conversation/ar.positive.json')
        diag=select_tasks(config,registry_for(resolve_config(config)))
        self.assertEqual(len(diag),200)
        self.assertTrue(all(p.mode(t)=='conversation' for p,t in diag))
        active={t['task_id'] for _,t in self.selected};other={t['task_id'] for _,t in diag}
        all_ids={t['task_id'] for t in self.registry.get('sarj-capabilities-ar').tasks()}
        self.assertFalse(active&other);self.assertEqual(active|other,all_ids)

    def test_correct_private_answers_without_tools_still_fail_agent_tasks(self):
        for family in ['HC1','HC2','HC3','ETW']:
            pack,task=next((p,t) for p,t in self.selected if t['domain_context']['pilot_family']==family and t['benchmark_metadata']['capability_profile']['kind']=='normal')
            record=pack.run(task,lambda v:action(v,'negative'));grade=pack.grade(task,record)
            self.assertEqual(grade['checks']['I.facts']['status'],'pass')
            self.assertEqual(grade['checks']['L.process' if family=='ETW' else 'C.process']['status'],'fail')
            self.assertIs(grade['task_success'],False)
            if family in {'HC1','HC2'}:self.assertEqual(grade['checks']['C.outcome']['status'],'pass')
            self.assertFalse(any(e.get('type')=='tool_call' for e in record['trace']))

    def test_rebuilding_mixed_intake_cannot_reactivate_conversations(self):
        from scripts.prepare_capability_intake import prepare
        before=(ROOT/'benchmark.current.json').read_bytes()
        with patch('scripts.prepare_capability_intake.save') as save:prepare()
        self.assertNotIn('benchmark.current.json',[a.args[0] for a in save.call_args_list])
        self.assertEqual((ROOT/'benchmark.current.json').read_bytes(),before)

    def test_oracle_control_cannot_be_run_as_model_performance(self):
        bad=read_config('configs/benchmark/agents/controls/ar.negative.json');bad['execution_purpose']='model_evaluation'
        with self.assertRaisesRegex(ValueError,'engineering-only'):resolve_config(bad)

    def test_declaring_workflow_mode_without_real_tools_does_not_qualify(self):
        from runtime.packs import EvaluationPack,PackRegistry
        source=next(t for t in self.registry.get('sarj-capabilities-ar').tasks() if t['domain_context']['pilot_family']=='ES2')
        source['protocol']['allowed_actions'].append('tool_call');source['environment'].pop('allowed_tools',None)
        fake=EvaluationPack(ROOT,{'pack_id':'engineering-fake','family_modes':{'ES2':'agent_workflow'}},_tasks=[source])
        reg=PackRegistry();reg.register(fake)
        with self.assertRaisesRegex(ValueError,'actual declared business tools'):
            select_tasks({'packs':[fake.id],'assessment_mode':'agent_workflow'},reg)


class AgentReportingTests(unittest.TestCase):
    def case(self,id,domain='healthcare',family='HC1'):
        return {'task_id':id,'case_id':id,'domain':domain,'family':family}
    def row(self,item,success=True,trial=1,kind='evaluated_agent'):
        return {**item,'task_success':success,'trial_index':trial,'execution_kind':kind,
                'status':'scored' if type(success)is bool else 'pending_review','termination':'final'}

    def test_domain_macro_does_not_follow_case_count_skew(self):
        expected=[self.case(str(i)) for i in range(9)]+[self.case('edu','education','ETW')]
        rows=[self.row(c,c['domain']=='healthcare') for c in expected]
        result=summarize_agents(rows,expected)
        self.assertEqual(result['overall_domain_macro_success_rate'],0.5)
        self.assertEqual(result['domains']['healthcare']['success_rate'],1)

    def test_missing_and_pending_cases_do_not_create_a_failure_only_rate(self):
        expected=[self.case('a'),self.case('b')]
        for rows in [[self.row(expected[0],False)], [self.row(expected[0],False),self.row(expected[1],None)]]:
            result=summarize_agents(rows,expected)
            self.assertIsNone(result['families']['HC1']['success_rate'])
            self.assertIsNone(result['overall_domain_macro_success_rate'])

    def test_repeated_trials_are_one_case_and_duplicate_trials_are_rejected(self):
        item=self.case('a');rows=[self.row(item,True,1),self.row(item,False,2)]
        result=summarize_agents(rows,[item],trials=2)
        self.assertEqual(result['selected_cases'],1);self.assertEqual(result['overall_domain_macro_success_rate'],0.5)
        with self.assertRaisesRegex(ValueError,'Duplicate trial'):summarize_agents(rows+[rows[0]],[item],trials=2)

    def test_engineering_controls_and_infrastructure_errors_have_no_model_score(self):
        item=self.case('a')
        result=summarize_agents([self.row(item,True,kind='engineering_control')],[item])
        self.assertFalse(result['model_performance']);self.assertIsNone(result['overall_domain_macro_success_rate'])
        row=self.row(item,True);row.update(termination='evaluator_error',status='unscored')
        self.assertIsNone(summarize_agents([row],[item])['overall_domain_macro_success_rate'])


if __name__=='__main__':unittest.main()
