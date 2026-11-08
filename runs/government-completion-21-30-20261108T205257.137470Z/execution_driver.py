"""Bounded Task21 paired pilots and Task30 Arabic continuation; preserve all attempts."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
sys.path.insert(0,str(ROOT))
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.run_government_model import run
from scripts.run_government_interactive_software import run_control as case_control
from scripts.run_government_workspace_software import run_control as workspace_control
from scripts.grade_government_workspace import verify_run_inputs
from scripts.export_government_walkthrough import export

def read(path):return json.loads(path.read_text())
def save(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")

if sys.argv[1:] != ['--live']:
    raise SystemExit('Explicit --live required for the three authorized hosted conditions')
if (OUT/'plan.json').exists():raise RuntimeError('Never overwrite an existing plan or episode')
selected=[(21,'GOV-TA-QA-015-ar','ar'),(21,'GOV-TA-QA-015-ar','en'),(30,'GOV-TA-MA-001-ar','ar')]
hashes={task_id:{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sorted(required_input_paths(task_id))} for _,task_id,_ in selected}
plan={'purpose':'Complete previously reserved Task21 with authentic retained cards and explicitly fictional inventory; one Arabic follow-up for Task30 after historical AWS503 interruption. No previous model answer or score is supplied.',
      'created_at_utc':datetime.now(timezone.utc).isoformat(),'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'provider':'bedrock','model':'us.anthropic.claude-sonnet-4-6','region':'us-east-1','prompt_cache':'5m','timeout_seconds':180,'max_output_tokens':32768,
      'selection':[{'task':n,'task_id':i,'language':l} for n,i,l in selected],
      'task_input_sha256_before_inference':hashes,'max_concurrent_episodes':2,'automatic_transport_retries':0,
      'recovery_policy':'At most one fresh recovery after a timeout/connection error or HTTP500/502/503/504. Never retry ordinary model findings. Stop on401/403/429 or changed inputs.',
      'prior_task30_report':'docs/government/bedrock_tasks23_30_live_pilot.md',
      'human_reviews':0,'full_repository_suite':'Separate code-audit evidence; not a semantic/model success grade.'}
save(OUT/'plan.json',plan)
controls=[]
for number,task_id,language in selected:
    directory=OUT/'controls'/f'task-{number}'/language
    control=case_control if number==21 else workspace_control
    _,ev,summary=control(task_id,directory,language)
    if ev.get('known_required_failures') or ev['evaluation_status']!='pending_review':
        raise RuntimeError('Authored control failed; live inference must not start')
    controls.append({'task':number,'language':language,'path':directory.relative_to(ROOT).as_posix(),'automatic_failures':[],'hosted_API_calls':0})
save(OUT/'controls.json',controls)

def episode(item,phase='primary'):
    number,task_id,language=item
    directory=OUT/phase/f'task-{number}'/language
    path,summary=run(model=plan['model'],provider=plan['provider'],region=plan['region'],live=True,output=directory,
        task_id=task_id,tool_language=language,prompt_cache=plan['prompt_cache'],timeout_seconds=180,max_output_tokens=32768)
    manifest=read(path/'manifest.json');record=read(path/'record.json');evaluation=read(path/'evaluation.pending.json')
    if manifest['sha256']!=hashes[task_id] or not summary['input_files_unchanged_during_run']:
        raise RuntimeError('Inputs changed; stop rather than silently scoring')
    verify_run_inputs(record,path/'manifest.json');export(path)
    errors=[a['error'] for a in read(path/'attempts.json') if a.get('error')]
    row={'task':number,'task_id':task_id,'language':language,'phase':phase,'path':path.relative_to(ROOT).as_posix(),
         'termination':summary['termination'],'deterministic_failures':evaluation.get('known_required_failures',[]),
         'requests':summary['model_requests'],'responses':len(list((path/'api_calls').glob('*.response.json'))),
         'errors':errors,'strict_inputs_verified':True,'task_success':summary['task_success']}
    print(json.dumps(row,ensure_ascii=False),flush=True)
    return row

rows=[]
# Two independent Task21 language conditions, then Task30. No shared episode state.
with ThreadPoolExecutor(max_workers=2) as pool:
    rows.extend(pool.map(episode,selected[:2]))
save(OUT/'execution_progress.json',rows)
def auth_stop(row):return any(e.get('http_status',e.get('status')) in [401,403,429] for e in row['errors'])
if not any(auth_stop(row) for row in rows):
    rows.append(episode(selected[2]));save(OUT/'execution_progress.json',rows)
    for row in list(rows):
        transient=row['termination']=='infrastructure_error' and any(e.get('category')=='timeout_or_connection_error' or e.get('http_status',e.get('status')) in [500,502,503,504] for e in row['errors'])
        if transient and not any(auth_stop(r) for r in rows):
            rows.append(episode((row['task'],row['task_id'],row['language']),'recovery'));save(OUT/'execution_progress.json',rows)
save(OUT/'execution_summary.json',{'episodes':rows,'primary_conditions_completed':sum(r['phase']=='primary' for r in rows),'human_reviews':0})
