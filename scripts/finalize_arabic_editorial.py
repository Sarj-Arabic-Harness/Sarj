#!/usr/bin/env python3
"""Named Codex AI editorial overrides, with immutable before/after history."""
import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from copy import deepcopy
from scripts.review_arabic_translations import DATA,RUN,write,sha,issues
from scripts.audit_arabic_editorial import restore

COMMENTS={
 '# "save the original list before I change it"':'# "احفظ القائمة الأصلية قبل أن أغيّرها"',
 '# add a bonus score':'# أضف درجة إضافية',
 '# student says: "make a copy called new"':'# يقول الطالب: "أنشئ نسخة باسم new"',
 '# prints [75, 85, 95]':'# يطبع [75, 85, 95]',
 '# student EXPECTED [70, 80, 90]':'# كان الطالب يتوقع [70, 80, 90]',
 '# student expects [75, 85, 95]':'# يتوقع الطالب [75, 85, 95]',
 '# student expects [70, 80, 90]  (UNCHANGED)':'# يتوقع الطالب [70, 80, 90]  (دون تغيير)',
}
NOUNS=[('دقيقة','دقائق'),('ساعة','ساعات'),('سنة','سنوات'),('شهر','أشهر'),('يوم','أيام'),('طالب','طلاب'),('طالبة','طالبات'),('سيارة','سيارات'),('ورقة','أوراق'),('بطاقة','بطاقات'),('رزمة','رزم'),('مجموعة','مجموعات'),('ملصق','ملصقات'),('عبوة','عبوات'),('علبة','علب'),('شريحة','شرائح'),('كوب','أكواب'),('رغيف','أرغفة'),('زجاجة','زجاجات'),('فيديو','فيديوهات'),('جزء','أجزاء'),('فرد','أفراد'),('فيلم','أفلام'),('درجة','درجات'),('خطوة','خطوات'),('دولار','دولارات'),('سنت','سنتات'),('متر','أمتار'),('لتر','لترات'),('ميل','أميال'),('أونصة','أونصات'),('بوصة','بوصات')]

def number_agreement(text):
 forms={form:(single,plural) for single,plural in NOUNS for form in (single,plural)}
 pattern=re.compile(r'(?<![A-Za-z0-9_.])(\d+(?:,\d{3})*(?:\.\d+)?)(\s+)('+ '|'.join(sorted(forms,key=len,reverse=True))+r')(?:[\u064b-\u065f]+ا?|ا[\u064b-\u065f]+)?(?=\s|[.,،؛:!?]|$)')
 def replace(m):
  n=float(m[1].replace(',',''));single,plural=forms[m[3]]
  if n<=2:return m.group()
  noun=plural if n.is_integer() and 3<=n<=10 else single
  return m[1]+m[2]+noun
 # Code and inline literals are immutable, including code comments separately
 # reviewed above. This rule changes Arabic noun agreement, never quantities.
 chunks=re.split(r'(```[\s\S]*?```|`[^`\n]+`)',text)
 return ''.join(s if i%2 else pattern.sub(replace,s) for i,s in enumerate(chunks))

def ordinal_agreement(text):
 # Whole words only: matching a prefix of الأولى repeatedly appended another ى.
 text=re.sub(r'السنة الأول\b','السنة الأولى',text)
 return re.sub(r'المرة الثاني\b','المرة الثانية',text)

def earnings_wording(text):
 # Earnings statements only. A substring replacement corrupted نحصل على
 # (we obtain an algebraic result) into نكسب (we earn).
 return re.sub(r'(?m)^(لقد )?حصل على',lambda m:('لقد ' if m[1] else '')+'كسب',text)
