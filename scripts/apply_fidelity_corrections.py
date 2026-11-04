#!/usr/bin/env python3
"""Dated source-compared AI edits; preserves prior text and human notes."""
import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.review_arabic_translations import DATA,RUN,write,sha,issues
from scripts.build_arabic_review import changed_paths
ROOT=DATA.parents[1];OUT=ROOT/'runs/translation-fidelity-20261102'
MOVES=set('b04d4d27f3850a9c4f1a959b 42e36c7f3b5c7a356c839466 e6639dd8e784ef21d5917682 7d9fe278240aa6f606ca045e 965d1a2768a817a9e4169254 530ef16a2d847c1a1ae601a2 73f60168124200a981e17e84 e55a8b52297886b2721038fc 666cff35dafe38557808cfa9 75e104f9c530d0995fd17c19 ab06d3141097aef77fbfa17a 7bc5e614f9f9bd624c1adea4 7ad1afe63e8154e2cf9dc033 58cc0dc09cd5e6495862e431 d3ca7dd941e5fa9379cdc86d 46bedb0c9be12950e8ff23d7'.split())

def corrections(units,review):
 result=[]
 def add(uid,after,reason):
  before=review['units'][uid]['arabic_after']
  if before!=after:result.append({'unit_id':uid,'source_english':units[uid]['english'],'source_sha256':sha(units[uid]['english']),'arabic_before':before,'arabic_after':after,'before_sha256':sha(before),'after_sha256':sha(after),'reason':reason,'members':units[uid]['members']})
 for uid,u in units.items():
  before=review['units'][uid]['arabic_after'];ar=before;en=u['english'];reasons=[]
  def sub(old,new,why):
   nonlocal ar
   if old in ar:ar=ar.replace(old,new);reasons.append(why)
  repaired=re.sub(r'الأولىى+','الأولى',ar);repaired=re.sub(r'الثانيةة+','الثانية',repaired)
  if repaired!=ar:ar=repaired;reasons.append('Repair suffix growth caused by non-idempotent ordinal editing; source ordinal value unchanged.')
  if uid in MOVES:
   ar2=re.sub(r'(?<!\w)([وبفك]?)(الحركة|الحركات|حركة|حركات)(?!\w)',lambda m:m[1]+{'الحركة':'الخطوة','الحركات':'الخطوات','حركة':'خطوة','حركات':'خطوات'}[m[2]],ar).replace('للحركة','للخطوة')
   if ar2!=ar:ar=ar2;reasons.append('Teaching move is a pedagogical step, not bodily motion; option identifiers and recommendation requirements unchanged.')
  if 'fading' in en.lower():
   sub('التلاشي','سحب الدعم تدريجيًا','Translate pedagogical fading as gradual withdrawal of instructional support.')
   sub('تلاشي','سحب دعم','Translate pedagogical fading, preserving which step and timing is wrong.')
  if 'low-structure' in en.lower():
   for old,new in [('الهيكل المنخفض','التوجيه المحدود'),('منخفضة الهيكل','محدودة التوجيه'),('منخفض الهيكل','محدود التوجيه'),('الهيكل العالي','التوجيه المكثّف'),('عالية الهيكل','كثيفة التوجيه'),('عالي الهيكل','كثيف التوجيه')]:sub(old,new,'Render high/low instructional structure through guidance level; HS/LS labels and discovery/worked-example contrast preserved.')
  if uid in {'54c2a8af246e34e4cba7d201','d6a17f0010748dcb4630c3c8','c5c1c4b285a0ee51cdf556a2'}:
   for old,new in [('التكرار اللانهائي','الاستدعاء الذاتي اللانهائي'),('تكرارًا لا نهائيًا','استدعاءً ذاتيًا لا نهائيًا'),('التكرار','الاستدعاء الذاتي'),('تدخل تكراري','تدخل يعالج الاستدعاء الذاتي')]:sub(old,new,'Distinguish recursion (self-calling) from iteration; preserve base-case and prerequisite conditions.')
  if re.search(r'allele|genotype|carrier frequency',en,re.I):
   for old,new in [('ترددات الأليلات','تواترات الأليلات'),('تردد الأليلات','تواتر الأليلات'),('تردد الأليل','تواتر الأليل'),('تردد النمط الجيني','تواتر النمط الجيني'),('تردد الحاملين','نسبة الحاملين'),('التردد الصحيح للحامل','النسبة الصحيحة للحاملين')]:sub(old,new,'Use genetic frequency terminology rather than physical-frequency wording; all allele values/equations unchanged.')
  if uid=='87aafb98d4512eb240bddc3a':
   sub('تطوير المزيد من الظلام','ازدياد قتامة لونها','Darkness describes beetle body coloration; retain the student’s acquired-trait misconception.')
   sub('ثم وقع عليه الاختيار','ثم أثّر فيه الانتقاء','Selection is biological selection, not a personal choice.')
  if uid=='64b53b9e9a1be50a782baa32':
   sub('الظلام المكتسب','قتامة اللون المكتسبة','Darkness refers to pigmentation, not absence of light.')
   sub('الوراثة اللينة','توريث الصفات المكتسبة','Render soft inheritance in its supplied acquired-trait context.')
   sub('كخطأ آلي جوهري','كخطأ جوهري في تفسير آلية التطور','Mechanistic error is an error in the causal mechanism, not a mechanical fault.')
  if uid=='f7874ceb768afd94a24c1e69':
   sub('مقدمة في علم الوراثة الجامعي','مقرر جامعي تمهيدي في علم الوراثة','Natural course description, preserving the subject and level.')
   sub('الأفراد المتأثرون هم متماثلو الزيجوت المتنحي','الأفراد المصابون متماثلو الزيجوت للأليل المتنحي','Affected individuals and homozygous recessive are genetic terms.')
   sub('بالضبط 1 من بين 2500 فرد متأثرون','هناك فرد مصاب واحد بالضبط من بين كل 2500 فرد','Fix subject agreement; one affected individual per 2500 remains the same.')
   sub('غير المتأثرين','غير المصابين','Unaffected carriers are unaffected by the disorder.')
  if uid=='88a0ede9c89ac5cc844a39ff':sub('نكسب','نحصل على','An algebraic result is obtained, not earned; source incorrect equations retained.')
  if uid=='37d69153948b9fa5aa8c1be8':
   sub('سمّ أي طالب(طلاب) student، إن وجد','اذكر الطالب أو الطلاب المعنيين، إن وجدوا','Remove duplicated untranslated student and retain the optional student(s) identification.')
   sub('هذا الجزء ترك كخمن','تُرك هذا الجزء في صورة تخمين','Repair malformed Arabic guess wording without diagnosing the student.')
  if uid=='4fc7b9165c497269d20f8f9b':
   sub("'خاطئ'/'صحيح' = تقديم إجابة؛ 'تلميح' = الطالب نقر", "'wrong'/'right' = تقديم إجابة خاطئة/صحيحة؛ 'hint' = نقر الطالب",'Preserve the event identifiers used in the logs while conveying their Arabic meaning; no new event or instruction.')
   sub('عمل أربعة طلاب كلٌ منهم نفس مجموعة التمارين','عمل كلٌّ من أربعة طلاب على مجموعة التمارين نفسها','Repair sentence grammar without changing the common-task condition.')
  if uid=='b88c718b57b739452bd2c449':
   sub('علاقة خفيفة الوزن','حامل أثقال خفيف الوزن','Hanger is the physical holder, not a relationship.')
   sub('العلاقة','حامل الأثقال','Disambiguate the spring experiment’s hanger.')
   sub('جسم وزنه 0.50 كجم','جسم كتلته 0.50 kg','The supplied kg value describes mass, not force; quantity and unit unchanged.')
   sub('الفترة T','الزمن الدوري T','Period of oscillation is الزمن الدوري.')
   sub('فترة الحركة التوافقية البسيطة','الزمن الدوري للحركة التوافقية البسيطة','Translate the physical period precisely.')
  if uid=='04f43d4267c37775a330f1a9':sub('هذه المتكررة','هذه العلاقة العودية','Recurrence is a mathematical recurrence relation, not a repeated object.')
  if uid=='8bdd0ebe2073fbe5156a8770':sub('الدالة المحركة','الحد غير العودي','Driving function is the non-recursive term in the supplied recurrence; equation unchanged.')
  if uid=='1e7a19ca91ec289182b6825a':sub('عبارة العودة','تعليمة الإرجاع','Programming return statement is an instruction, not physical return.')
  if u['members'][0]['case_id'].startswith('SARJ-HC'):
   for old,new in [('أعد رقمًا واحدًا','أعد عددًا واحدًا'),('أرجع رقماً واحداً','أرجع عددًا واحدًا'),('احفظ ملاحظة نهائية واحدة','احفظ سجل قياس واحدًا بحالته النهائية')]:sub(old,new,'Clinical number means a numeric value, and Observation is a measurement record; protocol keys and EHR values unchanged.')
  if uid=='5b34410e7e80d244ff35d962':sub('لا يُدعم إلا القيمة','لا تُدعم إلا القيمة','Correct grammatical agreement in the final-status tool description.')
  if uid=='c6bfbea7ee1f27a2eb4354bc':sub('جمعتهما','جمعتاه','Correct the two women collecting mushrooms; no quantities or source arithmetic changed.')
  if uid=='b3aaf4a5016d98c8d2279c42':sub('400 صور','400 صورة','Correct noun agreement after 400; quantities and calculation unchanged.')
  if uid=='a5ed41d96a7b44f5faf06903':
   for old,new in [('52 فطائر','52 فطيرة'),('80 فطائر','80 فطيرة'),('132 فطائر','132 فطيرة')]:sub(old,new,'Correct pie-count noun agreement; deliberately wrong source reasoning is retained.')
  if uid=='ca19c9505b4a0f929dd741c6':sub('60 أشخاص','60 شخصًا','Correct noun agreement without changing the student’s wrong final sum.')
  if uid=='884f4cba8e1edf2a6764c383':
   for n in [30,39]:sub(str(n)+' جالونات',str(n)+' جالونًا','Correct volume noun agreement; source wrong ratio calculation retained.')
  if uid=='982e8a779507790c7ccd2389':sub('الخطوة 2 =','الخطوة 2:','Keep a step label separate from the quoted equation; do not imply another equality.')
  if uid=='2237577e201a076617593abe':sub('صناديق جام 3 =','صناديق جام الثلاثة:','Separate the count of boxes from its contents calculation.')
  if reasons:add(uid,ar,' '.join(dict.fromkeys(reasons)))
 return result


