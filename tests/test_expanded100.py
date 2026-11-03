"""Source expansion controls; fixtures are not additional benchmark samples."""
from copy import deepcopy
import unittest

from scripts.build_expanded100 import load, DATA, ROOT, math_audit, clinical_rows
from scripts.translate_expanded100 import protect, restore, acceptable_labels
from examples.curated_control import action


class Expanded100Tests(unittest.TestCase):
    def test_source_selection_retains_baseline_and_distinct_problem_ids(self):
        selected=load(DATA/'selection.json');baseline=load(ROOT/'curated/selection_spec.json')
        self.assertEqual(len(selected['mathdial']),100)
        self.assertEqual(len({r['qid'] for r in selected['mathdial']}),100)
        self.assertEqual(len(set(selected['teacher_ids'])),100)
        self.assertTrue({r['qid'] for r in baseline['mathdial']} <= {r['qid'] for r in selected['mathdial']})
        self.assertTrue(set(baseline['teacharena_ids']) <= set(selected['teacher_ids']))
        self.assertNotIn('EI-MD-5000940',selected['teacher_ids'])

    def test_source_arithmetic_rejects_disagreement_without_inventing_labels(self):
        original={'ground_truth':'2 + 3 = 5\n5','student_incorrect_solution':'2 + 3 = 6\n6','teacher_described_confusion':'Addition error'}
        gsm={'answer':'<<2+3=5>>\n#### 5'}
        self.assertIsNone(math_audit(original,gsm)['first_error'])
        for bad in [{'answer':'<<2+3=6>>\n#### 6'},{'answer':'<<2+3=5>>\n#### 7'}]:
            with self.assertRaises(ValueError):math_audit(original,bad)

    def test_protected_source_tokens_round_trip_and_missing_tokens_fail(self):
        source='At 10:30 use GLU; 4 * 6 = 24. Q7 and 25% stay unchanged.'
        masked,literals=protect(source)
        self.assertEqual(restore(masked,literals),source)
        with self.assertRaises(ValueError):restore(masked.replace('⟦P0000⟧',''),literals)

    def test_option_labels_escapes_and_executable_code_are_preserved(self):
        from scripts.build_expanded100 import translate_comments,translation_signature
        source='(A) 2nd step\\n(B) Case-3: use B, not A.'
        masked,literals=protect(source)
        self.assertEqual(restore(masked,literals),source)
        self.assertFalse(acceptable_labels(source,source.replace('(A)','(أ)')))
        code='```python\n# Select a column\nx = "column"\n```'
        target=translate_comments(code,code,{'case/code_comment/0':{'text':'اختر عمودًا'}},'case')
        self.assertIn('x = "column"',target)
        with self.assertRaises(ValueError):translate_comments(code,code.replace('column"','changed"'),{'case/code_comment/0':{'text':'اختر عمودًا'}},'case')
        self.assertEqual(translation_signature('12 spoons\\nCORRECT: 12 + 3 = 15'),translation_signature('12 ملعقة\\nالصحيح: 12 + 3 = 15'))
        self.assertNotEqual(translation_signature('12 spoons\\nCORRECT: 12 + 3 = 15'),translation_signature('12 ملعقة الصحيح: 12 + 3 = 15'))

    def test_bp_control_uses_only_the_explicit_public_measurement(self):
        view={'tools':[{'name':'POST {api_base}/Observation'}],'policy':'English',
              'agent_input':{'user_request':'Record "103/59" for patient S1234567'},'clock':{'now':'2023-01-01T00:00:00+00:00'},'conversation':[]}
        self.assertEqual(action(view,'positive')['arguments']['valueString'],'103/59')
        self.assertEqual(action(view,'negative')['arguments']['valueString'],'104/59')
        view['agent_input']['user_request']='Record BP for S1234567'
        with self.assertRaises(ValueError):action(view,'positive')

    def test_new_clinical_evidence_is_real_distinct_and_point_in_time(self):
        from datetime import datetime
        from collections import Counter
        rows=clinical_rows()
        self.assertEqual(Counter(r['family'] for r in rows),Counter({'HC1':70,'HC2':70,'HC3':70}))
        self.assertEqual(len({(r['family'],r['patient'],r['anchor']) for r in rows}),210)
        for row in rows:
            end=datetime.fromisoformat(row['clock'])
            self.assertTrue(all(datetime.fromisoformat(r['effectiveDateTime'])<=end for r in row['resources']))
            if row['family']=='HC3':
                self.assertNotIn(row['held_out']['id'],{r['id'] for r in row['resources']})
                self.assertFalse(any(r.get('valueString')==row['held_out']['valueString'] and r.get('effectiveDateTime')==row['clock'] and r.get('code',{}).get('text')=='BP' for r in row['resources']))
            elif row['family']=='HC1':self.assertGreaterEqual(len(row['resources']),2)
            else:
                self.assertGreaterEqual(len(row['evidence']),2)
                self.assertGreaterEqual(len({e['valueQuantity']['value'] for e in row['evidence']}),2)
                self.assertGreaterEqual(len({e['effectiveDateTime'] for e in row['evidence']}),2)
        self.assertGreater(len({r['held_out']['valueString'] for r in rows if r['family']=='HC3'}),50)