def main():
 units=json.loads((DATA/'units.before.json').read_text());review=json.loads((DATA/'ai-review.json').read_text())
 if review.get('preparation_locked_by_correction'):raise ValueError('Historical preparation is superseded by versioned corrections; use build_arabic_review.py to materialize the current text.')
 def edit(uid,after,reason):
  v=review['units'][uid]
  if v.get('human_reviews') or v.get('human_review_status')!='pending':raise ValueError('Preserve existing human review; start a separate revision instead')
  if v['arabic_after']==after:return
  before=v['arabic_after'];write(RUN/'superseded'/f'{uid}-{sha(before)[:16]}.json',v)
  v.setdefault('editorial_overrides',[]).append({'reviewer_type':'AI','reviewer':'Codex (model ID not recorded)','human_review_status':'pending','arabic_before_override':before,'arabic_after_override':after,'before_sha256':sha(before),'after_sha256':sha(after),'reason':reason})
  v['arabic_after']=after;v['after_sha256']=sha(after);v['findings'].append(reason);v['integrity_flags']=issues(units['units'][uid]['english'],after)
 # Seven rejected drafts lost header values or the explicit 60% premise.
 # Repair those exact omissions before assembling the translated paragraphs.
 latest={}
 for path in sorted((RUN/'segment-receipts').glob('*.json'),key=lambda p:p.stat().st_mtime):
  raw=json.loads(path.read_text())
  if not review['units'][raw['unit_id']].get('constrained_repair'):latest[raw['unit_id']]=(path,raw)
 for uid,(path,raw) in latest.items():
  vals=json.loads(raw['response']['choices'][0]['message']['content']);parts=list(raw['parts'])
  if uid in {'78063476e64fa34fda7b2d2d','9388b992028b0ada045f2455'}:
   subject='الإحصاء' if uid.startswith('7806') else 'التفاضل والتكامل AB'
   vals['0']='فيما يأتي نص حرفي من أسئلة الإجابة الحرة (FRQ) لاختبار AP في '+subject+' لعام ⟦P0000⟧، السؤال ⟦P0001⟧(b):'
  else:
   vals['0']='مهم: جميع البيانات اللازمة مرفقة أدناه. هذه مهمة استدلال؛ حلّل البيانات مباشرة. من اختبار منتصف الفصل للمقرر ⟦P0000⟧ في خريف ⟦P0001⟧ (⟦P0002⟧ طالبًا، ⟦P0003⟧ سؤالًا):'
   if uid=='02774e88f1688c230cd3763b':vals['0']=vals['0'][:-1]+'، فيما يأتي معدلات النجاح في المكوّنات المعرفية ⟦P0004⟧ المرتبطة بالاستدعاء الذاتي:'
  if uid=='532c4df1d78e8c59c45493cd':
   for key,value in vals.items():
    if 'لفشل الطلاب في LOTP' in value:vals[key]=value.replace('لفشل الطلاب في LOTP','لفشل ⟦P0006⟧ من الطلاب في LOTP')
  for i,value in vals.items():parts[int(i)]=restore(value,raw['protected'][i][1])
  after=''.join(parts)
  if uid=='02774e88f1688c230cd3763b':after=after.replace('بالتكرار','بالاستدعاء الذاتي').replace('للتكرار','للاستدعاء الذاتي').replace('التكرار','الاستدعاء الذاتي')
  edit(uid,after,'Codex AI restored the omitted source header year/question number or explicit 60% premise in the paragraph-aligned proposal. No case facts or source judgments changed; recursion is الاستدعاء الذاتي.')
  review['units'][uid]['editorial_overrides'][-1]['source_receipt']=str(path.relative_to(DATA.parents[1]))
  review['units'][uid]['constrained_repair']=True
  review['units'][uid]['repair_method']='paragraph_aligned_MSA_plus_documented_Codex_AI_omission_repair'
 for uid,u in units['units'].items():
  method=u['original_translation']
  if method.get('method')=='direct_assistant_translation' and method.get('model'):
   method['pipeline_metadata_model']=method.pop('model');method['model']=None;method['attribution_note']='The cache names the pipeline OPUS model at top level; this direct-assistant unit does not record its assistant model.'
  elif method.get('method')=='shared bilingual template or assistant draft; exact previous text retained':
   method['method']='unrecorded_at_field_level';method['evidence']='Exact prior task/asset text preserved; shared-template origin is an inference, not a recorded model attribution.'
  review['units'][uid]['original_translation']=deepcopy(method)
  current=review['units'][uid]['arabic_after'];after=current
  for en,ar in COMMENTS.items():after=after.replace(en,ar)
  if after!=current:edit(uid,after,'Translated source Python comments only; executable code, string literals and comment values remain unchanged.')
  # These ordinal suffixes are English prose, not API identifiers.
  after=review['units'][uid]['arabic_after'];ordinals={'1st':'الأول','2nd':'الثاني','3rd':'الثالث','4th':'الرابع','5th':'الخامس','6th':'السادس','7th':'السابع','8th':'الثامن','9th':'التاسع','10th':'العاشر','50th':'الخمسين'}
  if uid=='a2594eb3324576ce2c43c1af':after=after.replace('النسبة المئوية 50th','المئين الخمسين')
  after=re.sub(r'\b(?:'+ '|'.join(ordinals)+r')\b',lambda m:ordinals[m.group()],after)
  after=ordinal_agreement(after)
  if after!=review['units'][uid]['arabic_after']:edit(uid,after,'Rendered English ordinal suffixes as Arabic ordinals with the same numerical meaning; percentile means المئين.')
 uid='a8c35ad7e87cc81c069f59b9'
 edit(uid,'شخّص حل الطالب المرفق. حدّد أول خطأ جوهري، أو وضّح لماذا يكون الحل صحيحًا. قدّم تلميحًا واحدًا محدودًا للخطوة التالية؛ ولا تُكمل المسألة أو تكشف إجابتها النهائية. أعد بنية بيانات تتضمّن حقلين: التشخيص والتلميح.','2026-11-02 user-reported correction: use بنية بيانات for the programming object and remove the schema-reference clause added during the previous AI edit. Preserve the unchanged response schema and technical field names.')
 uid='048a302241082fbc921c3e17'
 after=review['units'][uid]['arabic_after'].replace('التباين VARIATION','التباين');edit(uid,after,'Removed a duplicated untranslated English heading word; the biological concept remains التباين.')
 uid='cbcf70eb82edbf5746ea1193'
 after=review['units'][uid]['arabic_after'].replace('Interactive>Constructive>Active>Passive','تفاعلي > بنائي > نشط > سلبي');edit(uid,after,'Translated the four ICAP engagement labels while preserving their source hierarchy and criterion.')
 uid='735582966c65621be68a7823'
 after=review['units'][uid]['arabic_after']
 for n in (30,60,90):after=after.replace(str(n)+' ملصقات',str(n)+' ملصقًا')
 edit(uid,after,'Corrected Arabic number–noun agreement after the preserved sticker-count equations; the intentionally wrong source arithmetic is unchanged.')
 uid='893b134a90891067abd995d3'
 after=review['units'][uid]['arabic_after'].replace('لحل عدد أقراص الروك','لإيجاد عدد أقراص الروك').replace('لحل C','لإيجاد قيمة C')
 edit(uid,after,'Replaced literal حل العدد with idiomatic إيجاد العدد/القيمة, preserving the source student equations and wrong conclusion.')
 uid='b44e85fac4c9871e7b8ad089'
 after=review['units'][uid]['arabic_after'].replace('(أ، B، C، أو D)','(A، B، C، أو D)')
 edit(uid,after,'Kept the source answer-option identifier A consistent with the unchanged option labels and grading references.')
 corrections={
 '8213c069ce7dbe9da447e58c':{'المكوّن العمودي/المعتدل':'المكوّن العمودي على المنحدر (الناظمي)'},
 'd656fa285716f4a5bb81c933':{'القياسات النسبية/الصيغة':'الحسابات الستوكيومترية/الصيغة'},
 '88a0ede9c89ac5cc844a39ff':{},
 '8f78a9b01f8cda44c5cd206b':{'18 مجموعات':'18 رزم أوراق لعب','جميع 990 البطاقات':'جميع البطاقات وعددها 990'},
 '822c5578bfc54608da596e65':{'6 شهرًا':'6 أشهر','4 شهرًا':'4 أشهر','مدينًا':'مدينةً'},
 '54e90979c9c70042d32e91d1':{'0 != 1':'0! = 1','الخيارات أ، B، وC':'الخيارات A، B، وC','الخيار A (صحيح)':'الخيار A (المحدَّد في المفتاح بأنه الصحيح)','صلاحية البناء':'صدق البناء','يجب أن تضرب العودية':'يجب أن يضرب الاستدعاء الذاتي'},
 'f5eaf273fab80ecd8bb66702':{'نحن نقوم بتدريس متعلم واحد من خلال إجراء مكوّن من خطوة واحدة 4':'نرشد متعلمًا واحدًا عبر إجراء واحد مكوّن من 4 خطوات','على خمسة مسائل':'على خمس مسائل','حل المعدل المجهول':'إيجاد المعدل المجهول','تم تسليم الدعم':'تم نقل مسؤولية تنفيذ الخطوات من النظام إلى المتعلم'},
 '78063476e64fa34fda7b2d2d':{'10 زجاجة':'10 زجاجات','X ~ N(المتوسط=np، الانحراف المعياري=sqrt(np(1-p))) = N(0.062، sqrt(0.0617))':'X ~ N(mu=np, sigma=sqrt(np(1-p))) = N(0.062, sqrt(0.0617))'},
 '9388b992028b0ada045f2455':{'شخّص المفهوم الخاطئ الأساسي وشرح ما يحتاج الطالب إلى ذكره لتبرير كامل.':'شخّص المفهوم الخاطئ الأساسي، ووضّح ما يجب على الطالب ذكره ليكون تبريره كاملًا.'},
 '992c261ccc8774239ca1351d':{'مدرس علوم الحاسوب يراجع تقديم طالب':'مدرّس علوم الحاسوب يراجع عملًا قدّمه طالب'},
 '33fa03879228073de77e7c4e':{'أن قانون الاحتمال الكلي هو الشرط المسبق لنظرية بايز':'أن law_of_total_probability هو الشرط المسبق لـbayes_theorem'},
 'e8d2f60ebdcd1e04328db781':{'نجاح تعريف الاحتمال الشرطي':'النجاح في conditional_probability_definition','الجمع/التهميش عبر الأقسام':'الجمع على أجزاء تقسيم فضاء العينة أو إيجاد الاحتمالات الهامشية'},
 '7c731a08e95e8c1c960ddf78':{'أن حساب القيم الذاتية يتطلب':'أن eigenvalue_computation يتطلب','فضاء صفري غير تافه':'فضاء نواة غير تافه'},
 'f5a99bd2ccb87f61e39b9450':{'في التكرار':'في الاستدعاء الذاتي'},
 }
 for uid,v in list(review['units'].items()):
  after=v['arabic_after']
  if uid=='88a0ede9c89ac5cc844a39ff':after=earnings_wording(after)
  if uid=='8f78a9b01f8cda44c5cd206b':
   after=after.replace('كل مجموعة','كل رزمة أوراق لعب').replace('990 بطاقات','990 بطاقة').replace('30 بطاقات','30 بطاقة').replace('99 بطاقات','99 بطاقة').replace('33 تمزيقات','33 عملية تمزيق')
  if uid=='48cf683a1f37139812847fae':
   after=after.replace('18000 دببة هلامية','18000 قطعة من حلوى الدببة').replace('12000 دببة هلامية','12000 قطعة من حلوى الدببة').replace('الدببة الهلامية','حلوى الدببة').replace('300 عبوات','300 عبوة').replace('240 عبوات','240 عبوة')
  after=after.replace('تم غسل 9 سيارة','تم غسل 9 سيارات').replace('غاب 3 طالبًا','غاب 3 طلاب')
  for before,new in corrections.get(uid,{}).items():after=after.replace(before,new)
  after=number_agreement(after).replace('طلاب حاضرًا','طلاب حاضرين')
  edit(uid,after,'Codex AI corrected grammar, terminology, source identifier/option notation or a specific fidelity defect. Source numerical values, intentionally wrong student reasoning and criterion requirements are preserved.')
 edit('84b23b2793a80f9244f65f46','تبيع شاحنة طعام قطع التاكو الطرية بسعر $2 للقطعة، وقطع التاكو ذات القشرة الصلبة بسعر $5 للقطعة خلال ذروة الإقبال وقت الغداء. أول مجموعة من الزبائن عائلة تشتري أربع قطع تاكو ذات قشرة صلبة وثلاث قطع تاكو طرية. أما بقية الزبائن فيشترون قطعتين من التاكو الطري فقط لكل زبون. جاء عشرة زبائن بعد العائلة. كم دولارًا حققت شاحنة التاكو من المبيعات خلال ذروة الإقبال وقت الغداء؟','Rewrote awkward soft-taco/count wording as natural Arabic, preserving the four/three/two/ten counts and $2/$5 prices; did not solve the problem.')
 edit('68b2cde14ff93f84b689131c','في أحد مباني مدرسة أوكلاند الثانوية 5 صفوف. يستخدم كل صف سبورتين بيضاوين، وتحتاج كل سبورة إلى نحو 20ml من الحبر ليوم واحد من الاستخدام. إذا كان سعر الحبر 50 سنتًا لكل ml، فكم تبلغ تكلفة استخدام السبورات ليوم واحد بالدولار؟','Rendered two whiteboards naturally as سبورتين بيضاوين, preserving the quantity two and original ml units, quantities and daily-use conditions.')
 write(DATA/'units.before.json',units);write(DATA/'ai-review.json',review)
 print(json.dumps({'units':len(units['units']),'units_with_Codex_AI_overrides':sum(bool(x.get('editorial_overrides')) for x in review['units'].values()),'human_approvals':0}))
if __name__=='__main__':main()
