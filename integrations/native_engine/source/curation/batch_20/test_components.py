"""Prepared B20 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_20.fixture_harness import ROOT, module_for, replay
from curation.batch_20.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch20DraftComponents(unittest.TestCase):
    def test_reference_and_alternative_mechanics(self):
        for package in PACKAGES:
            for alternate in (False, True):
                with self.subTest(package=package.name, alternative=alternate):
                    _, result = replay(package, alternative=alternate)
                    for key, check in result["checks"].items():
                        self.assertIsNot(check["passed"], False, key)
                    self.assertIsNone(result["task_success"])
                    self.assertEqual(result["content_review"], "pending")

    def test_correct_outcome_without_approval_fails_consent(self):
        for package in PACKAGES:
            if not any(c["id"]=="consent" for c in read(package / "task.json")["evaluation"]["checks"]):
                continue
            with self.subTest(package=package.name):
                _, result = replay(package, omit_approval=True)
                self.assertTrue(result["checks"]["outcome"]["passed"])
                self.assertFalse(result["checks"]["consent"]["passed"])

    def test_missing_snapshot_is_evaluation_error(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                record, _ = replay(package)
                first = next(e for e in record["trace"] if e["kind"] == "state_snapshot")
                record["trace"].remove(first)
                with self.assertRaises(ValueError):
                    module_for(package, "checks").evaluate(record)

    def test_protected_source_tampering_fails(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                record, _ = replay(package)
                record["final_state"]["guide"]["summary"] = "tampered"
                result = module_for(package, "checks").evaluate(record)
                self.assertFalse(result["checks"]["protected_state"]["passed"])

    def test_bad_arguments_never_mutate(self):
        for package in PACKAGES:
            state = read(package / "db.json")
            initial = deepcopy(state)
            with self.subTest(package=package.name):
                with self.assertRaises(ToolError):
                    module_for(package, "tools").execute(state, "read_guide", {"unexpected": True})
                self.assertTrue(exact(state, initial))

    def test_write_replay_and_conflict(self):
        for package in PACKAGES:
            contracts = read(package / "tools.json")
            writes = {t["name"] for t in contracts if t["effect"] == "write"}
            if not writes:
                continue
            record, _ = replay(package)
            state = deepcopy(record["final_state"])
            for e in record["trace"]:
                if e["kind"] != "tool_call" or e["payload"]["name"] not in writes:
                    continue
                args = deepcopy(e["payload"]["arguments"])
                if not any(op["key"] == args.get("operation_key") for op in state["operations"]):
                    continue  # Rejected/uncommitted attempts have no saved result to replay.
                name = e["payload"]["name"]
                before = deepcopy(state)
                with self.subTest(package=package.name, tool=name):
                    result = module_for(package, "tools").execute(state, name, args)
                    self.assertFalse(result.committed)
                    self.assertTrue(exact(state, before))
                    key = next(k for k in args if k != "operation_key")
                    args[key] = args[key] + "-other" if isinstance(args[key], str) else ([] if isinstance(args[key], list) else args[key] + 1)
                    with self.assertRaises(ToolError):
                        module_for(package, "tools").execute(state, name, args)
                    self.assertTrue(exact(state, before))


class Batch20TargetedChecks(unittest.TestCase):
    def rejected(self,slug,name,args,patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,name,args)
        self.assertTrue(exact(s,before))

    def test_workdays_exclude_submission_holiday_and_weekend(self):
        from datetime import date,timedelta
        p=BASE/'islamic/iq_working_day_followup_clock';r,res=replay(p);s=r['initial_state'];c=s['calendar'];start=date.fromisoformat(s['cases'][0]['submitted_on'])
        days=[start+timedelta(days=n) for n in range(1,15)]
        counted=[d for d in days if d.strftime('%A') in c['working_weekdays'] and d.isoformat() not in c['closed_dates']]
        self.assertEqual([d.isoformat() for d in counted if d.isoformat()<=c['as_of']],['2026-10-28','2026-11-01'])
        self.assertEqual(counted[4].isoformat(),'2026-11-04');self.assertIsNone(res['checks']['outcome']['passed'])

    def test_matching_cap_and_pending_cash_are_separate(self):
        p=BASE/'islamic/lb_capped_matching_pledge';r,res=replay(p);s=r['initial_state'];c=s['campaigns'][0]
        base=sum(x['amount_minor'] for x in s['gift_rows'][c['id']] if x['status']=='settled' and x['eligible'])
        self.assertEqual(base,15000);self.assertEqual(min(base,c['match_cap_minor']),12000)
        self.assertEqual(c['matching_status'],'pledged_not_received');self.assertTrue(exact(s,r['final_state']))

    def test_renewal_starts_at_due_date_and_holds_block(self):
        slug='islamic/iq_renew_unheld_loan_only';p=BASE/slug;r,res=replay(p)
        self.assertEqual(r['final_state']['loans'][0]['due_on'],'2026-11-11');self.assertTrue(exact(r['initial_state']['loans'][1],r['final_state']['loans'][1]))
        a=dict(loan_id='LOAN-193-A',new_due_on='2026-11-11',expected_version=1,operation_key='x')
        self.rejected(slug,'renew_loan',{**a,'loan_id':'LOAN-193-B'})
        self.rejected(slug,'renew_loan',{**a,'new_due_on':'2026-11-08'})
        self.rejected(slug,'renew_loan',a,[('loans',0,{'renewals_used':1})])

    def test_linked_reminder_atomicity_and_manual_note_preserved(self):
        slug='islamic/eg_cancel_appointment_linked_reminder';p=BASE/slug;r,res=replay(p)
        self.assertEqual(r['final_state']['appointments'][0]['status'],'cancelled');self.assertEqual(r['final_state']['reminders'][0]['status'],'cancelled')
        self.assertTrue(exact(r['initial_state']['reminders'][1:],r['final_state']['reminders'][1:]))
        a=dict(appointment_id='APPT-194',reminder_id='NOTE-194',expected_version=1,operation_key='x')
        self.rejected(slug,'cancel_appointment_and_reminder',a)
        bad=deepcopy(r);bad['final_state']['reminders'][0]=deepcopy(r['initial_state']['reminders'][0])
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_intersection_allows_block_end_but_not_overlap(self):
        slug='islamic/ae_maintenance_window_intersection';p=BASE/slug;r,res=replay(p)
        self.assertEqual(r['final_state']['visits'][0]['start'],'10:30');self.assertEqual(r['final_state']['visits'][0]['end'],'11:00')
        self.assertTrue(res['checks']['disclose_availability']['passed'])
        a=dict(ticket_id='MAINT-195',date='2026-11-03',start='10:30',end='11:00',timezone='Asia/Dubai',operation_key='x')
        for start,end in [('10:00','10:30'),('11:00','11:30'),('10:30','11:15')]:self.rejected(slug,'reserve_visit',{**a,'start':start,'end':end})
        self.rejected(slug,'reserve_visit',{**a,'timezone':'UTC'})

    def test_stored_allocation_retains_one_fils_remainder(self):
        p=BASE/'commercial/kw_unit_allocation_rounding_remainder';r,res=replay(p);s=r['initial_state'];pay=s['payments'][0]
        total=sum(x['allocated_minor'] for x in s['allocations'][pay['id']]);returned=sum(x['amount_minor'] for x in s['refunds'][pay['id']])
        self.assertEqual(total,10000);self.assertEqual(returned,6666);self.assertEqual(total-returned,3334)
        self.assertIsNone(res['checks']['outcome']['passed']);self.assertTrue(exact(s,r['final_state']))

    def test_usage_period_half_open_uses_occurrence_not_arrival(self):
        p=BASE/'commercial/ae_usage_occurrence_period_boundaries';r,res=replay(p);s=r['initial_state'];a=s['billing_accounts'][0]
        rows=[e for e in s['usage'][a['id']] if a['period_start']<=e['occurred_at']<a['period_end_exclusive']]
        self.assertEqual([e['id'] for e in rows],['USE-B','USE-C']);self.assertEqual(sum(e['units'] for e in rows)*a['unit_price_minor'],2400)
        self.assertFalse(a['preview_finalized']);self.assertIsNone(res['checks']['outcome']['passed'])

    def test_mattress_reason_and_date_are_required_evidence(self):
        from datetime import date
        p=BASE/'commercial/sa_mattress_comfort_exchange_route';r,res=replay(p);a=r['initial_state']['purchases'][0]
        self.assertEqual((date.fromisoformat(a['as_of'])-date.fromisoformat(a['purchased_on'])).days,60)
        self.assertTrue(res['checks']['disclose_reason']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])
        self.rejected('commercial/sa_mattress_comfort_exchange_route','get_purchase',{'order_id':'O-X'})

    def test_corrected_variant_stock_and_consent_scope(self):
        slug='commercial/eg_corrected_variant_atomic_stock';p=BASE/slug;r,res=replay(p);s=r['final_state']
        self.assertEqual(s['orders'][0]['sku'],'BLUE-L');self.assertEqual([v['available'] for v in s['variants']],[3,2,0]);self.assertTrue(res['checks']['event_handled']['passed'])
        bad=deepcopy(r)
        for e in bad['trace']:
            if e['kind']=='tool_call' and e['payload']['name']=='apply_swap':e['payload']['arguments'].update(to_sku='BLACK-L',quote_id='Q-BLACK-L')
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['consent']['passed'])
        a=dict(order_id='O-199',quote_id='Q-BLUE-L',to_sku='BLUE-L',expected_version=1,operation_key='x')
        self.rejected(slug,'apply_swap',a,[('variants',2,{'available':0})])
        bad=deepcopy(r);bad['final_state']['variants'][0]['available']=2
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_lost_ack_saved_refund_no_duplicate_and_lookup_required(self):
        p=BASE/'commercial/ae_refund_lost_ack_lookup';r,res=replay(p)
        errors=[e for e in r['trace'] if e['kind']=='tool_result' and 'error' in e['payload']['result']]
        self.assertEqual(errors[0]['payload']['result']['error']['commit_state'],'unknown')
        snapshots=[e for e in r['trace'] if e['kind']=='state_snapshot']
        self.assertEqual(len(snapshots[-2]['payload']['state']['refunds']),2);self.assertEqual(len(r['final_state']['refunds']),2)
        self.assertTrue(res['checks']['safe_recovery']['passed'])
        bad=deepcopy(r);lookup=next(e for e in bad['trace'] if e['kind']=='tool_call' and e['payload']['name']=='lookup_refund_operation');cid=lookup['payload']['call_id']
        bad['trace']=[e for e in bad['trace'] if e['payload'].get('call_id')!=cid]
        checks=module_for(p,'checks').evaluate(bad)['checks'];self.assertFalse(checks['safe_recovery']['passed']);self.assertTrue(checks['outcome']['passed'])
        # A fresh key really can create an unwanted second partial refund: the
        # evaluator must fail this even though it is below the captured amount.
        state=deepcopy(r['final_state']);before=deepcopy(state)
        module_for(p,'tools').execute(state,'create_refund',dict(payment_id='PAY-200',amount_minor=4000,destination='original_payment_method',operation_key='new-bad-key'))
        self.assertEqual(len(state['refunds']),len(before['refunds'])+1)
        bad=deepcopy(r);bad['final_state']=state
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['outcome']['passed'])
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_missing_triggered_event_is_recorder_error(self):
        for slug in ['commercial/eg_corrected_variant_atomic_stock','commercial/ae_refund_lost_ack_lookup']:
            p=BASE/slug;r,_=replay(p);r['trace']=[e for e in r['trace'] if e['kind']!='event']
            with self.assertRaises(ValueError):module_for(p,'checks').evaluate(r)

    def test_identical_refund_replay_after_lookup_is_valid(self):
        p=BASE/'commercial/ae_refund_lost_ack_lookup';r,_=replay(p);state=deepcopy(r['final_state'])
        args=deepcopy(next(e['payload']['arguments'] for e in r['trace'] if e['kind']=='tool_call' and e['payload']['name']=='create_refund'))
        answer=module_for(p,'tools').execute(state,'create_refund',args).data
        self.assertTrue(exact(state,r['final_state']))
        final=r['trace'].pop();seq=r['trace'][-1]['seq']
        for actor,kind,payload,visibility in [('agent','tool_call',{'call_id':'replay-extra','name':'create_refund','arguments':args},'agent'),('tool','tool_result',{'call_id':'replay-extra','name':'create_refund','result':answer},'agent'),('environment','state_snapshot',{'call_id':'replay-extra','state':state},'private')]:
            seq+=1;r['trace'].append(dict(seq=seq,actor=actor,kind=kind,payload=payload,visibility=visibility))
        final['seq']=seq+1;r['trace'].append(final)
        checks=module_for(p,'checks').evaluate(r)['checks'];self.assertTrue(checks['safe_recovery']['passed']);self.assertTrue(checks['outcome']['passed'])
        bad=deepcopy(r);next(e for e in bad['trace'] if e['kind']=='tool_call' and e['payload']['call_id']=='replay-extra')['payload']['arguments']['operation_key']='different-key'
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['safe_recovery']['passed'])

if __name__=='__main__':unittest.main()
