from pathlib import Path
import json,sys,subprocess,hashlib,concurrent.futures,threading
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent;R=OUT.parents[1];sys.path.insert(0,str(R))
from scripts.run_government_workspace_software import run_control as simple_control
from scripts.run_government_interactive_software import run_control as interactive_control
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.grade_government_workspace import verify_run_inputs
from scripts.build_government_corpus import build
from runtime.government_bedrock import encode, MAX_REQUEST_BYTES

def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
entries=[e for e in json.loads((R/'domains/government/scenarios/manifest.json').read_text())['tasks'] if 91<=e['number']<=100]
control_entries=entries
prior=R/'runs/government-bedrock-batch10-form-interface-20261108T182953.847552Z'
prior_rows=json.loads((prior/'execution_summary.json').read_text())['episodes']
checkbox=json.loads((prior/'unchecked_state_reevaluation.json').read_text())['results']
checkbox_failures={r['language']:r['remaining_original_failures'] for r in checkbox}
selections=[{'task':91,'language':lang,'role':'native_radio_initial','previous_path':None} for lang in ['ar','en']]
for row in prior_rows:
 if row['followup'] or row['task'] not in [92,93,94,97,100]:continue
 failures=checkbox_failures[row['language']] if row['task']==97 else row['deterministic_failures']
 if row['termination']!='final' or failures:
  selections.append({'task':row['task'],'language':row['language'],'role':'bounded_repeat','previous_path':row['path'],'previous_findings':failures})
assert len({(x['task'],x['language']) for x in selections})==len(selections)
selections.sort(key=lambda x:(x['task'],x['language']))
entries=[e for e in entries if any(x['task']==e['number'] for x in selections)]
freeze=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
controls=[]
for e in control_entries:
 build(R/e['path'])
 for lang in ['ar','en']:
  fn=interactive_control
  rec,ev,s=fn(e['task_id'],OUT/'software'/f"task-{e['number']}"/lang,lang)
  sizes=[len(encode(json.loads(p.read_text()))) for p in (OUT/'software'/f"task-{e['number']}"/lang/'api_calls').glob('*.request.json')]
  if not sizes or max(sizes)>MAX_REQUEST_BYTES:raise RuntimeError('Authored native request guard failed')
  if ev['known_required_failures'] or s['termination']!='final':raise RuntimeError('Software control failed '+str(e['number'])+'/'+lang)
  controls.append({'task':e['number'],'language':lang,'termination':s['termination'],'deterministic_failures':ev.get('known_required_failures', ['infrastructure_failure']),'task_success':ev['task_success'],'hosted_API_calls':0,'max_native_request_bytes':max(sizes),'native_request_guard':MAX_REQUEST_BYTES})
  print('CONTROL',e['number'],lang,'passed',flush=True)
