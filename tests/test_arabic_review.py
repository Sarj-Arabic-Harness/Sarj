"""Versioned AI translation edits preserve original task and review contracts."""
from copy import deepcopy
import json
import unittest
from scripts.audit_arabic_editorial import protect,restore
from scripts.build_arabic_review import changed_paths,permitted_flags,sha,verify,ROOT,DATA
from examples.curated_control import action
from scripts.review_arabic_translations import issues,numbers
from scripts.resolve_arabic_editorial import comment_only
from scripts.finalize_arabic_editorial import number_agreement,ordinal_agreement,earnings_wording
from scripts.audit_source_fidelity import bounded_requests


class ArabicReviewTests(unittest.TestCase):
 def test_failed_auditor_window_does_not_dispatch_the_whole_source_bank(self):
  from threading import Lock
  lock=Lock();calls=[]
  def reject(item):
   with lock:calls.append(item)
   raise RuntimeError('fixture HTTP rejection')
  with self.assertRaisesRegex(RuntimeError,'fixture HTTP rejection'):
   list(bounded_requests(list(range(100)),reject,max_workers=4))
  self.assertLessEqual(len(calls),4)

 def test_ordinal_correction_is_idempotent(self):
  source='السنة الأول والمرة الثاني'
  once=ordinal_agreement(source)
  self.assertEqual(once,'السنة الأولى والمرة الثانية')
  self.assertEqual(ordinal_agreement(once),once)

 def test_financial_wording_does_not_corrupt_obtaining_an_equation(self):
  source='لقد حصل على $800.\nبتبسيط المعادلة، نحصل على x = 280.'
  result=earnings_wording(source)
  self.assertIn('لقد كسب $800',result)
  self.assertIn('نحصل على x = 280',result)
  self.assertEqual(earnings_wording(result),result)

 def test_added_schema_instruction_and_corrupted_suffix_are_detected(self):
  self.assertIn('unsupported_schema_instruction',issues('Return an object with diagnosis and hint.','أعد بنية بيانات وفق مخطط الاستجابة.'))
  self.assertIn('corrupted_ordinal_suffix',issues('first year','السنة الأولىىى'))

 def test_factorial_is_not_silently_turned_into_not_equal(self):
  self.assertIn('factorial_expression_difference:0! = 1',issues('because 0! = 1','لأن 0 != 1'))
  self.assertNotIn('factorial_expression_difference:0! = 1',issues('because 0! = 1','لأن 0! = 1'))

 def test_comment_translation_does_not_allow_a_fixed_student_program(self):
  source='```python\nx = scores # save original\n```'
  self.assertTrue(comment_only(source,'```python\nx = scores # احفظ الأصل\n```'))
  self.assertFalse(comment_only(source,'```python\nx = scores.copy() # احفظ الأصل\n```'))

 def test_number_agreement_preserves_values_and_code(self):
  source='في 20 أيام، توجد 9 سيارة و55 بطاقات. `9 سيارة`'
  after=number_agreement(source)
  self.assertIn('20 يوم',after);self.assertIn('9 سيارات',after);self.assertIn('55 بطاقة',after)
  self.assertIn('`9 سيارة`',after);self.assertEqual(numbers(source),numbers(after))

 def test_missing_data_identifiers_are_detected(self):
  self.assertIn('missing_source_identifier:torque_equilibrium',issues('KC torque_equilibrium','مكوّن معرفي'))

 def test_deliberately_wrong_student_equations_cannot_be_reordered_or_removed(self):
  source='The student wrote 3 x 10 = 30, then 30 x 3 = 90, for 180 stickers.'
  masked,literals=protect(source)
  self.assertEqual(restore(masked,literals),source)
  with self.assertRaises(ValueError):restore(masked.replace('⟦P0000⟧',''),literals)
  if len(literals)>1:
   with self.assertRaises(ValueError):restore(masked.replace('⟦P0000⟧','TEMP').replace('⟦P0001⟧','⟦P0000⟧').replace('TEMP','⟦P0001⟧'),literals)

 def test_integrity_exception_is_bound_to_exact_text_and_ai_attribution(self):
  source='A 2 car garage.';after='مرآب يتسع لسيارتين.'
  u={'english':source};v={'arabic_after':after,'integrity_resolutions':[{'flag':'numeric_inventory_difference','source_sha256':sha(source),'after_sha256':sha(after),'reviewer_type':'AI','reason':'Arabic dual preserves two cars.'}]}
  self.assertEqual(permitted_flags('unit',u,v),[])
  v['arabic_after']='مرآب يتسع لأربع سيارات.'
  self.assertTrue(permitted_flags('unit',u,v))

 def test_contract_diff_detects_schema_and_nested_key_changes(self):
  a={'tools':[{'name':'GET','parameters':{'patient':{'type':'string','description':'Patient ID'}}}]};b=deepcopy(a)
  b['tools'][0]['parameters']['patient']['type']='number'
  self.assertEqual(changed_paths(a,b),[('tools',0,'parameters','patient','type')])
  b=deepcopy(a);b['tools'][0]['name']='READ'
  self.assertEqual(changed_paths(a,b),[('tools',0,'name')])

 def test_clinical_controls_accept_arabic_quote_style_without_private_answers(self):
  view={'tools':[{'name':'POST {api_base}/Observation'}],'policy':'العربية','agent_input':{'user_request':'سجّل قياس الضغط «103/59» للمريض S1234567.'},'clock':{'now':'2023-01-01T00:00:00+00:00'},'conversation':[]}
  self.assertEqual(action(view,'positive')['arguments']['valueString'],'103/59')
  view['agent_input']['user_request']='سجّل «103/59» أو «105/60» للمريض S1234567.'
  with self.assertRaises(ValueError):action(view,'positive')

 def test_active_editorial_revision_has_zero_fabricated_human_reviews(self):
  current=json.loads((ROOT/'benchmark.current.json').read_text())
  if not current.get('translation_revision'):self.skipTest('Editorial revision not activated')
  result=verify();self.assertEqual(result['cases'],500);self.assertEqual(result['human_review_status'],'pending')
  review=json.loads((DATA/'ai-review.json').read_text())
  for unit in review['units'].values():
   self.assertEqual(unit['reviewer_type'],'AI');self.assertEqual(unit['human_reviews'],[]);self.assertEqual(unit['human_review_status'],'pending')
