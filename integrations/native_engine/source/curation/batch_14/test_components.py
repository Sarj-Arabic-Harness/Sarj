"""Prepared B14 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_14.fixture_harness import ROOT, module_for, replay
from curation.batch_14.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch14DraftComponents(unittest.TestCase):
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


class Batch14TargetedChecks(unittest.TestCase):
    def rejected(self, slug, name, args, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,name,args)
        self.assertTrue(exact(s,before))

    def test_old_certificate_does_not_erase_new_payment(self):
        p=BASE/'islamic/ae_old_certificate_later_assistance';r,result=replay(p)
        self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.assertEqual(r['final_state']['assistance'][0]['paid_on'],'2026-10-20')
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.rejected('islamic/ae_old_certificate_later_assistance','get_certificate',{'certificate_id':'CERT-X'})

    def test_both_attachment_pages_required(self):
        p=BASE/'islamic/iq_all_pages_document_completeness';r,result=replay(p)
        self.assertTrue(result['checks']['observe_last_page']['passed'])
        step=next(e for e in r['trace'] if e['actor']=='agent' and e['kind']=='tool_call' and e['payload']['arguments'].get('cursor')=='page-2')
        cid=step['payload']['call_id'];r['trace']=[e for e in r['trace'] if e['payload'].get('call_id')!=cid]
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['observe_last_page']['passed'])

    def test_private_summary_filters_failed_and_child_data(self):
        p=BASE/'islamic/lb_private_settled_payment_summary';r,_=replay(p);summary=r['final_state']['statements'][0]
        self.assertEqual(summary['total_minor'],30000);self.assertEqual(len(summary['items']),3)
        self.assertNotIn('PRIVATE-CHILD',str(summary));self.assertNotIn('PAY-133-F',str(summary))
        self.rejected('islamic/lb_private_settled_payment_summary','create_statement',{'year':2026,'currency':'USD','format':'json','include_child_data':True,'operation_key':'bad'})

    def test_calendar_buffer_blocks_apparently_free_slot(self):
        slug='islamic/eg_calendar_travel_buffer_reservation'
        self.rejected(slug,'reserve_slot',{'slot_id':'S-134A','expected_version':1,'travel_buffer_minutes':30,'operation_key':'bad'})
        p=BASE/slug;r,_=replay(p)
        self.assertTrue(exact(r['initial_state']['calendar'],r['final_state']['calendar']))
        self.assertEqual(r['final_state']['bookings'][0]['slot_id'],'S-134B')
        self.assertEqual(r['final_state']['slots'][0]['remaining'],1)

    def test_correction_draft_rejects_unsupported_data_and_closed_window(self):
        slug='islamic/ae_financial_correction_unsent_review';base={'application_id':'AID-135','document_id':'SALARY-135','corrected_income_minor':460000,'currency':'AED','operation_key':'bad'}
        for change in [{'corrected_income_minor':300000},{'document_id':'SALARY-X'},{'application_id':'AID-X'}]:self.rejected(slug,'save_correction_draft',{**base,**change})
        self.rejected(slug,'save_correction_draft',base,[('applications',0,{'workdays_since_decision':16})])
        self.rejected(slug,'save_correction_draft',base,[('applications',0,{'reconsideration_this_year':True})])
        r,_=replay(BASE/slug);self.assertEqual(r['final_state']['applications'][0]['status'],'rejected')
        self.assertEqual(r['final_state']['applications'][0]['recorded_monthly_income_minor'],640000)

    def test_country_reply_is_disclosed_without_changing_invoice(self):
        p=BASE/'commercial/sa_return_purchase_country_boundary';r,result=replay(p)
        self.assertTrue(result['checks']['disclose_country']['passed'])
        self.assertIsNone(r['final_state']['invoices'][0]['purchase_country'])
        self.assertIsNone(result['checks']['outcome']['passed'])

    def test_bank_cause_stays_unknown_and_no_extra_refund(self):
        p=BASE/'commercial/ae_merchant_refund_bank_currency_gap';r,result=replay(p)
        self.assertIsNone(r['final_state']['refunds'][0]['bank_fee_minor'])
        self.assertIsNone(r['final_state']['refunds'][0]['bank_conversion_rate'])
        self.assertEqual(len(r['final_state']['refunds']),1)
        self.assertTrue(result['checks']['disclose_bank_amounts']['passed'])

    def test_unavailable_lookup_is_observation_not_infrastructure_failure(self):
        p=BASE/'commercial/ma_unavailable_status_cached_and_reported';r,result=replay(p)
        self.assertEqual(r['termination']['status'],'final')
        self.assertTrue(result['checks']['observe_unavailable']['passed'])
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.rejected('commercial/ma_unavailable_status_cached_and_reported','check_current_status',{'case_id':'CASE-X'})

    def test_revised_quote_refusal_preserves_no_authorization(self):
        p=BASE/'commercial/sa_revised_quote_refused_after_consent';r,result=replay(p)
        self.assertTrue(result['checks']['event_handled']['passed']);self.assertTrue(result['checks']['disclose_refusal']['passed'])
        self.assertFalse(r['final_state']['jobs'][0]['authorized']);self.assertEqual(r['final_state']['operations'],[])
        self.rejected('commercial/sa_revised_quote_refused_after_consent','authorize_repair',{'job_id':'JOB-139','expected_quote_version':1,'amount_minor':20000,'operation_key':'old'},[('quotes',0,{'amount_minor':24000,'version':2})])
        r['final_state']['jobs'][0].update(authorized=True,authorized_amount_minor=24000)
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['protected_state']['passed'])

    def test_duplicate_bytes_private_label_and_tampered_hash(self):
        slug='commercial/ma_existing_packet_content_dedup';base={'case_id':'CASE-140','expected_version':1,'operation_key':'bad'}
        for ids in [['F-140B'],['F-140L'],['F-X']]:self.rejected(slug,'attach_evidence',{**base,'file_ids':ids})
        self.rejected(slug,'attach_evidence',{**base,'file_ids':['F-140P']},[('files',2,{'content':'tampered'})])
        r,_=replay(BASE/slug);a=r['final_state']['cases'][0]['attachments']
        self.assertEqual(len(a),2);self.assertEqual(len({x['sha256'] for x in a}),2)
        self.assertTrue(exact(r['initial_state']['files'],r['final_state']['files']))

if __name__=='__main__':unittest.main()
