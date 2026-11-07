from pathlib import Path
import json,sys,subprocess,hashlib,concurrent.futures,threading
from datetime import datetime,timezone
R=Path('/workspace/Sarj');sys.path.insert(0,str(R));OUT=Path(Path('/tmp/b08_run_root').read_text().strip())
from scripts.run_government_workspace_software import run_control as simple_control
from scripts.run_government_interactive_software import run_control as interactive_control
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.grade_government_workspace import verify_run_inputs
from scripts.build_government_corpus import build

def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
entries=[e for e in json.loads((R/'domains/government/scenarios/manifest.json').read_text())['tasks'] if 74<=e['number']<=80]
freeze=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
controls=[]
for e in entries:
 build(R/e['path'])
 for lang in ['ar','en']:
  fn=interactive_control if e['runtime_profile']=='interactive_workspace' else simple_control
  rec,ev,s=fn(e['task_id'],OUT/'software'/f"task-{e['number']}"/lang,lang)
  if ev['known_required_failures'] or s['termination']!='final':raise RuntimeError('Software control failed '+str(e['number'])+'/'+lang)
  controls.append({'task':e['number'],'language':lang,'termination':s['termination'],'deterministic_failures':ev['known_required_failures'],'task_success':ev['task_success'],'hosted_API_calls':0})
  print('CONTROL',e['number'],lang,'passed',flush=True)
save(OUT/'software/summary.json',controls)
plan={'purpose':'Matched development pilots for seven source-qualified batch08 tasks; form slots71–73 remain unregistered. No fabricated applicant cases or human reviews.','created_at_utc':datetime.now(timezone.utc).isoformat(),'source_commit':freeze,'provider':'bedrock','model':'us.anthropic.claude-sonnet-4-6','region':'us-east-1','conditions':['ar','en'],'order':'AR then EN per task; at most two tasks active; ascending task order. Then one bounded repeat for each condition with non-final termination or deterministic findings.','max_initial_episodes':14,'max_followup_episodes':14,'max_concurrent_episodes':2,'automatic_retries':0,'timeout_seconds':180,'max_output_tokens':32768,'prompt_cache':'5m','reasoning_effort':None,'failure_policy':'Retain every outcome. Stop scheduling new episodes on401/403/429, input mutation or orchestration error. A failed automatic check is not proof that the task is invalid. Followups use identical inputs/settings; never retry until pass.','tasks':[{'number':e['number'],'task_id':e['task_id'],'path':e['path']} for e in entries],'task_input_sha256_before_inference':{},'human_reviews':0,'authored_controls_passed':len(controls)}
for e in entries:plan['task_input_sha256_before_inference'][e['task_id']]={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in sorted(required_input_paths(e['task_id']))}
save(OUT/'plan.json',plan)
report=json.loads((R/'docs/government/batch08_live_pilot.json').read_text());report.update(frozen_commit=freeze,status='running',authored_conditions_passed=len(controls));save(R/'docs/government/batch08_live_pilot.json',report)
stop=threading.Event();lock=threading.Lock();rows=[]
def episode(e,lang,followup=False):
 if stop.is_set():return None
 directory=OUT/('followups' if followup else 'initial')/f"task-{e['number']}"/lang
 try:
  dest,s=run(model=plan['model'],output=directory,live=True,provider='bedrock',region=plan['region'],prompt_cache=plan['prompt_cache'],timeout_seconds=plan['timeout_seconds'],max_output_tokens=plan['max_output_tokens'],tool_language=lang,task_id=e['task_id'])
  rec=json.loads((dest/'record.json').read_text());ev=json.loads((dest/'evaluation.pending.json').read_text());manifest=json.loads((dest/'manifest.json').read_text());attempts=json.loads((dest/'attempts.json').read_text())
  if manifest['sha256']!=plan['task_input_sha256_before_inference'][e['task_id']]:raise RuntimeError('Prospective input hashes differ')
  verify_run_inputs(rec,dest/'manifest.json');export(dest)
  errors=[a.get('error',{}) for a in attempts if a.get('error')]
  if any(x.get('http_status') in [401,403,429] or x.get('status') in [401,403,429] for x in errors) or not s['input_files_unchanged_during_run']:stop.set()
  row={'task':e['number'],'task_id':e['task_id'],'language':lang,'followup':followup,'path':dest.relative_to(R).as_posix(),'termination':s['termination'],'deterministic_failures':ev['known_required_failures'],'requests':s['model_requests'],'responses':len(list((dest/'api_calls').glob('*.response.json'))),'task_success':s['task_success'],'errors':errors,'strict_inputs_verified':True}
  with lock:rows.append(row);save(OUT/'execution_progress.json',rows)
  print('API',json.dumps(row,ensure_ascii=False),flush=True)
  return row
 except Exception as exc:
  stop.set();print('ORCHESTRATION_STOP',e['number'],lang,type(exc).__name__,str(exc)[:160],flush=True);raise

def pair(e):
 return [episode(e,lang) for lang in ['ar','en'] if not stop.is_set()]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 futures=[pool.submit(pair,e) for e in entries]
 for f in futures:f.result()
failures=[r for r in rows if r['termination']!='final' or r['deterministic_failures']]
if failures and not stop.is_set():
 save(OUT/'followup_plan.json',{'selection':'Exactly the initial conditions with non-final termination or deterministic findings; one repeat each, unchanged inputs and settings.','selected':[{'task':r['task'],'language':r['language'],'original_path':r['path'],'original_termination':r['termination'],'original_findings':r['deterministic_failures']} for r in failures],'created_at_utc':datetime.now(timezone.utc).isoformat()})
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  futures=[pool.submit(episode,next(e for e in entries if e['number']==r['task']),r['language'],True) for r in failures]
  for f in futures:f.result()
save(OUT/'execution_summary.json',{'episodes':rows,'stopped_early':stop.is_set(),'human_reviews':0})
print('COMPLETE',len(rows),'episodes; stopped_early=',stop.is_set(),flush=True)
