#!/usr/bin/env python3
"""Versioned bilingual AI editorial review; never a human approval."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
from collections import Counter
import getpass,hashlib,json,os,re,sys
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.hosted_budget import HostedBudget,MODEL
DATA=ROOT/'translations/review-20261101';RUN=ROOT/'runs/translation-review-20261101'
def write(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def numbers(s):
 s=re.sub(r'```[\s\S]*?```','',s).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))
 return Counter(re.findall(r'\d+(?:,\d{3})*(?:\.\d+)?',s))
def numeric_difference(source,target):
 missing=numbers(source)-numbers(target);extra=numbers(target)-numbers(source)
 arabic={0:['صفر'],1:['واحد','واحدة','الاول','الاولي'],2:['اثنان','اثنين','اثنتان','اثنتين','الثاني','الثانية'],3:['ثلاثة','ثلاث','الثالث','الثالثة'],4:['اربعة','اربع','الرابع','الرابعة'],5:['خمسة','خمس','الخامس','الخامسة'],6:['ستة','ست','السادس','السادسة'],7:['سبعة','سبع','السابع','السابعة'],8:['ثمانية','ثماني','الثامن','الثامنة'],9:['تسعة','تسع','التاسع','التاسعة'],10:['عشرة','عشر','العاشر','العاشرة']}
 english={0:['zero'],1:['one','first','single'],2:['two','second'],3:['three','third'],4:['four','fourth'],5:['five','fifth'],6:['six','sixth'],7:['seven','seventh'],8:['eight','eighth'],9:['nine','ninth'],10:['ten','tenth']}
 normalized=target.translate(str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ى':'ي'}));normalized=re.sub(r'[\u064b-\u065f]','',normalized)
 for value,words in arabic.items():
  key=str(value);count=len(re.findall(r'(?<!\w)(?:و)?(?:'+ '|'.join(map(re.escape,words))+r')(?!\w)',normalized))
  if count:missing[key]=max(0,missing[key]-count)
 for value,words in english.items():
  key=str(value);count=len(re.findall(r'\b(?:'+'|'.join(words)+r')\b',source,re.I))
  if count:extra[key]=max(0,extra[key]-count)
 return +missing,+extra
def issues(source,target):
 result=[]
 if 'مخطط الاستجابة' in target and not re.search(r'schema|protocol|JSON',source,re.I):result.append('unsupported_schema_instruction')
 if re.search(r'الأولىى+|الثانيةة+',target):result.append('corrupted_ordinal_suffix')
 if any(numeric_difference(source,target)):result.append('numeric_inventory_difference')
 for code in re.findall(r'\bS\d{7}\b|https?://[^\s"<>]+|\b(?:GLU|BP|MRN|CBG|mg/dL|mmHg)\b',source):
  if code not in target:result.append('missing_source_literal:'+code)
 if re.findall(r'\([A-H]\)',source)!=re.findall(r'\([A-H]\)',target):result.append('option_label_difference')
 for code in set(re.findall(r'\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b',source)):
  if code not in target:result.append('missing_source_identifier:'+code)
 for factorial in re.findall(r'\b\d+!\s+=\s+\d+',source):
  if factorial not in target:result.append('factorial_expression_difference:'+factorial)
 if re.findall(r'```[\s\S]*?```',source)!=re.findall(r'```[\s\S]*?```',target):result.append('code_fence_difference')
 # Fractions in student mathematics are not blood-pressure readings.
 for value in re.findall(r'(?<![\d,])\d{2,3}/\d{2,3} mmHg',source):
  if value not in target:result.append('measurement_literal_difference:'+value)
 return sorted(set(result))
def main():
 p=argparse.ArgumentParser();p.add_argument('--api-key-stdin',action='store_true');p.add_argument('--recover-only',action='store_true');p.add_argument('--retry-flags',action='store_true');p.add_argument('--budget-db',type=Path,required=True);args=p.parse_args()
 existing=DATA/'ai-review.json'
 if existing.exists() and json.loads(existing.read_text()).get('preparation_locked_by_correction'):raise ValueError('Historical preparation is superseded by versioned corrections; use build_arabic_review.py for the current text.')
 key=None if args.recover_only else (getpass.getpass('API credential (hidden): ') if args.api_key_stdin else os.environ.get('OPENAI_API_KEY'))
 if not key and not args.recover_only:raise ValueError('Authorized API credential required')
 units=json.loads((DATA/'units.before.json').read_text())['units'];dest=DATA/'ai-review.json';review=json.loads(dest.read_text()) if dest.exists() else {'schema_version':'sarj-ai-editorial-review-v1','reviewer_type':'AI','review_model':MODEL,'human_review_status':'pending','human_reviews':[],'units':{}}
 ledger=HostedBudget(args.budget_db);receipts=RUN/'api-receipts';receipts.mkdir(exist_ok=True)
 # Recover complete receipts; no truncated or malformed output is accepted.
 def accept(reply,ticket):
  vals=json.loads(reply['choices'][0]['message']['content'])['reviews']
  if isinstance(vals,dict):vals=[{'unit_id':k,**v} for k,v in vals.items()]
  for v in vals:
   uid=v['unit_id']
   if uid not in units or uid in review['units']:continue
   original=units[uid];text=v['arabic_after'];flags=issues(original['english'],text)
   review['units'][uid]={**v,'reviewer_type':'AI','human_review_status':'pending','human_reviews':[],
    'source_english_sha256':sha(original['english']),'before_sha256':sha(original['arabic_before']),'after_sha256':sha(text),
    'original_translation':original['original_translation'],'request_id':reply['id'],'receipt':str((receipts/(ticket+'.json')).relative_to(ROOT)),
    'integrity_flags':flags,'admission_status':'needs_integrity_resolution' if flags else 'AI_edited_pending_human_review'}
 for path in receipts.glob('*.json'):
  try:accept(json.loads(path.read_text()),path.stem)
  except (ValueError,KeyError,TypeError):pass
 for uid,v in review['units'].items():v['integrity_flags']=issues(units[uid]['english'],v['arabic_after'])
 write(dest,review)
 previous={}
 if args.retry_flags:
  previous={k:v for k,v in review['units'].items() if v['integrity_flags']}
  write(RUN/('rejected-proposals-'+sha(json.dumps(previous,sort_keys=True))[:16]+'.json'),previous)
  for k in previous:review['units'].pop(k)
  write(dest,review)
 if args.recover_only:
  print(json.dumps({'fields_reviewed':len(review['units']),'fields_total':len(units),'flagged':sum(bool(v['integrity_flags']) for v in review['units'].values())}));return
 pending=[(k,v) for k,v in units.items() if k not in review['units']];batches=[];b=[];size=0
 for k,v in pending:
  n=len(v['english'])+len(v['arabic_before'])
  if b and size+n>6500:batches.append(b);b=[];size=0
  b.append((k,v));size+=n
 if b:batches.append(b)
 prompt='''You are a bilingual English-Arabic benchmark copy editor conducting an AI review, NOT a human review. Compare the supplied English source with the existing Arabic, checking meaning sentence by sentence, omissions, contradictions, learner mistakes, pedagogical/clinical terminology, natural MSA grammar, word order and untranslated prose. Return a COMPLETE improved Arabic version for each field; keep unchanged only genuinely good text. Preserve all facts, prohibitions, uncertainty, conditions, lists and the source's student mistakes. Never solve the problem or fix the student's mathematics. Preserve mathematical expressions, numeric values, units, API names, identifiers, JSON keys and code fences verbatim from English. In natural instructions translate descriptions of diagnosis/hint as التشخيص/التلميح. Never add a schema reference, JSON requirement, explanation or instruction absent from the English source. Translate all-caps English pedagogical labels and headings into idiomatic Arabic; proper names must be consistent. Active impasse means تعثّر مع استمرار المحاولة, not نشاط معطّل. Teaching move means تدخّل/خطوة تدريسية, not حركة جسمية. Transfer in pedagogy means نقل أثر التعلم. Pounds of food/weight means أرطال, not جنيهات. Do not introduce operators, new labels, answer options, digits or additional explanations. Use original ASCII math/option labels and units. A policy/grading criterion must preserve exactly its original requirement, never relax it to fit a response. Report concrete translation issues and what you repaired; if uncertain, record uncertainty. Your output is an AI editorial proposal, never a human approval. English case_context is supplied only for disambiguation. Edit items only, not the context.'''
 props={'unit_id':{'type':'string'},'arabic_after':{'type':'string'},'findings':{'type':'array','items':{'type':'string'}},'uncertainties':{'type':'array','items':{'type':'string'}}}
 schema={'type':'object','properties':{'reviews':{'type':'array','items':{'type':'object','properties':props,'required':list(props),'additionalProperties':False}}},'required':['reviews'],'additionalProperties':False}
 english={t['benchmark_metadata']['underlying_case_id']:t for t in json.loads((RUN/'before/runs/expansion-100-20261031/compiled/tasks.en.json').read_text())}
 def request(batch):
  contexts={cid:english[cid]['agent_input'] for cid in {v['members'][0]['case_id'] for k,v in batch}}
  item_props={k:{'type':'object','properties':{x:y for x,y in props.items() if x!='unit_id'},'required':[x for x in props if x!='unit_id'],'additionalProperties':False} for k,v in batch}
  batch_schema={'type':'object','properties':{'reviews':{'type':'object','properties':item_props,'required':list(item_props),'additionalProperties':False}},'required':['reviews'],'additionalProperties':False}
  data={'model':MODEL,'temperature':0,'max_tokens':14000,'store':False,'response_format':{'type':'json_schema','json_schema':{'name':'bilingual_editorial_review','strict':True,'schema':batch_schema}},'messages':[{'role':'system','content':prompt+' Never correct a source student error, even if the arithmetic is wrong. Copy source mathematical expressions literally. If a previous proposal has integrity flags, repair its omissions/changes using the source, without dropping paragraphs or appending tokens to satisfy counts.'},{'role':'user','content':json.dumps({'items':[{'unit_id':k,'english':v['english'],'arabic_before':v['arabic_before'],**({'rejected_proposal':previous[k]['arabic_after'],'integrity_issues':previous[k]['integrity_flags']} if k in previous else {})} for k,v in batch],'case_context':contexts},ensure_ascii=False)}]}
  raw=json.dumps(data,ensure_ascii=False).encode();ticket=ledger.reserve(role='translation',model=MODEL,request_bytes=len(raw),max_output_tokens=14000)
  try:
   r=requests.post('https://api.openai.com/v1/chat/completions',headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'},data=raw,timeout=180)
   if r.status_code!=200:raise RuntimeError('Editorial API HTTP '+str(r.status_code))
   reply=r.json();write(receipts/(ticket+'.json'),reply);usage=reply.get('usage',{});ledger.settle(ticket,usage.get('prompt_tokens'),usage.get('completion_tokens'))
  except BaseException:ledger.uncertain(ticket);raise
  vals=json.loads(reply['choices'][0]['message']['content'])['reviews']
  if isinstance(vals,dict):vals=[{'unit_id':k,**v} for k,v in vals.items()]
  if Counter(v['unit_id'] for v in vals)!=Counter(k for k,v in batch):raise ValueError('Review membership mismatch; receipt preserved')
  return ticket,reply
 write(dest,review)
 with ThreadPoolExecutor(max_workers=4) as pool:
  futures=[pool.submit(request,b) for b in batches]
  errors=[]
  for n,f in enumerate(as_completed(futures),1):
   try:ticket,reply=f.result();accept(reply,ticket)
   except (ValueError,KeyError,TypeError) as exc:
    errors.append(type(exc).__name__);print(json.dumps({'batch':n,'batch_error':type(exc).__name__,'receipt_preserved':True}),flush=True)
    continue
   write(dest,review)
   print(json.dumps({'batch':n,'total_batches':len(batches),'fields_reviewed':len(review['units']),'fields_total':len(units),'flagged':sum(bool(v['integrity_flags']) for v in review['units'].values()),'cumulative_usd':ledger.summary()['charged_or_reserved_usd']}),flush=True)
 key=None
 if len(review['units'])!=len(units):raise ValueError('Editorial review incomplete')
if __name__=='__main__':main()
