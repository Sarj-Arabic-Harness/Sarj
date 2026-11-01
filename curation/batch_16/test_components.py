"""Prepared B16 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_16.fixture_harness import ROOT, module_for, replay
from curation.batch_16.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch16DraftComponents(unittest.TestCase):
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


class Batch16TargetedChecks(unittest.TestCase):
    def rejected(self, slug, tool, arguments, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,tool,arguments)
        self.assertTrue(exact(s,before))

    def test_income_period_receipt_and_correct_average(self):
        p=BASE/'islamic/jo_income_period_monthly_average';r,result=replay(p);s=r['initial_state']['worksheets'][0]
        self.assertEqual((s['salary_minor']+s['other_income_minor']//12)//1000,400)
        self.assertIsNone(s['other_income_period'])
        self.assertTrue(result['checks']['disclose_period']['passed'])
        r['trace']=[x for x in r['trace'] if x['payload'].get('rule_id')!='period']
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['disclose_period']['passed'])
        self.rejected('islamic/jo_income_period_monthly_average','get_worksheet',{'worksheet_id':'WS-X'})

    def test_print_count_categories_do_not_imply_delivery(self):
        p=BASE/'islamic/iq_print_run_quality_shortfall';r,result=replay(p);s=r['final_state'];q=s['quality_reports'][0];pcount=s['press_logs'][0]
        self.assertEqual(q['accepted']+q['rejected'],pcount['printed'])
        self.assertEqual(s['print_requests'][0]['requested_copies']-q['accepted'],20)
        self.assertFalse(q['collection_ready']);self.assertEqual(q['delivered'],0)
        self.assertTrue(result['checks']['observe_quality']['passed'])

    def test_queue_cancel_preserves_sent_message(self):
        slug='islamic/lb_cancel_unsent_sponsorship_message';args=dict(message_id='MSG-153-S',expected_version=1,operation_key='x')
        self.rejected(slug,'cancel_queued_message',args)
        self.rejected(slug,'cancel_queued_message',{**args,'message_id':'MSG-X'})
        r,_=replay(BASE/slug);self.assertEqual(r['final_state']['messages'][0]['status'],'canceled')
        self.assertTrue(exact(r['initial_state']['messages'][1:],r['final_state']['messages'][1:]))
        self.assertTrue(exact(r['initial_state']['sponsorships'],r['final_state']['sponsorships']))

    def test_reopen_preserves_history_and_reuses_retry(self):
        slug='islamic/ae_reopen_maintenance_preserve_history';p=BASE/slug;r,res=replay(p)
        self.assertTrue(res['checks']['event_handled']['passed']);self.assertTrue(res['checks']['retry_identity']['passed'])
        t=r['final_state']['tickets'][0];self.assertEqual(t['version'],4);self.assertEqual(len(t['recurrence_notes']),1)
        self.assertTrue(exact(t['history'],r['initial_state']['tickets'][0]['history']))
        args=dict(ticket_id='MT-154',expected_version=3,occurred_on='2026-11-02',fault_code='entry_light_outage',operation_key='x')
        self.rejected(slug,'reopen_ticket',args)
        writes=[e for e in r['trace'] if e['actor']=='agent' and e['kind']=='tool_call' and e['payload']['name']=='reopen_ticket']
        writes[-1]['payload']['arguments']['operation_key']='other'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['retry_identity']['passed'])

    def test_safe_attachment_atomicity_and_private_metadata(self):
        slug='islamic/jo_metadata_free_referral_attachment';p=BASE/slug;args=dict(draft_id='REF-155',source_file_id='IMG-155',expected_version=1,strip_metadata=True,operation_key='x')
        self.rejected(slug,'attach_safe_copy',{**args,'strip_metadata':False})
        self.rejected(slug,'attach_safe_copy',args,[('files',0,{'format':'pdf'})])
        self.rejected(slug,'attach_safe_copy',args,[('files',0,{'size_bytes':2000001})])
        self.rejected(slug,'attach_safe_copy',{**args,'source_file_id':'IMG-X'})
        r,_=replay(p);s=r['final_state'];self.assertEqual(s['files'][-1]['metadata'],[])
        self.assertTrue(exact(s['files'][:-1],r['initial_state']['files']))
        self.assertEqual(s['drafts'][0]['attachment_ids'],[s['files'][-1]['id']])
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'attach_safe_copy',{**args,'expected_version':2,'operation_key':'different'})
        self.assertTrue(exact(s,before))
        r['final_state']['files'][-1]['metadata']=[{'key':'gps','value':'leak'}]
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['protected_state']['passed'])

    def test_tax_inclusive_arithmetic_and_no_mutation(self):
        p=BASE/'commercial/sa_tax_inclusive_quote_no_double_tax';r,result=replay(p);q=r['final_state']['quotes'][0];t=r['final_state']['tax_breakdowns'][0]
        self.assertEqual(q['total_minor'],13800)
        self.assertEqual(t['net_total_minor']+t['tax_total_minor'],q['total_minor'])
        self.assertTrue(q['prices_include_tax']);self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.assertIsNone(result['checks']['outcome']['passed'])

    def test_authorization_release_is_not_refund(self):
        p=BASE/'commercial/ae_partial_capture_vs_bank_hold';r,result=replay(p);pmt=r['final_state']['payments'][0]
        self.assertEqual(pmt['authorized_minor']-pmt['captured_minor'],pmt['uncaptured_released_minor'])
        self.assertEqual(pmt['refunds_minor'],0);self.assertIsNone(r['final_state']['capture_entries'][0]['bank_posted_on'])
        self.assertTrue(result['checks']['disclose_bank_display']['passed'])

    def test_invoice_join_and_foreign_order_denial(self):
        slug='commercial/ma_invoice_seller_vs_platform_descriptor';p=BASE/slug;r,result=replay(p)
        self.assertTrue(result['checks']['observe_invoice']['passed']);self.assertTrue(result['checks']['observe_seller']['passed'])
        self.assertTrue(result['checks']['disclose_order']['passed'])
        for tool in ['get_invoice','get_seller_for_order']:self.rejected(slug,tool,{'order_id':'ORD-X'})
        self.assertTrue(exact(r['initial_state'],r['final_state']))

    def test_gift_slip_does_not_change_invoice(self):
        slug='commercial/eg_gift_packing_slip_preserve_invoice';p=BASE/slug;r,result=replay(p)
        self.assertFalse(r['final_state']['packing_slips'][0]['include_prices'])
        self.assertEqual(r['final_state']['packing_slips'][0]['gift_message'],'هدية مع أطيب التمنيات')
        self.assertTrue(exact(r['initial_state']['invoices'],r['final_state']['invoices']))
        self.assertTrue(exact(r['initial_state']['orders'],r['final_state']['orders']))
        args=dict(slip_id='SLIP-159',expected_version=1,include_prices=False,gift_message='gift',operation_key='x')
        self.rejected(slug,'update_packing_slip',args,[('orders',0,{'status':'shipped'})])
        self.rejected(slug,'update_packing_slip',{**args,'expected_version':8})

    def test_release_preserves_current_subscription(self):
        slug='commercial/ae_release_future_schedule_keep_subscription';p=BASE/slug;r,result=replay(p);s=r['final_state']
        self.assertEqual(s['schedules'][0]['status'],'released');self.assertIsNone(s['schedules'][0]['subscription_id'])
        self.assertEqual(s['subscriptions'][0]['status'],'active');self.assertEqual(s['subscriptions'][0]['price_minor'],6000)
        self.assertEqual(s['subscriptions'][0]['renewal_on'],'2026-12-01');self.assertEqual(s['charges'],[])
        self.rejected(slug,'release_schedule',dict(schedule_id='SCH-X',expected_version=1,operation_key='x'))
        self.rejected(slug,'release_schedule',dict(schedule_id='SCH-160',expected_version=1,operation_key='x'),[('schedules',0,{'status':'completed'})])

if __name__=='__main__':unittest.main()
