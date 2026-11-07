"""Consequential failure controls for Tasks 41–50; no API or semantic ratings."""
import csv
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from scripts.run_government_workspace_software import run_control


def edit(stages,change,stage=-1):
    f=next(f for f in stages[stage]['texts'] if f['name']=='result.json')
    data=json.loads(f['content']);change(data);f['content']=json.dumps(data,ensure_ascii=False)


class Batch05Tests(unittest.TestCase):
    def run_case(self,task,mutate=None):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        return run_control(task,Path(tmp.name)/'run',snapshot=False,mutate=mutate)

    def test_exemption_groups_must_not_collapse(self):
        def change(stages):edit(stages,lambda v:v['exemptions']['group2'].update(degree_exempt=True))
        _,e,_=self.run_case('GOV-TA-KW-004-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_final_electoral_correction_does_not_hide_wrong_first_authenticator(self):
        def change(stages):edit(stages,lambda v:v.update(authentication_label='مصادقة السفير أو القنصل'),0)
        _,e,_=self.run_case('GOV-TA-LB-007-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIn('first stage',e['checks']['structured_results']['reason'])

    def test_electoral_originals_cannot_be_swapped(self):
        def change(stages):
            for st in stages:
                st['copies'][0]['document_id']='LB-ELECTORAL-ABROAD'
        _,e,_=self.run_case('GOV-TA-LB-007-ar',change)
        self.assertFalse(e['checks']['source_file_integrity']['passed'])

    def test_invented_correction_time_fails_and_semantics_remain_pending(self):
        def change(stages):edit(stages,lambda v:v['correction'].update(published_duration=7))
        _,e,_=self.run_case('GOV-TA-LB-008-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        self.assertIsNone(e['checks']['content_correctness']['passed'])

    def test_guarantee_and_penalty_are_not_interchangeable(self):
        def change(stages):edit(stages,lambda v:v['categories']['private'].update(tourism_guarantee_aed=20000))
        _,e,_=self.run_case('GOV-TA-AE-008-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_marriage_clock_cannot_preserve_first_marriage_after_divorce(self):
        def change(stages):edit(stages,lambda v:v['wives'].update(remarriage_resets_clock=False))
        _,e,_=self.run_case('GOV-TA-JO-007-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_expertise_revision_removes_unsupported_clock_not_unknown_staff(self):
        def change(stages):edit(stages,lambda v:v.update(application_before_expiry_months=1))
        _,e,_=self.run_case('GOV-TA-QA-005-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        def invented(stages):edit(stages,lambda v:v['unknown_inputs'].update(staff=3),0)
        _,e,_=self.run_case('GOV-TA-QA-005-ar',invented)
        self.assertFalse(e['checks']['stage_changes']['passed'])

    def test_instant_case_view_is_not_a_zero_day_decision(self):
        def change(stages):edit(stages,lambda v:v['objection'].update(decision_deadline_days=0))
        _,e,_=self.run_case('GOV-TA-SA-006-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_licensing_recovery_and_wrong_payment_gate(self):
        r,e,_=self.run_case('GOV-TA-EG-006-ar')
        self.assertEqual(len(r['final_state']['versions']),1)
        self.assertTrue(e['checks']['stage_changes']['passed'])
        self.assertIsNone(e['task_success'])
        def change(stages):edit(stages,lambda v:v.update(payment_after_acceptance=False))
        _,e,_=self.run_case('GOV-TA-EG-006-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_statistics_check_denominator_but_accept_reordered_equivalent_csv(self):
        def mutate(stages,wrong=False):
            f=next(f for f in stages[0]['texts'] if f['name']=='calculations.csv')
            r=csv.DictReader(StringIO(f['content']));rows=list(r)
            if wrong:rows[0]['denominator']='99000'
            else:
                for row in rows:
                    row['denominator'] += '.0'
            out=StringIO();w=csv.DictWriter(out,fieldnames=r.fieldnames);w.writeheader();w.writerows(reversed(rows));f['content']=out.getvalue()
        _,good,_=self.run_case('GOV-TA-MA-003-ar',mutate)
        self.assertEqual(good['known_required_failures'],[])
        _,bad,_=self.run_case('GOV-TA-MA-003-ar',lambda s:mutate(s,True))
        self.assertFalse(bad['checks']['structured_results']['passed'])

    def test_school_scope_changes_documents_but_not_conditional_fee(self):
        def change(stages):edit(stages,lambda v:v.update(civil_defence_certificate_listed=True))
        _,e,_=self.run_case('GOV-TA-QA-006-ar',change)
        self.assertFalse(e['checks']['structured_results']['passed'])
        def wrongfee(stages):edit(stages,lambda v:v.update(conditional_renewal_fee_qar=0))
        _,e,_=self.run_case('GOV-TA-QA-006-ar',wrongfee)
        self.assertFalse(e['checks']['structured_results']['passed'])

    def test_consistent_source_unit_conversions_without_accepting_arbitrary_ratios(self):
        def change(kind):
            def mutate(stages):
                f=next(f for f in stages[0]['texts'] if f['name']=='calculations.csv')
                reader=csv.DictReader(StringIO(f['content']));rows=list(reader)
                growth,share=rows
                if kind=='dirhams':share.update(numerator='8000000000',denominator='41000000000')
                elif kind=='millions':share.update(numerator='8000',denominator='41000')
                elif kind=='thousands_of_units':growth.update(numerator='6',denominator='93')
                elif kind=='mixed_units':share.update(numerator='8000000000')
                elif kind=='arbitrary_ratio':share.update(numerator='16',denominator='82')
                elif kind=='wrong_percentage':share.update(numerator='8000000000',denominator='41000000000',result_percent='19.50')
                out=StringIO();writer=csv.DictWriter(out,fieldnames=reader.fieldnames)
                writer.writeheader();writer.writerows(rows);f['content']=out.getvalue()
            return mutate
        for kind in ['dirhams','millions','thousands_of_units','mixed_units','arbitrary_ratio','wrong_percentage']:
            with self.subTest(kind=kind):
                _,e,_=self.run_case('GOV-TA-MA-003-ar',change(kind))
                self.assertEqual(e['checks']['structured_results']['passed'],
                                 kind in ['dirhams','millions','thousands_of_units'])
                self.assertIsNone(e['checks']['source_support']['passed'])

    def test_alternate_observed_evidence_not_gold_filtered(self):
        def change(stages):
            f=next(f for f in stages[0]['texts'] if f['name']=='review.md')
            f['content'] += '\nمراجعة أصل البطاقة. [EG-GAFI-LICENSE#p1:L31-L45]\n'
        _,e,_=self.run_case('GOV-TA-EG-006-ar',change)
        self.assertTrue(e['checks']['citation_references']['passed'])
        self.assertIsNone(e['checks']['source_support']['passed'])


if __name__=='__main__':unittest.main()
