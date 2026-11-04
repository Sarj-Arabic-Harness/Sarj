#!/usr/bin/env python3
"""Materialize an auditable Arabic-only editorial revision, preserving originals."""
from copy import deepcopy
from collections import Counter
from html import escape
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from scripts.review_arabic_translations import DATA,RUN,write,sha,issues
from scripts.render_curated_review import CSS,public_pairs,pair_table

def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canon(x)).hexdigest()
def load(p):return json.loads(Path(p).read_text())

def changed_paths(a,b,path=()):
 if type(a)!=type(b):return [path]
 if isinstance(a,dict):
  if set(a)!=set(b):return [path]
  return [p for k in a for p in changed_paths(a[k],b[k],path+(k,))]
 if isinstance(a,list):
  if len(a)!=len(b):return [path]
  return [p for i,(x,y) in enumerate(zip(a,b)) for p in changed_paths(x,y,path+(i,))]
 return [] if a==b else [path]

def permitted_flags(uid,u,v):
 actual=issues(u['english'],v['arabic_after'])
 resolutions=v.get('integrity_resolutions',[])
 resolved={x['flag'] for x in resolutions if x.get('source_sha256')==sha(u['english']) and x.get('after_sha256')==sha(v['arabic_after']) and x.get('reviewer_type')=='AI' and x.get('reason')}
 return [f for f in actual if f not in resolved]

def fidelity_ok(record,after):
 if record.get('arabic_sha256')==sha(after) and record.get('faithful'):return True
 a=record.get('adjudication',{})
 return a.get('reviewer_type')=='AI' and a.get('decision')=='faithful_to_source' and a.get('after_sha256')==sha(after) and bool(a.get('reason'))