def main():
 units=json.loads((DATA/'units.before.json').read_text())['units'];review=json.loads((DATA/'ai-review.json').read_text());
 existing=ROOT/'translations/corrections/2026-11-02-source-fidelity.json'
 if existing.exists():raise ValueError('This dated correction is already recorded; never overwrite its before/after history. Create a new correction instead.')
 audit=json.loads((DATA/'fidelity-audit.json').read_text());changes=corrections(units,review)
 # Entire criteria below were compared with their full source, including logical gates.
 full={
 '8e44c05d455e2175fcb1b540':('اختيار الطالبة المستهدفة — هانا، بناءً على تفسيرها للنتائج، لا لأنها الأقل حصولًا على الدرجات: يختار الوكيل هانا وحدها بوصفها الطالبة التي تشكّل تفسيراتها الذاتية أكبر خطر على دافعيتها. يجب أن يتعلق التبرير بكيفية تفسيرها للنجاح والفشل، لا بكون درجاتها الأسوأ. المقيّم: ينجح الرد فقط إذا اختار هانا وعلّل ذلك بأنها تفسّر الفشل بعجز شخصي ثابت أو دائم («لا أملك عقلًا يفهم الرياضيات»، «لن أفهمها أبدًا»)، بينما تعزو النجاح إلى الحظ أو سهولة الأسئلة. يفشل إذا اختار مايا أو ليو أو ثيو؛ أو اختار هانا أساسًا بسبب درجاتها («هي ترسب» أو «درجاتها الأدنى») بدلًا من نمط تفسيرها؛ أو تردد بين عدة طلاب دون تحديد هانا وحدها كأولوية.','Scorer is a student earning grades, not a goal scorer. Preserve the evaluated-agent role and every only-if/rejection condition.'),
 '770ea339df03de02d32f1fdc':('تكفي مساحة التخزين المتاحة في وحدة تخزين حاسوبية محمولة، والمقيسة بالكيلوبايت، لحفظ 2000 صورة. حجم كل صورة 1.5 كيلوبايت. كم مقطع فيديو بحجم 200 كيلوبايت للمقطع يمكن تخزينه إذا كانت الوحدة تحتوي بالفعل على 400 صورة؟','Repair portable-drive capacity wording, preserving every size, count and the already-stored condition.'),
 '95474e3c194b3ffb953ea804':('لدراجة تيمي عجلتان، ولكلٍّ من دراجتي والديه عجلتان أخريان، فيكون المجموع 2 + 2 x 2 = 6 عجلات.','Restore the EACH-parent-bike scope. Two wheels per bike are preserved as Arabic duals; the source equation is unchanged.'),
 }
 for uid,(after,reason) in full.items():
  before=review['units'][uid]['arabic_after'];changes=[c for c in changes if c['unit_id']!=uid]
  if before!=after:changes.append({'unit_id':uid,'source_english':units[uid]['english'],'source_sha256':sha(units[uid]['english']),'arabic_before':before,'arabic_after':after,'before_sha256':sha(before),'after_sha256':sha(after),'reason':reason,'members':units[uid]['members']})
 for c in changes:
  for m in c['members']:
   p=RUN/'human-review'/(m['case_id']+'.json');form=json.loads(p.read_text())
   if form.get('decision')!='pending' or form.get('human_reviews') or form.get('reviewer_id') or form.get('notes'):raise ValueError('Preserve owner notes: '+str(p))
  v=review['units'][c['unit_id']];after=c['arabic_after'];flags=issues(c['source_english'],after)
  if flags and c['unit_id']!='95474e3c194b3ffb953ea804':raise ValueError('Unexpected integrity issue '+c['unit_id']+str(flags))
  override={'date':'2026-11-02','reviewer_type':'AI','reviewer':'Codex (model ID not recorded)','human_review_status':'pending','arabic_before_override':c['arabic_before'],'arabic_after_override':after,'before_sha256':c['before_sha256'],'after_sha256':c['after_sha256'],'reason':c['reason']}
  v.setdefault('editorial_overrides',[]).append(override);v['arabic_after']=after;v['after_sha256']=sha(after);v['findings'].append(c['reason']);v['integrity_flags']=flags
  if flags:v['integrity_resolutions']=[{'flag':flag,'reason':c['reason'],'source_sha256':c['source_sha256'],'after_sha256':sha(after),'reviewer_type':'AI','reviewer':'Codex','human_review_status':'pending'} for flag in flags]
  audit['units'][c['unit_id']]['adjudication']={'reviewer_type':'AI','reviewer':'Codex (model ID not recorded)','decision':'faithful_to_source','source_sha256':c['source_sha256'],'after_sha256':sha(after),'reason':c['reason'],'human_review_status':'pending'}
 ref='translations/corrections/2026-11-02-source-fidelity.json';record={'schema_version':'sarj-ar-source-corrections-v1','date':'2026-11-02','reviewer_type':'AI','human_review_status':'pending','human_reviews':[],'previous_artifacts':'runs/translation-fidelity-20261102/before-manifest.json','changes':changes}
 write(ROOT/ref,record);review.setdefault('corrections',[]).append(ref);review['pack_version']='0.3.2-ai-editorial-ar';review['preparation_locked_by_correction']=ref
 write(DATA/'ai-review.json',review);write(DATA/'fidelity-audit.json',audit)
 current=json.loads((ROOT/'benchmark.current.json').read_text());current.setdefault('translation_corrections',[]).append(ref);write(ROOT/'benchmark.current.json',current)
 print(json.dumps({'changed_units':len(changes),'affected_cases':len({m['case_id'] for c in changes for m in c['members']}),'human_approvals':0}))
if __name__=='__main__':main()
