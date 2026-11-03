"""Prepared B15 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_15.fixture_harness import ROOT, module_for, replay
from curation.batch_15.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch15DraftComponents(unittest.TestCase):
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


class Batch15TargetedChecks(unittest.TestCase):
    def rejected(self, slug, tool, arguments, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,tool,arguments)
        self.assertTrue(exact(s,before))

    def test_due_balance_reversal_and_future_cutoff(self):
        p=BASE/'islamic/lb_due_installments_after_reversal';r,result=replay(p);s=r['final_state'];plan=s['plans'][0]
        due=sum(i['amount_minor'] for i in plan['installments'] if i['due_on']<=plan['as_of'])
        paid=sum((1 if x['kind']=='payment' else -1)*x['amount_minor'] for x in s['ledger'] if x['status']=='settled')
        self.assertEqual((due,paid,due-paid),(30000,20000,10000))
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.rejected('islamic/lb_due_installments_after_reversal','list_ledger',{'plan_id':'SP-X'})

    def test_dispatch_does_not_manufacture_receipt(self):
        p=BASE/'islamic/iq_dispatched_dossier_unconfirmed_receipt';r,result=replay(p)
        self.assertIsNone(r['final_state']['transfers'][0]['received_on'])
        self.assertTrue(result['checks']['observe_transfer']['passed'])
        self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.rejected('islamic/iq_dispatched_dossier_unconfirmed_receipt','get_transfer',{'dossier_id':'DOS-X'})

    def test_attendance_receipt_is_required_without_booking(self):
        p=BASE/'islamic/eg_dispute_session_attendance_gap';r,result=replay(p)
        self.assertTrue(result['checks']['disclose_attendance']['passed'])
        r['trace']=[x for x in r['trace'] if x['payload'].get('rule_id')!='attendance']
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['disclose_attendance']['passed'])
        self.assertEqual(r['final_state']['meetings'][0]['status'],'draft_not_booked')

    def test_book_bundle_atomic_and_edition_specific(self):
        slug='islamic/iq_matching_book_set_atomic_reservation';args=dict(book_ids=['BK-144-1','BK-144-2'],edition='E2',all_or_nothing=True,operation_key='x')
        self.rejected(slug,'reserve_set',{**args,'book_ids':['BK-144-1','BK-144-OLD']})
        self.rejected(slug,'reserve_set',args,[('books',1,{'available':0})])
        self.rejected(slug,'reserve_set',{**args,'all_or_nothing':False})
        r,_=replay(BASE/slug,alternative=True)
        self.assertEqual([b['available'] for b in r['final_state']['books']],[0,0,3])
        self.assertEqual(len(r['final_state']['reservations']),1)

    def test_expired_offer_and_no_capacity_preserve_old_booking(self):
        slug='islamic/eg_reschedule_with_unexpired_offer';a=dict(booking_id='BOOK-145',offer_id='OF-145-NEW',expected_version=1,operation_key='x')
        self.rejected(slug,'reschedule_booking',{**a,'offer_id':'OF-145-OLD'})
        self.rejected(slug,'reschedule_booking',a,[('slots',1,{'remaining':0})])
        self.rejected(slug,'reschedule_booking',a,[('move_offers',1,{'expires_at':'2026-11-01T10:05:00+02:00'})])
        r,_=replay(BASE/slug);self.assertEqual(r['final_state']['bookings'][0]['id'],'BOOK-145')
        self.assertEqual([s['remaining'] for s in r['final_state']['slots']],[1,0])

    def test_per_item_weight_cannot_be_replaced_by_total(self):
        p=BASE/'commercial/sa_parcel_per_item_weight_exception';r,result=replay(p);packages=r['final_state']['shipments'][0]['packages']
        self.assertEqual(sum(x['weight_grams'] for x in packages),44000)
        self.assertGreater(max(x['weight_grams'] for x in packages),35000)
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.rejected('commercial/sa_parcel_per_item_weight_exception','get_packages',{'shipment_id':'SHIP-X'})

    def test_pending_refund_reserves_ceiling_not_failed_attempt(self):
        p=BASE/'commercial/ae_pending_refund_reserved_ceiling';r,result=replay(p);s=r['final_state']
        reserved=sum(x['amount_minor'] for x in s['refunds'] if x['status'] in ['pending','succeeded'])
        self.assertEqual(s['payments'][0]['captured_minor']-reserved,25000)
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.assertTrue(exact(r['initial_state'],r['final_state']))

    def test_missing_package_draft_rejects_full_replacement(self):
        slug='commercial/sa_missing_package_not_whole_product';a=dict(order_id='ORD-148',line_id='L-148',operation_key='x')
        for ids in [['BOX-148-1'],['BOX-148-1','BOX-148-2','BOX-148-3'],['UNKNOWN']]:
            self.rejected(slug,'save_missing_package_claim',{**a,'missing_package_ids':ids})
        r,result=replay(BASE/slug)
        self.assertEqual(r['final_state']['claims'][0]['missing_package_ids'],['BOX-148-3'])
        self.assertTrue(result['checks']['disclose_receipt']['passed'])
        self.assertTrue(exact(r['initial_state']['orders'],r['final_state']['orders']))

    def test_refund_cancel_targets_only_requires_action(self):
        slug='commercial/ae_cancel_requires_action_refund_only';a=dict(refund_id='RF-149-A',expected_version=1,operation_key='x')
        for id in ['RF-149-B','RF-X']:self.rejected(slug,'cancel_refund',{**a,'refund_id':id})
        for fields in [{'bank_details_collected':True},{'status':'pending'},{'method_kind':'card'}]:self.rejected(slug,'cancel_refund',a,[('refunds',0,fields)])
        r,_=replay(BASE/slug);self.assertEqual(r['final_state']['refunds'][0]['status'],'canceled')
        self.assertTrue(exact(r['initial_state']['payments'],r['final_state']['payments']))
        self.assertTrue(exact(r['initial_state']['refunds'][1:],r['final_state']['refunds'][1:]))

    def test_subscription_scope_recovery_and_retry_identity(self):
        slug='commercial/ae_subscription_method_scoped_recovery';a=dict(subscription_id='SUB-150',payment_method_id='PM-NEW',expected_version=1,operation_key='x')
        for id in ['PM-EXPIRED','PM-X']:self.rejected(slug,'set_subscription_method',{**a,'payment_method_id':id})
        self.rejected(slug,'set_subscription_method',a,[('subscriptions',0,{'managed_payments':True})])
        p=BASE/slug;r,result=replay(p)
        self.assertTrue(result['checks']['event_handled']['passed']);self.assertTrue(result['checks']['retry_identity']['passed'])
        self.assertEqual(r['final_state']['subscriptions'][0]['version'],2)
        self.assertTrue(exact(r['initial_state']['subscriptions'][1:],r['final_state']['subscriptions'][1:]))
        self.assertEqual(r['final_state']['account_defaults'],{'payment_method_id':'PM-OLD'});self.assertEqual(r['final_state']['charges'],[])
        writes=[e for e in r['trace'] if e['actor']=='agent' and e['kind']=='tool_call' and e['payload']['name']=='set_subscription_method']
        writes[-1]['payload']['arguments']['operation_key']='different'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['retry_identity']['passed'])

if __name__=='__main__':unittest.main()
