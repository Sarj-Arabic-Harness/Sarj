from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timezone
from collections import Counter
import json,hashlib,subprocess,sys,shutil
ROOT=Path('/workspace/Sarj');sys.path.insert(0,str(ROOT))
from scripts.run_government_model import run
from scripts.run_government_workspace_software import run_control
from scripts.export_government_walkthrough import export
from domains.government.shared.workspace_snapshot import required_input_paths

def now():return datetime.now(timezone.utc).isoformat()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def load(p):return json.loads(p.read_text())
entries=[e for e in load(ROOT/'domains/government/scenarios/manifest.json')['tasks'] if e['number'] in range(22,31)]
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
pair=ROOT/'runs'/('government-batch03-model-pairs-'+stamp);pair.mkdir()
software=ROOT/'runs'/('government-batch03-software-'+stamp);software.mkdir()
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
settings={'model':'gpt-6-astra','timeout_seconds':180,'max_output_tokens':16384,'reasoning_effort':None,'automatic_retries':0,'store':False,'parallel_tool_calls':False}
plan={'kind':'prospective_construction_pilot_not_statistical_model_comparison','created_at_utc':now(),'frozen_commit':commit,'task_numbers':list(range(22,31)), 'reserved_deferred_task':21,'conditions':['ar','en'],'settings':settings,'episode_concurrency':3,
 'ordering':'Task number ascending, ar then en, queued at concurrency three; not randomized. One episode per condition. No causal performance or ranking inference.',
 'input_sha256_by_task':{e['task_id']:{r:hashlib.sha256((ROOT/r).read_bytes()).hexdigest() for r in sorted(required_input_paths(e['task_id']))} for e in entries},
 'human_reviews':0,'official_submissions':0}
save(pair/'plan.json',plan);save(software/'plan.json',{**plan,'kind':'authored_software_controls_no_model','model_API_calls':0})
shutil.copyfile(__file__,pair/'orchestration.py')
paths={'pair':pair.relative_to(ROOT).as_posix(),'software':software.relative_to(ROOT).as_posix(),'frozen_commit':commit}
save(Path('/tmp/government-batch03/run_paths.json'),paths)
controls=[]
for e in entries:
 for lang in ['ar','en']:
  _,ev,s=run_control(e['task_id'],software/f"task-{e['number']}"/lang,lang)
  controls.append({'number':e['number'],**s})
  if s['deterministic_failures'] or s['evaluation_status']!='pending_review':raise RuntimeError('Authored control failed; no model calls made')
save(software/'summary.json',controls)
print('CONTROLS '+json.dumps({'episodes':len(controls),'deterministic_failures':0,'API_calls':0}),flush=True)
results=[]

def execute(e,lang):
 dest=pair/f"task-{e['number']}"/lang
 _,summary=run(model=settings['model'],live=True,output=dest,task_id=e['task_id'],tool_language=lang,timeout_seconds=settings['timeout_seconds'],max_output_tokens=settings['max_output_tokens'],reasoning_effort=None)
 record=load(dest/'record.json');ev=load(dest/'evaluation.pending.json')
 assert load(dest/'manifest.json')['sha256']==plan['input_sha256_by_task'][e['task_id']]
 export(dest)
 answer=record.get('final_answer')
 (dest/'final_answer.md').write_text((answer if answer else 'No accepted final answer. Inspect the raw API exchanges, termination and any retained artifacts.')+'\n')
 lines=['# Actual model answer and artifacts','',f"Task {e['number']}; tool language {lang}; model {settings['model']}. Termination: {record['termination']}. Human review pending.",'','## Accepted final answer','',answer or 'No accepted final answer.','']
 for v in record['final_state'].get('versions',[]):
  lines += [f"## Saved revision {v['revision']}",'']
  for f in v['files']:
   path=dest/'artifacts'/f['path'];relative='artifacts/'+f['path']
   lines += [f"### [{path.name}]({relative})",'']
   if path.suffix in {'.md','.json','.csv','.txt'}:
    text=path.read_text();fence='`'*max(4,max((len(x)+1 for x in __import__('re').findall(r'`+',text)),default=4))
    lines += [fence+('json' if path.suffix=='.json' else 'text'),text,fence,'']
   else:lines += ['Original binary artifact linked above; not reconstructed.','']
 (dest/'answer_and_artifacts.md').write_text('\n'.join(lines)+'\n')
 return {'number':e['number'],'task_id':e['task_id'],'language':lang,'path':dest.relative_to(ROOT).as_posix(),
 'termination':summary['termination'],'requests':summary['model_requests'],'tool_calls':summary['tool_calls'],
 'automatic_failures':ev.get('known_required_failures'),'evaluation_status':summary['evaluation_status'],'task_success':summary['task_success'],
 'inputs_unchanged':summary['input_files_unchanged_during_run'],'returned_models':record['model']['returned']}

started=now()
with ThreadPoolExecutor(max_workers=3) as pool:
 jobs={pool.submit(execute,e,lang):(e['number'],lang) for e in entries for lang in ['ar','en']}
 for job in as_completed(jobs):
  result=job.result();results.append(result);results.sort(key=lambda r:(r['number'],r['language']))
  save(pair/'progress.json',{'started_at_utc':started,'updated_at_utc':now(),'results':results})
  print('EPISODE '+json.dumps(result,ensure_ascii=False),flush=True)
report={'status':'completed_attempts_not_human_approved','pair_path':paths['pair'],'software_path':paths['software'],'frozen_commit':commit,
 'model':settings['model'],'conditions':['ar','en'],'task_numbers':list(range(22,31)),'settings':settings,
 'episode_concurrency':3,'started_at_utc':started,'finished_at_utc':now(),'human_review_completed':False,'results':results,
 'counts':dict(Counter(r['termination'] for r in results)),'ordering':plan['ordering']}
save(pair/'report.json',report)
print('COMPLETE '+json.dumps({'paths':paths,'counts':report['counts']}),flush=True)
