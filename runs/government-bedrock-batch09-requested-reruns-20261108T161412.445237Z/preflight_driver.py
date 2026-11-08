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

def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
CONDITIONS={'81': ['ar', 'en'], '82': ['ar', 'en'], '83': ['ar', 'en'], '84': ['ar', 'en'], '85': ['ar', 'en'], '86': ['ar', 'en'], '87': ['en'], '89': ['ar', 'en'], '90': ['ar', 'en']}
entries=[e for e in json.loads((R/'domains/government/scenarios/manifest.json').read_text())['tasks'] if str(e['number']) in CONDITIONS]
freeze=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
controls=[]
previous=json.loads((OUT/'selection.json').read_text())
plan={'purpose':'User-requested rerun of every currently failed Tasks81–90 API condition. One fresh episode per condition, same current public task, sources, tools, settings and grader; no previous failures or outputs provided to the model. All prior evidence remains immutable.','created_at_utc':datetime.now(timezone.utc).isoformat(),'source_commit':freeze,'provider':'bedrock','model':'us.anthropic.claude-sonnet-4-6','region':'us-east-1','conditions':['ar','en'],'order':'Ascending task order, AR then EN where selected, at most two active tasks. Exactly one fresh attempt per selected condition; no repeat-until-pass. This is a new user-requested follow-up series after the original and public-format clarification campaigns.','max_initial_episodes':17,'max_followup_episodes':0,'max_concurrent_episodes':2,'automatic_retries':0,'timeout_seconds':180,'max_output_tokens':32768,'prompt_cache':'5m','reasoning_effort':None,'failure_policy':'Retain every outcome. Stop scheduling new episodes on401/403/429, input mutation or orchestration error. A failed automatic check is not proof that the task is invalid. Followups use identical inputs/settings; never retry until pass.','tasks':[{'number':e['number'],'task_id':e['task_id'],'path':e['path']} for e in entries],'task_input_sha256_before_inference':{},'human_reviews':0,'authored_controls_passed':len(controls),'selected_conditions':CONDITIONS,'selection_ref':'selection.json','preceding_validation_ref':'docs/government/batch09_validation.json','preceding_regression_tests_passed':97,'preceding_authored_controls_passed':29,'local_request_byte_guard':500000}
for e in entries:plan['task_input_sha256_before_inference'][e['task_id']]={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in sorted(required_input_paths(e['task_id']))}
for row in previous:
 prior=json.loads((R/row['path']/'manifest.json').read_text())
 assert prior['sha256']==plan['task_input_sha256_before_inference'][row['task_id']], 'Inputs changed since preceding attempt'
plan['previous_manifest_equality_verified']=len(previous)
save(OUT/'plan.json',plan)
stop=threading.Event();lock=threading.Lock();rows=[]
def episode(e,lang,followup=False):
 if stop.is_set():return None
 directory=OUT/'reruns'/f"task-{e['number']}"/lang
 try:
  dest,s=run(model=plan['model'],output=directory,live=True,provider='bedrock',region=plan['region'],prompt_cache=plan['prompt_cache'],timeout_seconds=plan['timeout_seconds'],max_output_tokens=plan['max_output_tokens'],tool_language=lang,task_id=e['task_id'])
  rec=json.loads((dest/'record.json').read_text());ev=json.loads((dest/'evaluation.pending.json').read_text());manifest=json.loads((dest/'manifest.json').read_text());attempts=json.loads((dest/'attempts.json').read_text())
  if manifest['sha256']!=plan['task_input_sha256_before_inference'][e['task_id']]:raise RuntimeError('Prospective input hashes differ')
  verify_run_inputs(rec,dest/'manifest.json');export(dest)
  prior=next(row for row in previous if row['task']==e['number'] and row['language']==lang)
  first=json.loads((dest/'api_calls/001.request.json').read_text())
  last_first=json.loads((R/prior['path']/'api_calls/001.request.json').read_text())
  assert first==last_first, 'Initial native request changed'
  errors=[a.get('error',{}) for a in attempts if a.get('error')]
  if any(x.get('http_status') in [401,403,429] or x.get('status') in [401,403,429] for x in errors) or not s['input_files_unchanged_during_run']:stop.set()
  row={'task':e['number'],'task_id':e['task_id'],'language':lang,'followup':followup,'path':dest.relative_to(R).as_posix(),'termination':s['termination'],'deterministic_failures':ev.get('known_required_failures', ['infrastructure_failure']),'requests':s['model_requests'],'responses':len(list((dest/'api_calls').glob('*.response.json'))),'task_success':s['task_success'],'errors':errors,'strict_inputs_verified':True,'initial_native_request_identical':True,'previous_path':prior['path'],'previous_automatic_failures':prior['automatic_failures']}
  with lock:rows.append(row);save(OUT/'execution_progress.json',rows)
  print('API',json.dumps(row,ensure_ascii=False),flush=True)
  return row
 except Exception as exc:
  stop.set();print('ORCHESTRATION_STOP',e['number'],lang,type(exc).__name__,str(exc)[:160],flush=True);raise

def pair(e):
 return [episode(e,lang) for lang in CONDITIONS[str(e['number'])] if not stop.is_set()]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 futures=[pool.submit(pair,e) for e in entries]
 for f in futures:f.result()
save(OUT/'execution_summary.json',{'episodes':rows,'stopped_early':stop.is_set(),'human_reviews':0})
print('COMPLETE',len(rows),'episodes; stopped_early=',stop.is_set(),flush=True)
