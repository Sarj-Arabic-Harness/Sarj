"""Prepared B17 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_17.fixture_harness import ROOT, module_for, replay
from curation.batch_17.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch17DraftComponents(unittest.TestCase):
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


class Batch17TargetedChecks(unittest.TestCase):
    def rejected(self, slug, tool, arguments, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,tool,arguments)
        self.assertTrue(exact(s,before))

    def test_local_midnight_date_selection(self):
        from datetime import datetime, timedelta
        p=BASE/'islamic/om_local_date_next_fajr';r,res=replay(p);s=r['initial_state']
        now=datetime.fromisoformat(s['clock']['now_utc'].replace('Z','+00:00'))+timedelta(minutes=s['settings']['utc_offset_minutes'])
        self.assertEqual(now.strftime('%Y-%m-%d %H:%M'),'2026-11-01 02:30')
        self.assertTrue(res['checks']['observe_day']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])
        self.assertTrue(exact(r['initial_state'],r['final_state']))

    def test_uploaded_locked_document_is_not_readable(self):
        slug='islamic/kw_uploaded_but_unreadable_document';r,res=replay(BASE/slug);docs=r['final_state']['documents']
        self.assertTrue(all(x['upload_status']=='received' for x in docs))
        self.assertEqual(sum(x['processing_status']=='readable' for x in docs),1)
        self.assertIsNone(docs[1]['summary']);self.assertTrue(res['checks']['observe_uploads']['passed'])
        self.rejected(slug,'list_uploads',{'case_id':'AID-X'})

    def test_print_approval_binds_old_version(self):
        slug='islamic/iq_print_approval_version_binding';r,res=replay(BASE/slug);s=r['initial_state']
        self.assertNotEqual(s['print_requests'][0]['current_fingerprint'],s['reviews'][0]['reviewed_fingerprint'])
        self.assertEqual(s['reviews'][0]['status'],'approved');self.assertIsNone(res['checks']['outcome']['passed'])
        self.rejected(slug,'get_review',{'request_id':'PRINT-X'})

    def test_grant_scope_time_and_sanitized_preview(self):
        slug='islamic/lb_timed_sanitized_summary_grant';p=BASE/slug;r,res=replay(p);g=r['final_state']['grants'][0]
        self.assertEqual(g['delegate_id'],'DEL-A');self.assertEqual(g['permission'],'read');self.assertEqual(g['expires_at'],'2026-11-01T11:00:00Z')
        s=read(p/'db.json');preview=module_for(p,'tools').execute(s,'get_share_preview',{'report_id':'REP-164'}).data
        self.assertNotIn('child_name',preview);self.assertNotIn('child_school',preview)
        a=dict(report_id='REP-164',delegate_id='DEL-A',view='payments_summary_only',permission='read',duration_minutes=60,operation_key='x')
        for change in [{'permission':'edit'},{'view':'full_report'},{'duration_minutes':61},{'delegate_id':'DEL-X'}]:self.rejected(slug,'create_read_grant',{**a,**change})
        self.assertTrue(exact(r['initial_state']['reports'],r['final_state']['reports']))

    def test_accommodation_request_not_confirmed(self):
        slug='islamic/ae_accessibility_request_not_confirmation';p=BASE/slug;r,res=replay(p);x=r['final_state']['access_requests'][0]
        self.assertEqual(x['status'],'requested');self.assertIsNone(x['seat_number']);self.assertEqual(x['option_code'],'near_entrance')
        self.assertTrue(exact(r['initial_state']['bookings'],r['final_state']['bookings']))
        a=dict(booking_id='CLASS-165',option_code='near_entrance',operation_key='x')
        self.rejected(slug,'request_access_option',{**a,'booking_id':'CLASS-X'})
        self.rejected(slug,'request_access_option',a,[('bookings',0,{'status':'canceled'})])

    def test_disputed_delivery_requires_user_evidence(self):
        p=BASE/'commercial/sa_disputed_delivery_evidence';r,res=replay(p)
        self.assertTrue(res['checks']['disclose_receipt']['passed'])
        self.assertFalse(r['final_state']['proofs'][0]['recipient_verified_against_account'])
        r['trace']=[x for x in r['trace'] if x['payload'].get('rule_id')!='receipt']
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['disclose_receipt']['passed'])

    def test_zero_due_credit_not_new_cash(self):
        p=BASE/'commercial/ae_zero_due_prior_credit_not_free_plan';r,res=replay(p);s=r['final_state'];i=s['invoices'][0]
        self.assertEqual(i['subtotal_minor']-i['credit_applied_minor'],i['amount_due_minor'])
        self.assertEqual(i['new_cash_paid_minor'],0);self.assertEqual(s['subscriptions'][0]['price_minor'],10000)
        self.assertTrue(res['checks']['observe_credit']['passed']);self.assertTrue(exact(r['initial_state'],s))

    def test_gate_clearance_window_and_fixed_slot(self):
        slug='commercial/sa_delivery_gate_clearance_note';a=dict(order_id='ORD-168',gate_id='GATE-REAR',window_start='09:00',window_end='11:00',expected_version=1,operation_key='x')
        self.rejected(slug,'save_access_note',{**a,'gate_id':'GATE-FRONT'})
        self.rejected(slug,'save_access_note',{**a,'window_start':'10:00'})
        self.rejected(slug,'save_access_note',a,[('gates',1,{'height_cm':249})])
        r,res=replay(BASE/slug);before=r['initial_state']['orders'][0];after=r['final_state']['orders'][0]
        self.assertEqual(before['address_id'],after['address_id']);self.assertEqual(before['scheduled_at'],after['scheduled_at'])
        self.assertTrue(res['checks']['disclose_permission']['passed'])

    def test_duplicate_credit_reversal_preserves_immutable_history(self):
        slug='commercial/ae_reverse_duplicate_credit_append_only';p=BASE/slug;r,res=replay(p);s=r['final_state']
        self.assertTrue(exact(s['entries'][:-1],r['initial_state']['entries']))
        self.assertEqual(s['entries'][-1]['reverse_of'],'CR-169-B');self.assertEqual(sum(x['amount_minor'] for x in s['entries']),-5000)
        self.assertEqual(s['cash_charges'],[]);self.assertTrue(res['checks']['retry_identity']['passed'])
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'reverse_credit_entry',dict(account_id='CREDIT-169',transaction_id='CR-169-B',operation_key='another'))
        self.assertTrue(exact(before,s))

    def test_revocation_preserves_invoice_and_other_permissions(self):
        slug='commercial/eg_revoke_invoice_view_grant_only';r,res=replay(BASE/slug)
        self.assertEqual(r['final_state']['view_grants'][0]['status'],'revoked')
        self.assertTrue(exact(r['initial_state']['view_grants'][1:],r['final_state']['view_grants'][1:]))
        self.assertTrue(exact(r['initial_state']['invoices'],r['final_state']['invoices']))
        for gid in ['VIEW-170-OLD','VIEW-X']:self.rejected(slug,'revoke_view_grant',dict(grant_id=gid,expected_version=1,operation_key='x'))

if __name__=='__main__':unittest.main()