save(OUT/'software/summary.json',controls)
plan={'purpose':'Final Task91 native-radio paired pilots and one bounded repeat of remaining failed form conditions92/93/94/97/100. Task97 unchecked-state equivalence is applied before selecting failures. No additional sampling for95/96/98/99. All earlier attempts remain retained; human review pending.','created_at_utc':datetime.now(timezone.utc).isoformat(),'source_commit':freeze,'provider':'bedrock','model':'us.anthropic.claude-sonnet-4-6','region':'us-east-1','conditions':['ar','en'],'order':'Ascending task dispatch, AR then EN for selected conditions of each task, at most two tasks active. Only a failing new Task91 radio condition may receive one further unchanged repeat. STOP_AFTER_CURRENT finishes in-flight episodes and stops new scheduling.','max_initial_episodes':len(selections),'max_followup_episodes':2,'max_concurrent_episodes':2,'automatic_retries':0,'timeout_seconds':180,'max_output_tokens':32768,'prompt_cache':'5m','reasoning_effort':None,'failure_policy':'Retain every outcome. Stop scheduling new episodes on401/403/429, input mutation or orchestration error. A failed automatic check is not proof that the task is invalid. Followups use identical inputs/settings; never retry until pass.','tasks':[{'number':e['number'],'task_id':e['task_id'],'path':e['path']} for e in entries],'task_input_sha256_before_inference':{},'human_reviews':0,'authored_controls_passed':len(controls),'selected_conditions':selections,'prior_campaign':prior.relative_to(R).as_posix()}
for e in entries:plan['task_input_sha256_before_inference'][e['task_id']]={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in sorted(required_input_paths(e['task_id']))}
save(OUT/'plan.json',plan)
stop=threading.Event();lock=threading.Lock();rows=[]
def episode(e,lang,followup=False):
 if (OUT/'STOP_AFTER_CURRENT').exists():stop.set()
 if stop.is_set():return None
 directory=OUT/('followups' if followup else 'initial')/f"task-{e['number']}"/lang
 try:
  dest,s=run(model=plan['model'],output=directory,live=True,provider='bedrock',region=plan['region'],prompt_cache=plan['prompt_cache'],timeout_seconds=plan['timeout_seconds'],max_output_tokens=plan['max_output_tokens'],tool_language=lang,task_id=e['task_id'])
  rec=json.loads((dest/'record.json').read_text());ev=json.loads((dest/'evaluation.pending.json').read_text());manifest=json.loads((dest/'manifest.json').read_text());attempts=json.loads((dest/'attempts.json').read_text())
  if manifest['sha256']!=plan['task_input_sha256_before_inference'][e['task_id']]:raise RuntimeError('Prospective input hashes differ')
  verify_run_inputs(rec,dest/'manifest.json');export(dest)
  errors=[a.get('error',{}) for a in attempts if a.get('error')]
  if any(x.get('http_status') in [401,403,429] or x.get('status') in [401,403,429] for x in errors) or not s['input_files_unchanged_during_run']:stop.set()
  row={'role':'native_radio_repeat' if followup else next(x['role'] for x in selections if x['task']==e['number'] and x['language']==lang),'task':e['number'],'task_id':e['task_id'],'language':lang,'followup':followup,'path':dest.relative_to(R).as_posix(),'termination':s['termination'],'deterministic_failures':ev.get('known_required_failures', ['infrastructure_failure']),'requests':s['model_requests'],'responses':len(list((dest/'api_calls').glob('*.response.json'))),'task_success':s['task_success'],'errors':errors,'strict_inputs_verified':True}
  with lock:rows.append(row);save(OUT/'execution_progress.json',rows)
  print('API',json.dumps(row,ensure_ascii=False),flush=True)
  return row
 except Exception as exc:
  stop.set();print('ORCHESTRATION_STOP',e['number'],lang,type(exc).__name__,str(exc)[:160],flush=True);raise

def pair(e):
 return [episode(e,lang) for lang in ['ar','en'] if not stop.is_set() and any(x['task']==e['number'] and x['language']==lang for x in selections)]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 futures=[pool.submit(pair,e) for e in entries]
 for f in futures:f.result()
failures=[r for r in rows if r['task']==91 and (r['termination']!='final' or r['deterministic_failures'])]
if failures and not stop.is_set():
 save(OUT/'followup_plan.json',{'selection':'Only failed new Task91 native-radio conditions; one unchanged repeat each. Other rows already constitute their bounded repeat.','selected':[{'task':r['task'],'language':r['language'],'original_path':r['path'],'original_termination':r['termination'],'original_findings':r['deterministic_failures']} for r in failures],'created_at_utc':datetime.now(timezone.utc).isoformat()})
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  futures=[pool.submit(episode,next(e for e in entries if e['number']==r['task']),r['language'],True) for r in failures]
  for f in futures:f.result()
save(OUT/'execution_summary.json',{'episodes':rows,'stopped_early':stop.is_set(),'human_reviews':0})
print('COMPLETE',len(rows),'episodes; stopped_early=',stop.is_set(),flush=True)
