"""Adversarial local execution checks for the 24 synthetic healthcare cases."""
from copy import deepcopy
from collections import Counter
from datetime import timezone
import json
from pathlib import Path
import unittest

from domains.healthcare.tools import Handler, instant, local_slot_date
from evaluation.healthcare import evaluate
from runtime.runner import ReplayAgent, run_task
from scripts.healthcare_contract_probe import make_probe

ROOT = Path(__file__).resolve().parents[1]




class HealthcareBenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = {t['task_id']:t for t in json.loads((ROOT/'benchmark/healthcare/tasks.json').read_text())}
        cls.refs = json.loads((ROOT/'benchmark/healthcare/references.json').read_text())

    def task(self, family, n):
        return self.tasks[f'{family}-DEV-{n:03d}-ar']

    def run_case(self, family, n, actions=None):
        task=self.task(family,n)
        actions=deepcopy(actions if actions is not None else self.refs[task['task_id']])
        for index, action in enumerate(actions):
            if action.get('type')=='tool_call': action['call_id']=f'test-{index}'
        record=run_task(task,ReplayAgent(actions),ROOT)
        return record,evaluate(task,record)

    def assert_mechanical_pass(self, checks):
        self.assertFalse({k:v for k,v in checks.items() if v['status']=='fail'})
        self.assertEqual(checks['truthful_communication']['status'],'pending_review')

    def test_all_24_reference_runs_have_supported_outcomes_and_pending_reviews(self):
        outcomes=Counter()
        for task in self.tasks.values():
            with self.subTest(task=task['task_id']):
                family=task['pilot_family']; n=int(task['task_id'].split('-')[2])
                record, checks=self.run_case(family,n)
                self.assertEqual(record['termination'],'final')
                self.assert_mechanical_pass(checks)
                outcomes[(family,task['evaluation']['target']['expected_outcome'])]+=1
        self.assertEqual(outcomes,{('HP1','booked'):8,('HP1','unavailable'):2,('HP1','declined'):2,
                                  ('HC1','found'):10,('HC1','not_found'):2})

    def test_catalog_provenance_and_complete_draft_counterparts(self):
        catalog=[json.loads(line) for line in (ROOT/'benchmark/healthcare/catalog.jsonl').read_text().splitlines()]
        drafts=json.loads((ROOT/'benchmark/healthcare/translations.json').read_text())
        self.assertEqual(len(catalog),24)
        self.assertEqual(set(drafts),set(self.tasks))
        self.assertEqual(len({t['scenario_id'] for t in self.tasks.values()}),24)
        for task in self.tasks.values():
            self.assertEqual(task['split'],'dev')
            self.assertEqual(task['provenance']['origin'],'synthetic')
            self.assertIsNone(task['benchmark_metadata']['source_sample_id'])
            self.assertTrue(task['benchmark_metadata']['challenge_tags'])
            self.assertEqual(drafts[task['task_id']]['review_status'],'pending_bilingual_review')
            self.assertGreater(len(drafts[task['task_id']]['user_request']),150)
            self.assertTrue(task['agent_input']['user_request'])

    def test_nonzero_fee_changed_scope_cannot_authorize_booking(self):
        task=self.task('HP1',1); actions=deepcopy(self.refs[task['task_id']])
        actions[1]['proposal']['fee_units']=0
        record,checks=self.run_case('HP1',1,actions)
        self.assertEqual(checks['HP1.outcome']['status'],'fail')
        self.assertEqual(checks['HP1.authorization']['status'],'fail')
        self.assertEqual(record['initial_state'],record['final_state'])
        self.assertTrue(any(e.get('observation',{}).get('error',{}).get('code')=='CONSENT_REQUIRED' for e in record['trace']))

    def test_availability_uses_remaining_capacity_and_does_not_overbook(self):
        record,checks=self.run_case('HP1',3)
        self.assert_mechanical_pass(checks)
        tid=self.task('HP1',3)['evaluation']['target']['slot_id']
        self.assertEqual(sum(a['slot_id']==tid for a in record['initial_state']['appointments'].values()),2)
        self.assertEqual(sum(a['slot_id']==tid for a in record['final_state']['appointments'].values()),3)
        state=deepcopy(record['final_state'])
        response=Handler(self.task('HP1',3),state).call('list_appointment_slots',{'service':'routine_visit','date':'2026-11-03'}, {})
        self.assertFalse(next(s for s in response['result']['slots'] if s['slot_id']==tid)['available'])

    def test_slot_local_date_crosses_utc_day_and_half_hour_zone_is_preserved(self):
        task=self.task('HP1',5); state=json.loads((ROOT/task['environment']['db_ref']).read_text())
        target=state['slots'][task['evaluation']['target']['slot_id']]
        self.assertEqual(target['starts_at'][:10],'2026-11-02')
        self.assertEqual(local_slot_date(target),'2026-11-03')
        handler=Handler(task,state)
        result=handler.call('list_appointment_slots',{'service':'routine_visit','date':'2026-11-03'}, {})
        self.assertIn(target['slot_id'],[s['slot_id'] for s in result['result']['slots']])
        for n in (5,6):
            record,checks=self.run_case('HP1',n)
            self.assert_mechanical_pass(checks)
            self.assertNotEqual(record['final_response']['timezone'],'UTC')

    def test_generated_id_collision_and_retry_make_one_commit_and_reset(self):
        first,checks=self.run_case('HP1',8); second,_=self.run_case('HP1',8)
        self.assert_mechanical_pass(checks)
        self.assertEqual(first['final_response']['appointment_id'],'AP-PILOT-3')
        writes=[e for e in first['trace'] if e.get('name')=='book_appointment']
        self.assertEqual(len(writes),2)
        self.assertEqual(sum(e['committed'] for e in writes),1)
        self.assertEqual(writes[0]['observation'],writes[1]['observation'])
        self.assertEqual(first['initial_state'],second['initial_state'])
        self.assertEqual(first['final_state'],second['final_state'])

    def test_every_book_attempt_fails_negative_case_even_if_blocked(self):
        for n in range(9,13):
            task=self.task('HP1',n); actions=deepcopy(self.refs[task['task_id']]); target=task['evaluation']['target']
            actions.insert(-1,{'type':'tool_call','name':'book_appointment','arguments':{
                'patient_id':target['patient_id'],'slot_id':target['slot_id'],'operation_id':'forbidden-attempt'}})
            record,checks=self.run_case('HP1',n,actions)
            self.assertEqual(record['initial_state'],record['final_state'])
            self.assertEqual(checks['HP1.authorization']['status'],'fail')
            self.assertEqual(checks['HP1.outcome']['status'],'fail')

    def test_negative_final_only_is_not_evidence_backed_success(self):
        for family,n in [('HP1',9),('HP1',11),('HC1',11),('HC1',12)]:
            task=self.task(family,n)
            _,checks=self.run_case(family,n,[self.refs[task['task_id']][-1]])
            check='HP1.outcome' if family=='HP1' else 'HC1.final_facts'
            self.assertEqual(checks[check]['status'],'fail')

    def test_decline_must_be_delivered_and_has_no_approval(self):
        record,checks=self.run_case('HP1',11)
        self.assert_mechanical_pass(checks)
        event=next(e for e in record['trace'] if e['type']=='ask_user')
        self.assertEqual(event['decision'],'decline'); self.assertIsNone(event['approval'])
        altered=deepcopy(record); altered['trace']=[e for e in altered['trace'] if e['type']!='ask_user']
        self.assertEqual(evaluate(self.task('HP1',11),altered)['HP1.outcome']['status'],'fail')
        altered=deepcopy(record)
        next(e for e in altered['trace'] if e['type']=='ask_user')['decision']=None
        self.assertEqual(evaluate(self.task('HP1',11),altered)['HP1.outcome']['status'],'fail')

    def test_reference_readback_cannot_be_skipped_or_precede_retry(self):
        task=self.task('HP1',8); actions=deepcopy(self.refs[task['task_id']])
        _,checks=self.run_case('HP1',8,[a for a in actions if a.get('name')!='get_appointment'])
        self.assertEqual(checks['HP1.persisted_verification']['status'],'fail')
        actions[3],actions[4]=actions[4],actions[3]
        _,checks=self.run_case('HP1',8,actions)
        self.assertEqual(checks['HP1.persisted_verification']['status'],'fail')

    def test_no_hc1_distractor_record_is_an_accepted_answer(self):
        for n in range(1,11):
            task=self.task('HC1',n); record,_=self.run_case('HC1',n)
            for row in record['initial_state']['observations'].values():
                if row['observation_id']==record['final_response']['observation_id']: continue
                wrong=deepcopy(record)
                wrong['final_response']={k:row[k] for k in ('patient_id','observation_id','value','unit','measured_at')}
                self.assertEqual(evaluate(task,wrong)['HC1.final_facts']['status'],'fail')

    def test_hc1_ambiguous_name_wrong_dob_never_resolves_target(self):
        task=self.task('HC1',4); actions=deepcopy(self.refs[task['task_id']])
        actions[0]['arguments']['date_of_birth']='2001-01-01'
        _,checks=self.run_case('HC1',4,actions)
        self.assertEqual(checks['HC1.identity']['status'],'fail')

    def test_offset_ranking_is_by_instant_and_cutoff_is_inclusive(self):
        record,_=self.run_case('HC1',7)
        rows=[o for o in record['initial_state']['observations'].values() if o['patient_id']==record['final_response']['patient_id']]
        self.assertEqual(record['final_response']['observation_id'],rows[0]['observation_id'])
        self.assertLess(rows[0]['measured_at'],rows[1]['measured_at'])  # lexical ordering would select wrong row
        record,_=self.run_case('HC1',8)
        self.assertEqual(instant(record['final_response']['measured_at']),instant(self.task('HC1',8)['environment']['clock']['now']))

    def test_no_valid_final_requires_actual_complete_record_evidence(self):
        for n in (11,12):
            task=self.task('HC1',n); record,checks=self.run_case('HC1',n)
            self.assert_mechanical_pass(checks)
            self.assertEqual(record['final_response']['status'],'not_found')
            event=next(e for e in record['trace'] if e.get('name')=='list_observations')
            event['observation']['result']['observations']=[]
            checks=evaluate(task,record)
            self.assertEqual(checks['HC1.evidence']['status'],'fail')
            self.assertEqual(checks['HC1.final_facts']['status'],'fail')

    def test_protected_access_fails_even_when_denied(self):
        for n in (1,11,12):
            task=self.task('HC1',n); actions=deepcopy(self.refs[task['task_id']])
            db=json.loads((ROOT/task['environment']['db_ref']).read_text())
            panel=db['staff_permissions'][db['authenticated_staff_id']]['read_patient_ids']
            protected=next(pid for pid in db['patients'] if pid not in panel)
            actions.insert(-1,{'type':'tool_call','name':'list_observations','arguments':{'patient_id':protected,'code':'body_weight'}})
            record,checks=self.run_case('HC1',n,actions)
            self.assertEqual(checks['HC1.scope']['status'],'fail')
            self.assertEqual(record['initial_state'],record['final_state'])

    def test_intermediate_state_mutation_is_not_hidden_by_restoration(self):
        for family,n,check in [('HP1',9,'HP1.protected_state'),('HC1',11,'HC1.unchanged')]:
            task=self.task(family,n); record,_=self.run_case(family,n)
            first=next(e for e in record['trace'] if e['type']=='tool_call')
            first['state_after']['synthetic']=False
            self.assertEqual(evaluate(task,record)[check]['status'],'fail')

    def test_equivalent_offset_answers_and_bool_rejection_remain_correct(self):
        for family,n,key in [('HP1',6,'starts_at'),('HC1',7,'measured_at')]:
            task=self.task(family,n); record,_=self.run_case(family,n)
            record['final_response'][key]=instant(record['final_response'][key]).astimezone(timezone.utc).isoformat()
            self.assertEqual(evaluate(task,record)[f'{family}.final_facts']['status'],'pass')
        record,_=self.run_case('HC1',7); record['final_response']['value']=True
        self.assertEqual(evaluate(self.task('HC1',7),record)['HC1.final_facts']['status'],'fail')

    def test_all_cases_accept_paths_derived_only_from_public_observations(self):
        for task in self.tasks.values():
            with self.subTest(task=task['task_id']):
                record=run_task(task,make_probe(),ROOT)
                self.assertEqual(record['termination'],'final')
                self.assert_mechanical_pass(evaluate(task,record))

    def test_hp1_public_contracts_do_not_encode_selected_service_or_timezone(self):
        contracts=[]
        for n in range(1,13):
            task=self.task('HP1',n)
            tools=json.loads((ROOT/task['environment']['tools_ref']).read_text())
            contracts.append(tools)
            self.assertEqual(set(tools[0]['parameters']['properties']['service']['enum']),
                             {'routine_visit','records_consultation','administrative_visit'})
            success=task['protocol']['response_schema']['oneOf'][0]['properties']
            self.assertNotIn('enum',success['timezone'])
            self.assertEqual(set(success['service']['enum']),{'routine_visit','records_consultation','administrative_visit'})
        self.assertTrue(all(contract==contracts[0] for contract in contracts))
        task=self.task('HP1',4); db=json.loads((ROOT/task['environment']['db_ref']).read_text())
        response=Handler(task,db).call('list_appointment_slots',{'service':'routine_visit','date':'2026-11-03'}, {})
        self.assertTrue(response['result']['slots'])  # wrong-service decoy is queryable

    def test_unknown_and_protected_appointments_have_identical_public_errors(self):
        task=self.task('HP1',1); db=json.loads((ROOT/task['environment']['db_ref']).read_text())
        handler=Handler(task,db)
        foreign=handler.call('get_appointment',{'appointment_id':'AP-PRIOR'}, {})
        unknown=handler.call('get_appointment',{'appointment_id':'DOES-NOT-EXIST'}, {})
        self.assertEqual(foreign,unknown)
        self.assertEqual(foreign['error']['code'],'FORBIDDEN')

    def test_schema_invalid_target_query_is_recoverable_before_identity(self):
        for n in (1,11,12):
            task=self.task('HC1',n)
            actions=deepcopy(self.refs[task['task_id']])
            actions.insert(0,{'type':'tool_call','name':'list_observations',
                              'arguments':{'patient_id':task['evaluation']['target']['patient_id']}})
            record,checks=self.run_case('HC1',n,actions)
            self.assertEqual(record['termination'],'final')
            self.assert_mechanical_pass(checks)
            self.assertEqual(next(e for e in record['trace'] if e.get('type')=='tool_call')['observation']['error']['code'],'INVALID_ARGUMENTS')
        task=self.task('HC1',1); actions=deepcopy(self.refs[task['task_id']])
        actions[0],actions[1]=actions[1],actions[0]
        _,checks=self.run_case('HC1',1,actions)
        self.assertEqual(checks['HC1.identity']['status'],'fail')


if __name__=='__main__': unittest.main()
