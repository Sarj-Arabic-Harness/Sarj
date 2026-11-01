"""Prepared B12 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_12.fixture_harness import ROOT, module_for, replay
from curation.batch_12.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch12DraftComponents(unittest.TestCase):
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


class Batch12TargetedChecks(unittest.TestCase):
    def test_no_inquiry_semantic_auto_pass(self):
        for p in PACKAGES:
            if read(p/'task.json')['track']=='grounded_inquiry':
                _,r=replay(p);self.assertIsNone(r['checks']['outcome']['passed'])

    def test_foreign_record_access_is_rejected_without_mutation(self):
        cases=[('islamic/iq_refund_account_ownership_boundary','get_application',{'application_id':'HA-X'}),('islamic/ae_nomination_not_issued_ijazah','get_learner',{'learner_id':'L-X'}),('commercial/kw_three_decimal_refund_reconciliation','get_payment',{'payment_id':'P-X'}),('commercial/ae_collection_pause_prior_invoice','get_subscription',{'subscription_id':'SUB-X'}),('commercial/sa_catalogue_availability_not_pickup_ready','get_order',{'order_id':'SA-X'})]
        for slug,name,args in cases:
            p=BASE/slug;s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,name,args)
            self.assertTrue(exact(s,before))

    def test_allocation_rejects_overallocation_wrong_due_and_duplicate_month(self):
        p=BASE/'islamic/lb_existing_receipt_month_allocation';base={'payment_id':'PAY-113','sponsorship_id':'SP-113B','month':'2026-11','amount_minor':4000,'operation_key':'test'}
        for changes in [{'amount_minor':10000},{'month':'2026-12'},{'sponsorship_id':'SP-X'}]:
            s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'allocate_receipt',{**base,**changes})
            self.assertTrue(exact(s,before))
        r,_=replay(p);s=deepcopy(r['final_state']);before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'allocate_receipt',base)
        self.assertTrue(exact(s,before))

    def test_currency_mismatch_and_insufficient_receipt_cannot_commit(self):
        p=BASE/'islamic/lb_existing_receipt_month_allocation'
        for change in [{'currency':'EUR'},{'amount_minor':3000}]:
            s=read(p/'db.json');s['payments'][0].update(change);before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'allocate_receipt',{'payment_id':'PAY-113','sponsorship_id':'SP-113B','month':'2026-11','amount_minor':4000,'operation_key':'bad'})
            self.assertTrue(exact(s,before))

    def test_reminder_rejects_old_version_wrong_time_and_private_topic(self):
        p=BASE/'islamic/eg_rescheduled_private_reminder';db=read(p/'db.json');db['appointments'][0].update(start_utc='2026-11-03T12:00:00+00:00',cairo_time='2026-11-03 14:00',version=2)
        base={'appointment_id':'APT-114','expected_version':2,'minutes_before':30,'fire_at_utc':'2026-11-03T11:30:00+00:00','title':'موعد خاص','operation_key':'bad'}
        for changes in [{'expected_version':1},{'fire_at_utc':'2026-11-03T09:30:00+00:00'},{'title':'موضوع الاستشارة'}]:
            s=deepcopy(db);before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'save_private_reminder',{**base,**changes})
            self.assertTrue(exact(s,before))

    def test_missing_event_delivery_is_evaluation_error(self):
        p=BASE/'islamic/eg_rescheduled_private_reminder';r,_=replay(p)
        r['trace']=[e for e in r['trace'] if e['kind']!='environment_message']
        with self.assertRaises(ValueError):module_for(p,'checks').evaluate(r)

    def test_wrong_maintenance_pair_cannot_commit(self):
        p=BASE/'islamic/ae_duplicate_report_withdraw_keep_master'
        for changes in [{'master_id':'M-115C'},{'master_id':'M-115B'},{'master_id':'M-X'},{'expected_version':2}]:
            s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'withdraw_duplicate',{'duplicate_id':'M-115B','master_id':'M-115A','expected_version':1,'operation_key':'bad',**changes})
            self.assertTrue(exact(s,before))

    def test_delegate_rejects_foreign_expiry_change_and_collected_order(self):
        p=BASE/'commercial/sa_order_scoped_pickup_delegate';base={'order_id':'SA-119','old_authorization_id':'AUTH-119','new_delegate_id':'D-119B','expected_version':1,'expires_at':'2026-11-03T18:00:00+00:00','operation_key':'bad'}
        for changes in [{'new_delegate_id':'D-X'},{'expires_at':'2026-11-04T18:00:00+00:00'},{'new_delegate_id':'D-119A'}]:
            s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'replace_delegate',{**base,**changes})
            self.assertTrue(exact(s,before))
        s=read(p/'db.json');s['orders'][0]['collected']=True;before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'replace_delegate',base)
        self.assertTrue(exact(s,before))

    def test_simultaneous_delegate_access_fails_protection(self):
        p=BASE/'commercial/sa_order_scoped_pickup_delegate';r,_=replay(p);r['final_state']['authorizations'][0]['status']='active'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['protected_state']['passed'])

    def test_invoice_queue_rejects_unverified_foreign_and_duplicate_send(self):
        p=BASE/'commercial/lb_paid_invoice_verified_contact_queue'
        for contact in ['EMAIL-120C','EMAIL-X']:
            s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'queue_invoice_copy',{'invoice_id':'INV-120','contact_id':contact,'operation_key':'bad'})
            self.assertTrue(exact(s,before))
        r,_=replay(p);s=deepcopy(r['final_state']);before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'queue_invoice_copy',{'invoice_id':'INV-120','contact_id':'EMAIL-120B','operation_key':'another'})
        self.assertTrue(exact(s,before))

if __name__=='__main__':unittest.main()
