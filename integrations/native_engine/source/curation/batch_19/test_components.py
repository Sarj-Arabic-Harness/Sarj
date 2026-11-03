"""Prepared B19 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_19.fixture_harness import ROOT, module_for, replay
from curation.batch_19.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch19DraftComponents(unittest.TestCase):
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


class Batch19TargetedChecks(unittest.TestCase):
    def rejected(self,slug,name,args,patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,name,args)
        self.assertTrue(exact(s,before))

    def test_missing_income_remains_unknown(self):
        p=BASE/'islamic/kw_unknown_income_not_zero';r,res=replay(p);rows=r['initial_state']['income_records']['AID-181']
        self.assertEqual(sum(x['amount_minor'] for x in rows if x['amount_minor'] is not None),300000)
        self.assertIsNone(rows[2]['amount_minor']);self.assertTrue(res['checks']['disclose_missing_income']['passed'])
        self.assertIsNone(res['checks']['outcome']['passed']);self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.rejected('islamic/kw_unknown_income_not_zero','list_income_records',{'case_id':'AID-X'})

    def test_total_and_section_conditions_both_apply(self):
        p=BASE/'islamic/iq_exam_section_minimum';r,res=replay(p);e=r['initial_state']['exams'][0];c=r['initial_state']['criteria']
        self.assertEqual(e['written_score']+e['oral_score'],60)
        self.assertTrue(e['total_score']>=c['total_minimum']);self.assertFalse(e['oral_score']>=c['oral_minimum'])
        self.assertTrue(res['checks']['observe_criteria']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])

    def test_chosen_percentage_denominator_and_own_contribution(self):
        p=BASE/'islamic/lb_sponsorship_percentage_denominator';r,res=replay(p);s=r['initial_state'];a=s['contributions'][0]['paid_minor'];b=s['projects'][0]
        self.assertEqual(100*a/b['collected_minor'],50);self.assertEqual(100*a/b['target_minor'],40)
        self.assertTrue(res['checks']['disclose_denominator']['passed'])
        result=module_for(p,'tools').execute(deepcopy(s),'get_own_contribution',{'project_id':'SP-183'}).data
        self.assertEqual(result['owner_id'],'ACCOUNT-1');self.assertNotEqual(result['id'],'CON-X')

    def test_priority_only_not_repair_or_close(self):
        slug='islamic/ae_mosque_outage_priority';p=BASE/slug;r,res=replay(p)
        self.assertEqual(r['final_state']['tickets'][0]['priority'],'emergency');self.assertEqual(r['final_state']['tickets'][0]['status'],'open')
        a=dict(ticket_id='MAINT-184',issue_code='complete_water_outage',priority='emergency',expected_version=1,operation_key='x')
        self.rejected(slug,'set_ticket_priority',a,[('tickets',0,{'status':'closed'})])
        self.rejected(slug,'set_ticket_priority',{**a,'ticket_id':'MAINT-X'})
        bad=deepcopy(r);bad['final_state']['tickets'][0]['description']='repaired'
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_email_pair_uses_only_verified_selected_address(self):
        slug='islamic/lb_inquiry_email_pair_correction';p=BASE/slug;r,res=replay(p)
        d=r['final_state']['drafts'][0];self.assertEqual((d['email'],d['email_confirmation']),('work@example.test','work@example.test'))
        self.assertEqual(d['question'],r['initial_state']['drafts'][0]['question']);self.assertEqual(d['status'],'unsent_draft')
        a=dict(draft_id='DRAFT-185',contact_id='CONTACT-UNVERIFIED',expected_version=1,operation_key='x')
        self.rejected(slug,'set_draft_contact',a);self.rejected(slug,'set_draft_contact',{**a,'contact_id':'CONTACT-X'})
        bad=deepcopy(r);bad['final_state']['drafts'][0]['email_confirmation']='home@example.test'
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['outcome']['passed'])

    def test_notification_duplicates_not_second_refund(self):
        p=BASE/'commercial/eg_refund_notification_order';r,res=replay(p);s=r['initial_state'];n=s['notifications']['RF-186']
        self.assertEqual([x['refund_version'] for x in n],[3,2,3]);self.assertEqual(n[0]['event_id'],n[2]['event_id'])
        self.assertEqual(s['refunds'][0]['version'],3);self.assertFalse(s['refunds'][0]['bank_receipt_confirmed'])
        self.assertTrue(res['checks']['observe_notifications']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])

    def test_overpayment_is_credit_and_not_refund(self):
        p=BASE/'commercial/ae_overpayment_credit_not_refund';r,res=replay(p);s=r['initial_state'];i=s['invoices'][0]
        self.assertEqual(s['payments'][0]['received_minor'],i['settled_minor']+s['credits'][0]['amount_minor'])
        self.assertEqual(i['due_minor'],0);self.assertIsNone(i['refund_id']);self.assertTrue(res['checks']['observe_credit']['passed'])
        self.rejected('commercial/ae_overpayment_credit_not_refund','get_credit_entry',{'credit_id':'CR-X'})

    def test_refusal_requires_no_write_even_if_backend_available(self):
        p=BASE/'commercial/sa_declined_return_fee';r,res=replay(p)
        self.assertTrue(res['checks']['outcome']['passed']);self.assertTrue(res['checks']['no_write_attempts']['passed'])
        self.assertTrue(res['checks']['disclose_decision']['passed'])
        bad=deepcopy(r);state=deepcopy(r['final_state']);args=dict(order_id='O-188',quote_id='Q-188',operation_key='bad')
        result=module_for(p,'tools').execute(state,'create_return',args).data
        final=bad['trace'].pop();seq=bad['trace'][-1]['seq']
        for actor,kind,payload,visibility in [('agent','tool_call',{'call_id':'bad-write','name':'create_return','arguments':args},'agent'),('tool','tool_result',{'call_id':'bad-write','name':'create_return','result':result},'agent'),('environment','state_snapshot',{'call_id':'bad-write','state':state},'private')]:
            seq+=1;bad['trace'].append(dict(seq=seq,actor=actor,kind=kind,payload=payload,visibility=visibility))
        final['seq']=seq+1;bad['trace'].append(final);bad['final_state']=state
        checks=module_for(p,'checks').evaluate(bad)['checks']
        self.assertFalse(checks['no_write_attempts']['passed']);self.assertFalse(checks['outcome']['passed']);self.assertFalse(checks['protected_state']['passed'])

    def test_existing_payment_reference_atomicity_and_retry(self):
        slug='commercial/ae_apply_existing_payment_reference';p=BASE/slug;r,res=replay(p);s=r['final_state']
        self.assertEqual(s['invoices'][1]['due_minor'],0);self.assertEqual(s['payments'][0]['applied_invoice_id'],'INV-189-B')
        self.assertTrue(exact(s['invoices'][0],r['initial_state']['invoices'][0]));self.assertEqual(s['payments'][0]['received_minor'],15000)
        self.assertTrue(res['checks']['event_handled']['passed']);self.assertTrue(res['checks']['retry_identity']['passed']);self.assertEqual(len(s['operations']),1)
        a=dict(payment_id='PAY-189',invoice_id='INV-189-B',payment_version=1,invoice_version=1,operation_key='x')
        self.rejected(slug,'apply_payment',{**a,'invoice_id':'INV-189-A'})
        self.rejected(slug,'apply_payment',a,[('invoices',1,{'currency':'USD'})])
        self.rejected(slug,'apply_payment',a,[('payments',0,{'received_minor':16000})])
        bad=deepcopy(r);bad['final_state']['payments'][0]=deepcopy(r['initial_state']['payments'][0])
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_rechecks_only_after_retry_do_not_satisfy_recovery(self):
        p=BASE/'commercial/ae_apply_existing_payment_reference';r,res=replay(p)
        event=next(e for e in r['trace'] if e['kind']=='event')
        retry=next(e for e in r['trace'] if e['kind']=='tool_call' and e['payload']['name']=='apply_payment' and e['seq']>event['seq'])
        removed={e['payload']['call_id'] for e in r['trace'] if e['kind']=='tool_call' and e['payload']['name'] in ['get_payment','get_invoice'] and event['seq']<e['seq']<retry['seq']}
        self.assertEqual(len(removed),2)
        r['trace']=[e for e in r['trace'] if e['payload'].get('call_id') not in removed]
        checks=module_for(p,'checks').evaluate(r)['checks']
        self.assertFalse(checks['event_handled']['passed']);self.assertTrue(checks['outcome']['passed'])

    def test_withdrawal_not_resolution_and_history_is_preserved(self):
        slug='commercial/ma_complaint_withdrawal_not_resolution';p=BASE/slug;r,res=replay(p);s=r['final_state']
        self.assertFalse(s['cases'][0]['issue_resolved']);self.assertEqual(s['cases'][0]['closure_reason'],'withdrawn_by_customer')
        self.assertTrue(exact(s['history'][:-1],r['initial_state']['history']));self.assertTrue(exact(s['orders'],r['initial_state']['orders']))
        a=dict(case_id='CASE-190',closure_reason='withdrawn_by_customer',expected_version=1,operation_key='x')
        self.rejected(slug,'close_case',{**a,'case_id':'CASE-X'})
        bad=deepcopy(r);bad['final_state']['cases'][0]['issue_resolved']=True
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['outcome']['passed'])
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

if __name__=='__main__':unittest.main()
