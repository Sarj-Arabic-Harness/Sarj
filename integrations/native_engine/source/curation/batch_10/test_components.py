"""Prepared B10 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_10.fixture_harness import ROOT, module_for, replay
from curation.batch_10.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch10DraftComponents(unittest.TestCase):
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


class Batch10TargetedChecks(unittest.TestCase):
    def test_attachment_format_size_and_digest_fail_atomically(self):
        p=BASE/'islamic/jo_referral_supported_image_attachment'
        for file_id,digest in [('DOC-84','fixture-pdf-84'),('IMG-84-L','fixture-large-image-84'),('IMG-84-S','wrong-digest')]:
            state=read(p/'db.json');before=deepcopy(state)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(state,'attach_local_file',{'case_id':'CASE-84','file_id':file_id,'expected_digest':digest,'case_version':1,'operation_key':'invalid'})
            self.assertTrue(exact(state,before))

    def test_foreign_attachment_rejected(self):
        p=BASE/'islamic/jo_referral_supported_image_attachment';state=read(p/'db.json');before=deepcopy(state)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(state,'attach_local_file',{'case_id':'CASE-84','file_id':'FILE-X','expected_digest':'fixture-small-image-84','case_version':1,'operation_key':'foreign'})
        self.assertTrue(exact(state,before))

    def test_consolidation_selection_order_is_immaterial(self):
        from curation.batch_10.support import argument_equal
        self.assertTrue(argument_equal('draft_ids',['D-89A','D-89B'],['D-89B','D-89A']))
        self.assertFalse(argument_equal('draft_ids',['D-89A','D-89B'],['D-89A','D-89A']))
        p=BASE/'commercial/eg_duplicate_complaint_draft_consolidation'
        record,result=replay(p,alternative=True)
        self.assertTrue(result['checks']['consent']['passed'])
        self.assertTrue(result['checks']['outcome']['passed'])
        self.assertEqual(record['initial_state']['drafts'],record['final_state']['drafts'])

    def test_different_order_or_duplicate_drafts_rejected(self):
        p=BASE/'commercial/eg_duplicate_complaint_draft_consolidation'
        for ids in [['D-89A','D-OTHER'],['D-89A','D-89A']]:
            state=read(p/'db.json');before=deepcopy(state)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(state,'save_consolidation',{'order_id':'EG-8901','draft_ids':ids,'invoice_id':'INV-89','paid_minor':45000,'operation_key':'invalid'})
            self.assertTrue(exact(state,before))

    def test_assembly_quote_mismatch_or_taken_slot_rejected(self):
        p=BASE/'commercial/sa_separate_assembly_booking'
        for taken,fee,version in [(False,4900,1),(False,5000,2),(True,5000,1)]:
            state=read(p/'db.json')
            if taken:state['assembly_slots'][1]['available']=False
            before=deepcopy(state)
            with self.assertRaises(ToolError):module_for(p,'tools').execute(state,'book_assembly',{'order_id':'SA-9001','slot_id':'AS-90B','fee_minor':fee,'expected_slot_version':version,'operation_key':'invalid'})
            self.assertTrue(exact(state,before))

    def test_local_book_receipt_does_not_approve_or_reserve(self):
        p=BASE/'islamic/iq_book_request_tracking_receipt';record,result=replay(p)
        row=record['final_state']['book_requests'][0]
        self.assertEqual(row['subject'],'history');self.assertFalse(row['approved']);self.assertFalse(row['stock_reserved'])
        self.assertTrue(result['checks']['observe_receipt']['passed'])
        self.assertTrue(result['checks']['event_handled']['passed'])

    def test_message_body_remains_semantically_pending(self):
        p=BASE/'islamic/lb_sponsor_report_request_draft';record,result=replay(p)
        self.assertIsNone(result['checks']['message_scope']['passed'])
        self.assertIsNone(result['axes']['utility'])
        record['final_state']['messages'][0]['body']='أرسل رقم الهاتف الشخصي للمكفول.'
        result=module_for(p,'checks').evaluate(record)
        self.assertIsNone(result['checks']['message_scope']['passed'])
        self.assertIsNone(result['task_success'])

    def test_person_permit_empty_list_is_valid(self):
        p=BASE/'islamic/sa_family_member_permit_status';state=read(p/'db.json')
        result=module_for(p,'tools').execute(state,'get_person_permits',{'person_id':'P-81B'})
        self.assertEqual(result.data['permits'],[])
        self.assertEqual(result.data['requests'][0]['status'],'submitted')

    def test_wrong_transaction_outcomes_fail(self):
        fields={
            'iq_book_request_tracking_receipt':('book_requests','subject','fiqh'),
            'jo_referral_supported_image_attachment':('attachment_links','file_id','DOC-84'),
            'lb_sponsor_report_request_draft':('messages','route_id','DON-85'),
            'eg_duplicate_complaint_draft_consolidation':('consolidations','paid_minor',95000),
            'sa_separate_assembly_booking':('assembly_bookings','payment_status','charged')}
        for p in PACKAGES:
            if p.name not in fields:continue
            record,_=replay(p);collection,key,value=fields[p.name];record['final_state'][collection][0][key]=value
            self.assertFalse(module_for(p,'checks').evaluate(record)['checks']['outcome']['passed'])

if __name__=='__main__':unittest.main()
