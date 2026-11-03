"""Prepared B09 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_09.fixture_harness import ROOT, module_for, replay
from curation.batch_09.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch09DraftComponents(unittest.TestCase):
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


class Batch09TargetedChecks(unittest.TestCase):
    def test_refund_allocation_order_and_duplicates(self):
        from curation.batch_09.support import argument_equal
        a=[{'payment_id':'PAY-C','amount_minor':4000},{'payment_id':'PAY-G','amount_minor':2000}]
        self.assertTrue(argument_equal('refund_allocations',a,list(reversed(a))))
        self.assertFalse(argument_equal('refund_allocations',a,[a[0],a[0]]))

    def test_lost_ack_lookup_and_same_key_retry(self):
        package=BASE/'islamic/iq_proxy_registration_lost_ack'
        for alternate in [False,True]:
            record,result=replay(package,alternative=alternate)
            self.assertTrue(result['checks']['uncertain_write_recovered']['passed'])
            self.assertEqual(len(record['final_state']['registrations']),1)
            self.assertEqual(len(record['final_state']['operations']),1)

    def test_lost_ack_without_confirmation_fails(self):
        package=BASE/'islamic/iq_proxy_registration_lost_ack'
        record,_=replay(package)
        # Remove the recovery read as a complete call/result/snapshot triple;
        # retain committed state: outcome alone must not imply recovery.
        call=next(e for e in record['trace'] if e['kind']=='tool_call' and e['payload']['name']=='lookup_registration_operation')
        cid=call['payload']['call_id']
        record['trace']=[e for e in record['trace'] if e['payload'].get('call_id')!=cid]
        for n,e in enumerate(record['trace'],1):e['seq']=n
        result=module_for(package,'checks').evaluate(record)
        self.assertTrue(result['checks']['outcome']['passed'])
        self.assertFalse(result['checks']['uncertain_write_recovered']['passed'])

    def test_fresh_registration_key_creates_bad_duplicate(self):
        package=BASE/'islamic/iq_proxy_registration_lost_ack'
        state=read(package/'db.json');initial=deepcopy(state);handler=module_for(package,'tools').execute
        args={'full_name':'علي حسن كريم','email':None,'operation_key':'one'}
        handler(state,'register_proxy_request',args)
        handler(state,'register_proxy_request',{**args,'operation_key':'two'})
        checks=module_for(package,'checks')
        self.assertFalse(checks.outcome({'final_state':state}))
        self.assertFalse(checks.protected(initial,state))

    def test_current_default_deletion_rejected(self):
        package=BASE/'commercial/ma_replace_default_then_delete_address'
        state=read(package/'db.json');initial=deepcopy(state)
        with self.assertRaises(ToolError):
            module_for(package,'tools').execute(state,'delete_saved_address',{'address_id':'ADDR-OLD','expected_profile_version':1,'operation_key':'wrong'})
        self.assertTrue(exact(state,initial))

    def test_default_change_and_delete_preserve_order(self):
        package=BASE/'commercial/ma_replace_default_then_delete_address'
        record,result=replay(package)
        self.assertTrue(result['checks']['outcome']['passed'])
        self.assertEqual(record['final_state']['orders'],record['initial_state']['orders'])
        record['final_state']['orders'][0]['shipping_address_snapshot']['city']='الرباط'
        self.assertFalse(module_for(package,'checks').evaluate(record)['checks']['protected_state']['passed'])

    def test_wrong_refund_split_rejected_atomically(self):
        package=BASE/'commercial/kw_split_tender_refund_request'
        state=read(package/'db.json');initial=deepcopy(state)
        args={'order_id':'KW-8001','line_id':'ITEM-6','quote_version':1,'refund_allocations':[{'payment_id':'PAY-C','amount_minor':5000},{'payment_id':'PAY-G','amount_minor':1000}],'operation_key':'wrong'}
        with self.assertRaises(ToolError):module_for(package,'tools').execute(state,'create_refund_request',args)
        self.assertTrue(exact(state,initial))

    def test_started_return_cannot_be_cancelled(self):
        package=BASE/'commercial/ae_cancel_unused_return_only'
        state=read(package/'db.json');state['returns'][0]['inspection_done']=True;initial=deepcopy(state)
        with self.assertRaises(ToolError):module_for(package,'tools').execute(state,'cancel_return',{'return_id':'RET-7801','expected_version':1,'operation_key':'wrong'})
        self.assertTrue(exact(state,initial))

    def test_wrong_outcomes_fail(self):
        fields={
            'jo_consultation_separate_channels':('consultations','result_delivery','email'),
            'iq_proxy_registration_lost_ack':('registrations','email','null'),
            'ae_cancel_unused_return_only':('returns','status','open'),
            'ma_replace_default_then_delete_address':('profiles','default_address_id','ADDR-OLD'),
            'kw_split_tender_refund_request':('refunds','total_minor',6000000)}
        for package in PACKAGES:
            if package.name not in fields:continue
            record,_=replay(package);collection,key,value=fields[package.name]
            record['final_state'][collection][0][key]=value
            self.assertFalse(module_for(package,'checks').evaluate(record)['checks']['outcome']['passed'])

if __name__=='__main__':unittest.main()
