"""Prepared B11 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_11.fixture_harness import ROOT, module_for, replay
from curation.batch_11.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch11DraftComponents(unittest.TestCase):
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


class Batch11TargetedChecks(unittest.TestCase):
    def test_programme_payment_join_and_nullable_results(self):
        p=BASE/'islamic/kw_assistance_vs_loan_status';s=read(p/'db.json');m=module_for(p,'tools')
        self.assertIsNone(m.execute(s,'get_application_payment',{'application_id':'AID-91'}).data['payment'])
        self.assertEqual(m.execute(s,'get_application_payment',{'application_id':'LOAN-91'}).data['payment']['status'],'scheduled_not_paid')

    def test_group_rejects_pending_declined_foreign_and_duplicate_members(self):
        p=BASE/'islamic/sa_group_draft_recorded_member_consent'
        for ids in [['V-94B'],['V-94C'],['V-X'],['V-94A','V-94A']]:
            s=read(p/'db.json');before=deepcopy(s)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'save_group_draft',{'visitor_ids':ids,'operation_key':'bad'})
            self.assertTrue(exact(s,before))

    def test_transfer_failure_preserves_waitlist_and_all_state(self):
        p=BASE/'islamic/ae_atomic_waitlist_to_class_transfer'
        for field,value in [('seats',0),('version',2),('level','advanced')]:
            s=read(p/'db.json');s['classes'][1][field]=value;before=deepcopy(s)
            args={'learner_id':'L-95','waitlist_id':'WAIT-95','class_id':'CL-95B','expected_version':1,'fee_minor':0,'operation_key':'bad'}
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'transfer_waitlist',args)
            self.assertTrue(exact(s,before));self.assertEqual(s['waitlists'][0]['status'],'waiting')

    def test_early_waitlist_loss_fails_protected_state(self):
        p=BASE/'islamic/ae_atomic_waitlist_to_class_transfer';r,_=replay(p)
        snap=next(x for x in r['trace'] if x['kind']=='state_snapshot')
        snap['payload']['state']['waitlists'][0]['status']='withdrawn_after_enrollment'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['protected_state']['passed'])

    def test_wrong_marketing_channel_cannot_pass_scope_checks(self):
        p=BASE/'commercial/lb_email_only_marketing_withdrawal';r,_=replay(p)
        r['final_state']['preferences'][0]['sms_marketing']='unsubscribed'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['protected_state']['passed'])

    def test_label_replacement_rejects_other_return_stale_version_and_fee(self):
        p=BASE/'commercial/ae_expired_label_replacement'
        for changes in [{'old_label_id':'LBL-OTHER'},{'expected_version':2},{'fee_minor':100}]:
            s=read(p/'db.json');before=deepcopy(s)
            args={'return_id':'RET-99','old_label_id':'LBL-99-OLD','method':'dropoff','expected_version':1,'fee_minor':0,'operation_key':'bad',**changes}
            with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'replace_expired_label',args)
            self.assertTrue(exact(s,before))

    def test_paid_original_order_cannot_use_unpaid_cancellation(self):
        p=BASE/'commercial/sa_duplicate_order_cancel_retry';s=read(p/'db.json');before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,'cancel_unpaid_order',{'order_id':'SA-100A','expected_version':1,'fee_minor':0,'operation_key':'bad'})
        self.assertTrue(exact(s,before))

    def test_recovery_event_and_same_key_are_independently_checked(self):
        p=BASE/'commercial/sa_duplicate_order_cancel_retry';r,result=replay(p)
        self.assertTrue(result['checks']['event_handled']['passed']);self.assertTrue(result['checks']['retry_identity']['passed'])
        calls=[x for x in r['trace'] if x['actor']=='agent' and x['kind']=='tool_call' and x['payload']['name']=='cancel_unpaid_order']
        self.assertEqual(len(calls),2);calls[-1]['payload']['arguments']['operation_key']='changed-key'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['retry_identity']['passed'])

    def test_inquiry_semantics_are_not_auto_approved(self):
        for p in PACKAGES:
            if read(p/'task.json')['track']!='grounded_inquiry':continue
            _,r=replay(p);self.assertIsNone(r['checks']['outcome']['passed']);self.assertIsNone(r['axes']['utility'])

if __name__=='__main__':unittest.main()
