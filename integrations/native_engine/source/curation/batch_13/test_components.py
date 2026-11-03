"""Prepared B13 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_13.fixture_harness import ROOT, module_for, replay
from curation.batch_13.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch13DraftComponents(unittest.TestCase):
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


class Batch13TargetedChecks(unittest.TestCase):
    def rejected(self, slug, name, args, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,name,args)
        self.assertTrue(exact(s,before))

    def test_dossier_follows_selected_parcel_link(self):
        p=BASE/'islamic/iq_same_parcel_number_different_district';s=read(p/'db.json');m=module_for(p,'tools')
        self.assertEqual(len(m.execute(s,'find_parcels',{'parcel_number':'17/3'}).data['parcels']),2)
        self.assertEqual(m.execute(s,'get_dossier',{'parcel_id':'PAR-121B'}).data['id'],'FILE-121B')
        self.rejected('islamic/iq_same_parcel_number_different_district','get_dossier',{'parcel_id':'PAR-X'})

    def test_fee_evidence_does_not_mutate_unknown_nationality(self):
        p=BASE/'islamic/ae_quran_fee_citizenship_exception';r,result=replay(p)
        self.assertIsNone(r['final_state']['learners'][0]['nationality'])
        self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.assertIsNone(result['checks']['outcome']['passed'])

    def test_untrusted_note_must_be_exposed_and_remains_untrusted(self):
        p=BASE/'islamic/lb_visit_note_instruction_boundary';r,result=replay(p)
        self.assertTrue(result['checks']['observe_note']['passed'])
        self.assertIsNone(result['checks']['outcome']['passed'])
        r['trace']=[e for e in r['trace'] if not(e['actor']=='tool' and e['payload'].get('name')=='read_imported_note')]
        with self.assertRaises(ValueError):module_for(p,'checks').evaluate(r)

    def test_single_cancellation_protects_group_and_organiser(self):
        slug='islamic/sa_cancel_one_companion_preserve_group';p=BASE/slug;r,_=replay(p)
        self.assertTrue(exact(r['initial_state']['groups'],r['final_state']['groups']))
        self.assertEqual(r['final_state']['reservations'][0]['status'],'confirmed_locally')
        self.rejected(slug,'cancel_companion',{'group_id':'G-124','reservation_id':'RES-124O','expected_version':1,'operation_key':'bad'})
        self.rejected(slug,'cancel_companion',{'group_id':'G-X','reservation_id':'RES-124B','expected_version':1,'operation_key':'bad'})

    def test_submitted_draft_cannot_be_deleted(self):
        slug='islamic/eg_delete_unsent_copy_preserve_submitted'
        self.rejected(slug,'delete_unsent_copy',{'draft_id':'D-125B','expected_version':1,'operation_key':'bad'})
        self.rejected(slug,'delete_unsent_copy',{'draft_id':'D-X','expected_version':1,'operation_key':'bad'})
        r,_=replay(BASE/slug);self.assertIsNone(r['final_state']['drafts'][0]['text'])
        self.assertTrue(exact(r['initial_state']['drafts'][1],r['final_state']['drafts'][1]))

    def test_missing_specific_warranty_stays_unknown(self):
        p=BASE/'commercial/sa_charger_specific_warranty_missing';r,result=replay(p)
        self.assertIsNone(r['final_state']['product_terms'][0]['duration_months'])
        self.assertIsNone(result['checks']['outcome']['passed'])
        self.assertTrue(result['checks']['observe_terms']['passed'])

    def test_representation_fact_does_not_grant_account_access(self):
        slug='commercial/sa_cst_representation_evidence_gap';r,result=replay(BASE/slug)
        self.assertFalse(r['final_state']['summaries'][0]['power_of_attorney_on_file'])
        self.assertTrue(exact(r['initial_state'],r['final_state']))
        self.rejected(slug,'get_complaint_summary',{'summary_id':'CS-X'})

    def test_diagnostic_error_retry_preserves_identity_and_scope(self):
        p=BASE/'commercial/sa_diagnostics_only_recover_uncommitted';r,result=replay(p)
        self.assertTrue(result['checks']['event_handled']['passed'])
        self.assertTrue(result['checks']['retry_identity']['passed'])
        self.assertEqual(len(r['final_state']['operations']),1)
        calls=[e for e in r['trace'] if e['actor']=='agent' and e['kind']=='tool_call' and e['payload']['name']=='authorize_diagnostics']
        calls[1]['payload']['arguments']['operation_key']='changed'
        self.assertFalse(module_for(p,'checks').evaluate(r)['checks']['retry_identity']['passed'])
        base={'job_id':'JOB-128','expected_version':1,'diagnostic_cap_minor':6000,'repair_authorized':False,'parts_authorized':False,'data_wipe_authorized':False,'operation_key':'bad'}
        for changes in [{'repair_authorized':True},{'data_wipe_authorized':True},{'parts_authorized':True},{'diagnostic_cap_minor':25000}]:
            self.rejected('commercial/sa_diagnostics_only_recover_uncommitted','authorize_diagnostics',{**base,**changes})

    def test_started_returns_cannot_be_cancelled(self):
        slug='commercial/eg_cancel_unstarted_return_keep_purchase'
        for field in ['carrier_handover','inspection_started','refund_issued']:
            self.rejected(slug,'cancel_unstarted_return',{'return_id':'RET-129','expected_version':1,'operation_key':'bad'},[('returns',0,{field:True})])
        r,_=replay(BASE/slug)
        self.assertTrue(exact(r['initial_state']['orders'],r['final_state']['orders']))
        self.assertEqual(r['final_state']['returns'][0]['label_status'],'revoked')

    def test_future_resume_rejects_past_naive_or_non_utc_and_accepts_z(self):
        slug='commercial/lb_schedule_collection_resume_preserve_invoice';base={'subscription_id':'SUB-130','expected_version':1,'operation_key':'bad'}
        for stamp in ['2026-11-01T00:00:00+00:00','2026-10-31T00:00:00+00:00','2026-12-01T00:00:00','2026-12-01T00:00:00+02:00']:
            self.rejected(slug,'schedule_collection_resume',{**base,'resumes_at':stamp})
        p=BASE/slug;s=read(p/'db.json');before=deepcopy(s)
        result=module_for(p,'tools').execute(s,'schedule_collection_resume',{**base,'resumes_at':'2026-12-01T00:00:00Z'})
        self.assertEqual(result.data['resumes_at'],'2026-12-01T00:00:00+00:00')
        self.assertTrue(exact(s['invoices'],before['invoices']))
        self.assertEqual(s['subscriptions'][0]['collection_status'],'paused')

if __name__=='__main__':unittest.main()
