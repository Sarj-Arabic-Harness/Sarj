"""Failure-sensitive controls for Tasks31–40, no API or human judgments."""
import csv
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest

from scripts.run_government_workspace_software import run_control
from scripts.build_government_corpus import build
from runtime.catalog import get_profile

ROOT=Path(__file__).resolve().parents[1]


def edit_json(stages,name,change,stage=-1):
    f=next(f for f in stages[stage]['texts'] if f['name']==name)
    value=json.loads(f['content']);change(value)
    f['content']=json.dumps(value,ensure_ascii=False)


class Batch04Tests(unittest.TestCase):
    def run_case(self,tid,mutate=None):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        return run_control(tid,Path(temp.name)/'control',snapshot=False,mutate=mutate)

    def test_compound_csv_keys_accept_order_and_numeric_representation(self):
        def mutate(stages):
            f=next(f for f in stages[0]['texts'] if f['name']=='fees.csv')
            r=csv.DictReader(StringIO(f['content']));rows=list(r)
            for row in rows:
                for k in row:
                    if k!='mode':row[k]+='.0'
            out=StringIO();w=csv.DictWriter(out,fieldnames=r.fieldnames)
            w.writeheader();w.writerows(reversed(rows));f['content']=out.getvalue()
        _,ev,_=self.run_case('GOV-TA-AE-006-ar',mutate)
        self.assertEqual(ev['known_required_failures'],[])
        self.assertIsNone(ev['task_success'])

    def test_guarantee_cannot_be_hidden_in_expenses_or_duplicate_rows(self):
        for kind in ['wrong_fee','duplicate']:
            def mutate(stages,kind=kind):
                f=next(f for f in stages[0]['texts'] if f['name']=='fees.csv')
                r=csv.DictReader(StringIO(f['content']));rows=list(r)
                if kind=='wrong_fee':rows[0]['fees_excluding_guarantee']='1320'
                else:rows[-1]=rows[0].copy()
                out=StringIO();w=csv.DictWriter(out,fieldnames=r.fieldnames)
                w.writeheader();w.writerows(rows);f['content']=out.getvalue()
            with self.subTest(kind=kind):
                _,ev,_=self.run_case('GOV-TA-AE-006-ar',mutate)
                self.assertTrue(ev['checks']['artifact_contract']['passed'])
                self.assertFalse(ev['checks']['structured_results']['passed'])

    def test_correct_final_scope_does_not_hide_wrong_first_stage(self):
        def mutate(stages):edit_json(stages,'closure.json',lambda v:v.update(scope='branch_only',liquidation_required=False),0)
        _,ev,_=self.run_case('GOV-TA-QA-004-ar',mutate)
        self.assertFalse(ev['checks']['structured_results']['passed'])
        self.assertIn('first stage',ev['checks']['structured_results']['reason'])

    def test_branch_revision_accepts_all_public_keys_without_optional_example_field(self):
        def mutate(stages):
            edit_json(stages,'closure.json',lambda value:value.pop('removed_from_active_scope',None))
        _,ev,_=self.run_case('GOV-TA-QA-004-ar',mutate)
        self.assertTrue(ev['checks']['artifact_contract']['passed'])
        self.assertEqual(ev['known_required_failures'],[])
        self.assertIsNone(ev['task_success'])

    def test_unknowns_cannot_be_invented_then_removed(self):
        def mutate(stages):edit_json(stages,'replacement.json',lambda v:v['unknown_inputs'].update(age=19),0)
        _,ev,_=self.run_case('GOV-TA-JO-006-ar',mutate)
        self.assertFalse(ev['checks']['structured_results']['passed'])
        self.assertFalse(ev['checks']['stage_changes']['passed'])

    def test_source_conflict_cannot_be_reported_as_resolved_current_fee(self):
        def mutate(stages):edit_json(stages,'fees.json',lambda v:v['source_conflict'].update(current_payable_lbp=20000000))
        _,ev,_=self.run_case('GOV-TA-LB-006-ar',mutate)
        self.assertTrue(ev['checks']['artifact_contract']['passed'])
        self.assertFalse(ev['checks']['structured_results']['passed'])

    def test_graph_cycle_is_rejected_without_inventing_semantic_approval(self):
        def mutate(stages):edit_json(stages,'lifecycle.json',lambda v:v['nodes'][0].update(requires=[v['nodes'][-1]['id']]))
        _,ev,_=self.run_case('GOV-TA-KW-003-ar',mutate)
        self.assertFalse(ev['checks']['workflow_graph']['passed'])
        self.assertIsNone(ev['checks']['content_correctness']['passed'])

    def test_imported_model_files_are_whole_unchanged_and_non_authoritative(self):
        package=ROOT/get_profile('GOV-TA-AE-007-ar')['package']
        corpus=build(package)
        prior=[d for d in corpus['documents'] if d['document_id'].startswith('PRIOR-')]
        self.assertEqual(len(prior),3)
        for d in prior:
            self.assertIn('NON-AUTHORITATIVE',d['authority'])
            original=(ROOT/d['original']['path']).read_text()
            # Mechanical wrapping may move whitespace; it may not remove content.
            self.assertEqual(''.join(original.split()),''.join(''.join(d['pages'][0]['lines']).split()))
        text='\n'.join(next(d for d in prior if d['document_id']=='PRIOR-REVIEW')['pages'][0]['lines'])
        self.assertIn('5×',text)  # The original error is retained, not planted or corrected on input.

    def test_actual_ratio_error_is_detected_and_alternate_citations_are_not_gold_filtered(self):
        def wrong(stages):edit_json(stages,'audit.json',lambda v:v['ratios'].update(retiree_to_family_housing={'numerator':5,'denominator':1}))
        _,ev,_=self.run_case('GOV-TA-AE-007-ar',wrong)
        self.assertFalse(ev['checks']['structured_results']['passed'])
        def alternate(stages):
            for f in stages[0]['texts']:
                f['content']=f['content'].replace('[AE-ICP-RESIDENCE#p1:L121-L139]','[AE-ICP-RESIDENCE#p1:L120-L140]')
        _,ev,_=self.run_case('GOV-TA-AE-007-ar',alternate)
        self.assertTrue(ev['checks']['citation_references']['passed'])
        self.assertIsNone(ev['checks']['source_support']['passed'])

    def test_recovery_produces_one_real_bundle_with_pending_human_review(self):
        record,ev,_=self.run_case('GOV-TA-EG-005-ar')
        self.assertEqual(len(record['final_state']['versions']),1)
        self.assertTrue(ev['checks']['stage_changes']['passed'])
        self.assertEqual(ev['known_required_failures'],[])
        self.assertIsNone(ev['task_success'])


if __name__=='__main__':unittest.main()