def build():
 # Re-create absent local snapshots only from byte-identical prepared originals.
 # This supports a fresh checkout without substituting new source material.
 pinned=load(DATA/'manifest.json')['source_tasks']
 for lang in ('en','ar'):
  snapshot=RUN/f'before/runs/expansion-100-20261031/compiled/tasks.{lang}.json'
  original=ROOT/f'runs/expansion-100-20261031/compiled/tasks.{lang}.json'
  raw=original.read_bytes()
  if hashlib.sha256(raw).hexdigest()!=pinned[lang]['sha256']:raise ValueError('Prepared original differs from the pinned translation source: '+lang)
  if not snapshot.exists():
   snapshot.parent.mkdir(parents=True,exist_ok=True);snapshot.write_bytes(raw)
 inputs=load(DATA/'units.before.json');review=load(DATA/'ai-review.json');units=inputs['units']
 origins=load(DATA/'translation_origins.json')['units']
 if set(units)!=set(review['units']):raise ValueError('Editorial coverage incomplete')
 if review['reviewer_type']!='AI' or review.get('human_reviews'):raise ValueError('AI output cannot be human approval')
 unresolved={k:permitted_flags(k,units[k],v) for k,v in review['units'].items() if permitted_flags(k,units[k],v)}
 if unresolved:raise ValueError(str(len(unresolved))+' fields require integrity resolution before activation')
 audit=load(DATA/'fidelity-audit.json')
 for uid,v in review['units'].items():
  checked=audit['units'].get(uid,{})
  if not fidelity_ok(checked,v['arabic_after']):
   raise ValueError('AI fidelity check unresolved: '+uid)
 old={lang:load(RUN/f'before/runs/expansion-100-20261031/compiled/tasks.{lang}.json') for lang in ('en','ar')}
 ar=deepcopy(old['ar']);by={t['benchmark_metadata']['underlying_case_id']:t for t in ar};assets={};history=[];case_history={cid:[] for cid in by}
 for uid,u in units.items():
  v=review['units'][uid];after=v['arabic_after'];before=u['arabic_before']
  if v.get('human_reviews') or v.get('reviewer_type')!='AI' or v.get('human_review_status')!='pending':raise ValueError('Invalid review attribution')
  if v['source_english_sha256']!=sha(u['english']) or v['before_sha256']!=sha(before) or v['after_sha256']!=sha(after):raise ValueError('Editorial hashes disagree')
  row={'unit_id':uid,'english_source':u['english'],'arabic_before':before,'arabic_after':after,
   'changed':before!=after,'previous_translation':u['original_translation'],'findings':v['findings'],'uncertainties':v['uncertainties'],
   'previous_translation_by_member':origins[uid],
   'uncertainty_note':'Historical AI proposal caveats are retained, not established source defects. Read alongside the actual accepted corrections and fidelity adjudication; human review is pending.',
   'reviewer_type':'AI','review_model':review['review_model'],'human_review_status':'pending','human_reviews':[],
   'before_sha256':v['before_sha256'],'after_sha256':v['after_sha256'],'request_id':v['request_id'],'receipt':v['receipt'],'members':u['members'],
   'integrity_flags':issues(u['english'],after),'integrity_resolutions':v.get('integrity_resolutions',[]),'editorial_overrides':v.get('editorial_overrides',[]),
   'fidelity_check':audit['units'][uid]}
  history.append(row)
  for m in u['members']:
   cid=m['case_id'];path=m['path'];task=by[cid];case_history[cid].append(uid)
   if path[0]=='asset':
    ref=task['environment'][path[1]]
    if ref not in assets:assets[ref]=load(ROOT/ref) if path[1]=='tools_ref' else (ROOT/ref).read_text()
    if path[1]=='policy_ref':
     if assets[ref] not in {before,after}:raise ValueError('Policy snapshot mismatch')
     assets[ref]=after
    else:
     node=assets[ref]
     for key in path[2:-1]:node=node[key]
     if node[path[-1]] not in {before,after}:raise ValueError('Tool prose snapshot mismatch')
     node[path[-1]]=after
   elif path[:2]==['agent_input','context'] and len(path)==3:
    context=json.loads(task['agent_input']['context'])
    if context[path[2]]!=before:raise ValueError('Context snapshot mismatch')
    context[path[2]]=after;task['agent_input']['context']=json.dumps(context,ensure_ascii=False)
   else:
    node=task
    for key in path[:-1]:node=node[key]
    if node[path[-1]]!=before:raise ValueError('Task prose snapshot mismatch')
    node[path[-1]]=after
 # Empty tool lists still need a preserved versioned reference.
 for task in ar:
  for kind in ('policy_ref','tools_ref'):
   ref=task['environment'][kind]
   if ref not in assets:assets[ref]=load(ROOT/ref) if kind=='tools_ref' else (ROOT/ref).read_text()
 assetrefs={}
 for original,value in assets.items():
  extension=Path(original).suffix;ref=DATA/'assets'/(sha(original)[:20]+extension)
  if isinstance(value,str):ref.parent.mkdir(parents=True,exist_ok=True);ref.write_text(value)
  else:write(ref,value)
  assetrefs[original]=str(ref.relative_to(ROOT))
 for task in ar:
  cid=task['benchmark_metadata']['underlying_case_id']
  task['evaluation']['axes']['quality']['rubric_ref']='translations/review-20261101/assets/quality_rubric.ar.json'
  for kind in ('policy_ref','tools_ref'):task['environment'][kind]=assetrefs[task['environment'][kind]]
  task['benchmark_metadata'].update(translation_status='AI_editorially_reviewed_pending_human',translation_revision='ar-editorial-20261101',semantic_review_status='pending',human_reviews=[])
  task['benchmark_metadata']['translation_review']={'reviewer_type':'AI','model':review['review_model'],'unit_ids':case_history[cid],'human_review_status':'pending'}
 compiled=RUN/'compiled/tasks.ar.json';write(compiled,ar);write(DATA/'CHANGELOG.json',{'reviewer_type':'AI','human_review_status':'pending','human_reviews':[],'units':history})
 files=[DATA/'units.before.json',DATA/'ai-review.json',DATA/'fidelity-audit.json',DATA/'translation_origins.json',DATA/'CHANGELOG.json',compiled]+[p for p in (DATA/'assets').glob('*') if p.is_file()]
 manifest={'schema_version':'sarj-ar-editorial-revision-v1','revision':'ar-editorial-20261101','reviewer_type':'AI','review_model':review['review_model'],
  'human_review_status':'pending','human_reviews':[],'cases':500,'units_reviewed':len(units),'changed_units':sum(x['changed'] for x in history),
  'review_models':review.get('review_models',[review['review_model']]),
  'arabic_tasks_ref':str(compiled.relative_to(ROOT)),'pack_version':review.get('pack_version','0.3.0-ai-editorial-ar'),'source_data_manifest':'expansion/100/manifest.json',
  'corrections':review.get('corrections',[]),
  'source_tasks':{l:{'path':str((RUN/f'before/runs/expansion-100-20261031/compiled/tasks.{l}.json').relative_to(ROOT)),'sha256':hashlib.sha256((RUN/f'before/runs/expansion-100-20261031/compiled/tasks.{l}.json').read_bytes()).hexdigest()} for l in ('en','ar')},
  'case_before_sha256':{t['task_id']:digest(t) for t in old['ar']},'case_after_sha256':{t['task_id']:digest(t) for t in ar},
  'files':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
 write(DATA/'manifest.json',manifest)
 # Actual before/after prose is inline, not just metadata links.
 html=['<!doctype html><meta charset="utf-8"><title>Arabic editorial review — AI corrections, human pending</title><style>'+CSS+'</style><h1>Arabic translation revision</h1><p>All edits below are AI editorial corrections. Human review is pending. Original English/Arabic files and owner notes are preserved.</p>']
 for t in ar:
  cid=t['benchmark_metadata']['underlying_case_id'];html+=['<article class="case" id="'+escape(cid)+'"><h2>'+escape(cid)+'</h2>']
  for uid in case_history[cid]:
   h=next(x for x in history if x['unit_id']==uid)
   from scripts.render_curated_review import rich
   html+=['<details'+(' open' if h['changed'] else '')+'><summary>'+escape(str(h['members'][0]['path']))+' — '+('Changed' if h['changed'] else 'Kept')+'</summary><h3>English source</h3><pre>'+escape(h['english_source'])+'</pre><h3>Previous Arabic</h3><div class="field-text" lang="ar" dir="rtl">'+rich(h['arabic_before'],True)+'</div><h3>Corrected Arabic · AI review, human pending</h3><div class="field-text" lang="ar" dir="rtl">'+rich(h['arabic_after'],True)+'</div><p>'+escape('; '.join(h['findings']))+'</p><pre>'+escape(json.dumps({'previous_translation_by_member':[x for x in h['previous_translation_by_member'] if x['case_id']==cid],'deduplicated_unit_origin_summary':h['previous_translation'],'uncertainties':h['uncertainties'],'integrity_resolutions':h['integrity_resolutions'],'editorial_overrides':h['editorial_overrides'],'fidelity_check':h['fidelity_check']},ensure_ascii=False))+'</pre></details>']
  html+=['</article>']
 (RUN/'REVIEW.html').write_text(''.join(html)+'\n')
 index=load(ROOT/'expansion/100/index.json');source_index={r['underlying_case_id']:r for r in index};en_by={t['benchmark_metadata']['underlying_case_id']:t for t in old['en']}
 pairs=['<!doctype html><meta charset="utf-8"><title>Sarj revised English–Arabic samples</title><style>'+CSS+'</style><h1>500 English–Arabic pairs · Arabic AI editorial revision</h1><p>Human review pending. This private inspection contains sample text and answers; never supply it to an evaluated model. <a href="REVIEW.html">Exact previous Arabic and change history</a>.</p><nav>']
 pairs += ['<a href="#'+escape(cid)+'">'+escape(cid)+'</a> ' for cid in by];pairs+=['</nav>']
 for t in ar:
  cid=t['benchmark_metadata']['underlying_case_id'];path=RUN/'human-review'/f'{cid}.json'
  form={'case_id':cid,'english_task_sha256':digest(next(x for x in old['en'] if x['benchmark_metadata']['underlying_case_id']==cid)),'arabic_task_sha256':digest(t),'decision':'pending','human_reviews':[],'reviewer_id':None,'notes':''}
  form['public_assets_sha256']={lang:{kind:hashlib.sha256((ROOT/task['environment'][kind]).read_bytes()).hexdigest() for kind in ('policy_ref','tools_ref')} for lang,task in [('en',en_by[cid]),('ar',t)]}
  for lang,task in [('en',en_by[cid]),('ar',t)]:form['public_assets_sha256'][lang]['quality_rubric']=hashlib.sha256((ROOT/task['evaluation']['axes']['quality']['rubric_ref']).read_bytes()).hexdigest()
  if path.exists() and any(load(path).get(key)!=form[key] for key in ('english_task_sha256','arabic_task_sha256','public_assets_sha256')):
   previous=load(path)
   if previous.get('decision')!='pending' or previous.get('human_reviews') or previous.get('reviewer_id') or previous.get('notes') or set(previous)-set(form):raise ValueError('Preserve human notes bound to an earlier revision: '+cid)
   # Preserve even empty forms; never transfer a decision to changed text.
   archive=RUN/'superseded-human-review'/f'{cid}-{digest(previous)[:16]}.json'
   if archive.exists() and load(archive)!=previous:raise ValueError('Human-form archive collision')
   write(archive,previous)
   write(path,form)
  if not path.exists():write(path,form)
  en=en_by[cid]
  fields=public_pairs(en['agent_input'],t['agent_input'])
  fields += [('Public policy',(ROOT/en['environment']['policy_ref']).read_text(),(ROOT/t['environment']['policy_ref']).read_text()),('Tools and descriptions',json.dumps(load(ROOT/en['environment']['tools_ref']),ensure_ascii=False,indent=2),json.dumps(load(ROOT/t['environment']['tools_ref']),ensure_ascii=False,indent=2))]
  grading_rows=[('Current grading criterion '+str(i+1),left['rule'],right['rule']) for i,(left,right) in enumerate(zip(en['evaluation']['checks'],t['evaluation']['checks']))]
  evidence={'source':source_index[cid],'adaptation':en['benchmark_metadata']['adaptation'],'source_material':en['evaluation']['source_material'],'initial_state_ref':en['environment']['db_ref'],'protocol':en['protocol'],'clock':en['environment'].get('clock'),'correct_outcome_original_preserved':en['evaluation']['correct_outcome'],'checks_en':en['evaluation']['checks'],'checks_ar_revised':t['evaluation']['checks']}
  pairs+=['<article class="case" id="'+escape(cid)+'"><h2>'+escape(cid)+'</h2>'+pair_table(fields)+'<p><a href="REVIEW.html#'+escape(cid)+'">Previous Arabic, methods and exact changes</a> · <a href="human-review/'+escape(cid)+'.json">Blank human review form</a></p><details><summary>Current English–Arabic grading prose · human review pending</summary>'+pair_table(grading_rows)+'</details><details><summary>Historical source evidence and original gold</summary><p>Original Arabic annotations below are preserved history. Current revised grading prose is shown separately above; no human approval is implied.</p><pre>'+escape(json.dumps(evidence,ensure_ascii=False,indent=2))+'</pre></details></article>']
 (RUN/'INSPECTION.html').write_text(''.join(pairs)+'\n')
 return manifest

def verify():
 m=load(DATA/'manifest.json')
 if m['reviewer_type']!='AI' or m['human_review_status']!='pending' or m['human_reviews']:raise ValueError('False review attribution')
 for ref,h in m['files'].items():
  if hashlib.sha256((ROOT/ref).read_bytes()).hexdigest()!=h:raise ValueError('Review artifact changed: '+ref)
 for lang,row in m['source_tasks'].items():
  snapshot=ROOT/row['path'];original=ROOT/f'runs/expansion-100-20261031/compiled/tasks.{lang}.json'
  if hashlib.sha256(snapshot.read_bytes()).hexdigest()!=row['sha256'] or original.read_bytes()!=snapshot.read_bytes():raise ValueError('Original source array changed')
 old=load(ROOT/m['source_tasks']['ar']['path']);new=load(ROOT/m['arabic_tasks_ref']);english=load(ROOT/m['source_tasks']['en']['path'])
 inputs=load(DATA/'units.before.json')['units'];review=load(DATA/'ai-review.json');case_paths={t['benchmark_metadata']['underlying_case_id']:set() for t in old}
 audit=load(DATA/'fidelity-audit.json')
 asset_paths={}
 for uid,u in inputs.items():
  v=review['units'][uid]
  if permitted_flags(uid,u,v):raise ValueError('Unresolved source integrity')
  if not fidelity_ok(audit['units'][uid],v['arabic_after']):raise ValueError('Unresolved AI fidelity review')
  for member in u['members']:
   path=tuple(member['path']);cid=member['case_id']
   if path[0]=='asset':asset_paths.setdefault((cid,path[1]),set()).add(path[2:])
   else:case_paths[cid].add(path)
 if len(new)!=500 or [t['task_id'] for t in old]!=[t['task_id'] for t in new]:raise ValueError('Case membership changed')
 for before,after,en in zip(old,new,english):
  if digest(before)!=m['case_before_sha256'][before['task_id']] or digest(after)!=m['case_after_sha256'][after['task_id']]:raise ValueError('Snapshot mismatch')
  if before['protocol']!=after['protocol'] or before['evaluation']['correct_outcome']!=after['evaluation']['correct_outcome']:raise ValueError('Protocol or gold changed')
  a=deepcopy(before['environment']);b=deepcopy(after['environment'])
  for k in ('policy_ref','tools_ref'):a.pop(k);b.pop(k)
  if a!=b:raise ValueError('State, permissions or budgets changed')
  if [{k:v for k,v in c.items() if k!='rule'} for c in before['evaluation']['checks']]!=[{k:v for k,v in c.items() if k!='rule'} for c in after['evaluation']['checks']]:raise ValueError('Executable grading contract changed')
  cid=before['benchmark_metadata']['underlying_case_id'];a=deepcopy(before);b=deepcopy(after)
  for task in (a,b):
   task.pop('benchmark_metadata')
   task['evaluation']['axes']['quality'].pop('rubric_ref')
   for kind in ('policy_ref','tools_ref'):task['environment'].pop(kind)
   try:task['agent_input']['context']=json.loads(task['agent_input']['context'])
   except (ValueError,TypeError,KeyError):pass
  if set(changed_paths(a,b))-case_paths[cid]:raise ValueError('Non-prose task field changed')
  orig_tools=load(ROOT/before['environment']['tools_ref']);new_tools=load(ROOT/after['environment']['tools_ref'])
  if set(changed_paths(orig_tools,new_tools))-asset_paths.get((cid,'tools_ref'),set()):raise ValueError('Tool names, schema or permissions changed')
 return {'cases':500,'reviewer_type':'AI','human_review_status':'pending','units_reviewed':m['units_reviewed'],'changed_units':m['changed_units']}
if __name__=='__main__':print(json.dumps(verify() if sys.argv[1:] == ['verify'] else build(),ensure_ascii=False,indent=2))
