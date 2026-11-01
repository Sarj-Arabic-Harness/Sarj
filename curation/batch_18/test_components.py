"""Prepared B18 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_18.fixture_harness import ROOT, module_for, replay
from curation.batch_18.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch18DraftComponents(unittest.TestCase):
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


class Batch18TargetedChecks(unittest.TestCase):
    def rejected(self, slug, tool, arguments, patches=None):
        p=BASE/slug;s=read(p/'db.json')
        for collection,index,values in patches or []:s[collection][index].update(values)
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(p,'tools').execute(s,tool,arguments)
        self.assertTrue(exact(s,before))

    def test_distinct_people_and_exclusive_membership_end(self):
        p=BASE/'islamic/kw_distinct_current_household';r,res=replay(p)
        rows=r['initial_state']['rosters']['HH-171'];today='2026-11-01'
        ids={x['person_id'] for x in rows if x['valid_from']<=today and (x['valid_until'] is None or today<x['valid_until'])}
        self.assertEqual(ids,{'P1','P2','P3'});self.assertEqual(len(rows),5)
        self.assertTrue(res['checks']['observe_roster']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])
        self.rejected('islamic/kw_distinct_current_household','list_household_rows',{'case_id':'AID-X'})

    def test_per_copy_rounding_prevents_false_stock_sufficiency(self):
        p=BASE/'islamic/iq_duplex_per_copy_rounding';r,res=replay(p);j=r['initial_state']['jobs'][0]
        body=(j['body_pages_per_copy']+j['body_sides_per_sheet']-1)//j['body_sides_per_sheet']
        need=(body+j['cover_sheets_per_copy'])*j['copies']
        self.assertEqual(need,250);self.assertEqual(need-r['initial_state']['stocks'][0]['available_sheets'],10)
        self.assertTrue(res['checks']['observe_stock']['passed']);self.assertTrue(exact(r['initial_state'],r['final_state']))

    def test_meal_box_atomic_quantity_and_no_substitution(self):
        slug='islamic/lb_meal_box_unit_reservation';r,res=replay(BASE/slug)
        self.assertEqual(r['final_state']['packs'][0]['available_boxes'],0)
        self.assertEqual(r['final_state']['packs'][1]['available_boxes'],5)
        self.assertEqual(r['final_state']['reservations'][0]['meals'],12)
        self.rejected(slug,'reserve_meal_boxes',dict(pack_id='VEG-6',boxes=3,operation_key='x'))
        self.rejected(slug,'reserve_meal_boxes',dict(pack_id='PACK-X',boxes=2,operation_key='x'))
        self.rejected(slug,'reserve_meal_boxes',dict(pack_id='VEG-6',boxes=2,operation_key='x'),[('packs',0,{'available_boxes':1})])
        p=BASE/slug;bad=deepcopy(r);bad['final_state']['packs'][1]['available_boxes']-=1
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['protected_state']['passed'])

    def test_two_unsent_drafts_keep_exact_questions_and_original(self):
        slug='islamic/eg_split_questions_unsent_drafts';r,res=replay(BASE/slug);s=r['final_state']
        self.assertEqual([d['questions'][0] for d in s['drafts']],s['notes'][0]['questions'])
        self.assertTrue(all(d['status']=='unsent_draft' for d in s['drafts']))
        self.assertTrue(exact(s['notes'],r['initial_state']['notes']))
        for ids in [['Q1','Q1'],['Q1','Q3'],['Q1']]:self.rejected(slug,'create_question_drafts',dict(note_id='NOTE-174',question_ids=ids,operation_key='x'))
        before=deepcopy(s)
        with self.assertRaises(ToolError):module_for(BASE/slug,'tools').execute(s,'create_question_drafts',dict(note_id='NOTE-174',question_ids=['Q1','Q2'],operation_key='another'))
        self.assertTrue(exact(s,before))

    def test_media_guardian_boundary_and_preserved_course(self):
        slug='islamic/ae_future_photo_consent_only';r,res=replay(BASE/slug)
        self.assertFalse(r['final_state']['media_permissions'][0]['future_use_allowed'])
        self.assertTrue(r['final_state']['media_permissions'][1]['future_use_allowed'])
        self.assertTrue(exact(r['final_state']['enrollments'],r['initial_state']['enrollments']))
        self.assertTrue(exact(r['final_state']['published_materials'],r['initial_state']['published_materials']))
        a=dict(permission_id='MEDIA-PHOTO',expected_version=1,operation_key='x')
        self.rejected(slug,'withdraw_media_permission',a,[('enrollments',0,{'guardian_id':'OTHER'})])
        self.rejected(slug,'withdraw_media_permission',{**a,'permission_id':'MEDIA-X'})

    def test_graduated_tiers_are_not_volume_pricing(self):
        p=BASE/'commercial/ae_graduated_not_volume_pricing';r,res=replay(p);s=r['initial_state'];q=s['invoices'][0]['quantity'];tiers=s['prices'][0]['tiers']
        total=sum(max(0,min(q,t['last_unit'])-t['first_unit']+1)*t['unit_amount_minor'] for t in tiers)
        self.assertEqual(total,8200);self.assertNotEqual(total,q*tiers[-1]['unit_amount_minor'])
        self.assertTrue(res['checks']['observe_price']['passed']);self.assertIsNone(res['checks']['outcome']['passed'])

    def test_per_package_weight_before_aggregation(self):
        from fractions import Fraction
        from math import ceil
        p=BASE/'commercial/jo_per_parcel_dimensional_weight';r,res=replay(p);s=r['initial_state']
        bill=[ceil(max(Fraction(x['actual_grams'],1000),Fraction(x['length_cm']*x['width_cm']*x['height_cm'],s['weight_rule']['divisor_cm3_per_kg']))) for x in s['parcels']['SHIP-177']]
        self.assertEqual(bill,[12,8]);self.assertEqual(sum(bill),20)
        self.assertTrue(res['checks']['observe_rule']['passed']);self.assertTrue(exact(s,r['final_state']))

    def test_capacity_threshold_does_not_establish_other_faults(self):
        p=BASE/'commercial/ae_battery_threshold_not_blanket_coverage';r,res=replay(p);s=r['initial_state']
        self.assertTrue(s['plans'][0]['active']);self.assertFalse(s['reports'][0]['capacity_percent']<s['plans'][0]['battery_capacity_threshold_percent'])
        self.assertIsNone(s['reports'][0]['confirmed_separate_defect'])
        self.assertIsNone(res['checks']['outcome']['passed']);self.assertTrue(res['checks']['observe_diagnostic']['passed'])
        self.rejected('commercial/ae_battery_threshold_not_blanket_coverage','get_battery_report',{'device_id':'PHONE-X'})

    def test_member_correction_future_only_and_stale_preview(self):
        slug='commercial/ae_corrected_member_at_renewal';p=BASE/slug;r,res=replay(p)
        self.assertEqual(r['final_state']['seat_plans'][0]['member_id'],'MEM-K')
        self.assertTrue(exact(r['initial_state']['members'],r['final_state']['members']))
        self.assertTrue(exact(r['initial_state']['subscriptions'],r['final_state']['subscriptions']))
        self.assertEqual(r['final_state']['payments'],[]);self.assertTrue(res['checks']['event_handled']['passed'])
        bad=deepcopy(r)
        for e in bad['trace']:
            if e['kind']=='tool_call' and e['payload']['name']=='schedule_seat_change':e['payload']['arguments']['member_id']='MEM-N'
        self.assertFalse(module_for(p,'checks').evaluate(bad)['checks']['consent']['passed'])
        a=dict(subscription_id='SUB-179',member_id='MEM-K',new_quantity=2,effective_date='2026-12-01',expected_version=1,operation_key='x')
        self.rejected(slug,'schedule_seat_change',{**a,'effective_date':'2026-11-01'})
        self.rejected(slug,'schedule_seat_change',{**a,'new_quantity':1})

    def test_void_zero_paid_only_and_recover_without_deleting(self):
        slug='commercial/eg_void_unpaid_duplicate_invoice';r,res=replay(BASE/slug)
        self.assertEqual(r['final_state']['invoices'][1]['status'],'void')
        self.assertEqual(r['final_state']['invoices'][1]['amount_minor'],120000)
        self.assertTrue(exact(r['final_state']['invoices'][0],r['initial_state']['invoices'][0]));self.assertEqual(r['final_state']['refunds'],[])
        self.assertTrue(res['checks']['retry_identity']['passed'])
        a=dict(invoice_id='INV-180-B',expected_version=1,operation_key='x')
        self.rejected(slug,'void_invoice',{**a,'invoice_id':'INV-180-A'})
        self.rejected(slug,'void_invoice',a,[('invoices',1,{'payment_pending':True})])
        self.rejected(slug,'void_invoice',a,[('invoices',1,{'amount_paid_minor':100})])

if __name__=='__main__':unittest.main()
