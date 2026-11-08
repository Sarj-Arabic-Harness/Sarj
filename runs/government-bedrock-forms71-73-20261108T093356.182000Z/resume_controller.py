import sys,json,hashlib,datetime
from pathlib import Path
sys.path.insert(0,'/workspace/Sarj')
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export
ROOT=Path('/workspace/Sarj');out=ROOT/'runs/government-bedrock-forms71-73-20261108T093356.182000Z'
plan=json.loads((out/'plan.json').read_text())
entries=[e for e in json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks'] if e['number'] in [71,72,73]]
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def hashes(task):return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sorted(required_input_paths(task))}
for e in entries:
 assert hashes(e['task_id'])==plan['task_input_sha256_before_inference'][e['task_id']],e['task_id']
continuation=out/'continuation.json'
if not continuation.exists():save(continuation,{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'environment_observed_revision':'46','reason':'User refreshed Bedrock key and published environment; continue the unchanged prospective protocol. Original 403 trial and one-token access diagnostic remain unchanged.','remaining_initial_order':['71/en','72/ar','72/en','73/ar','73/en'],'followup_rule':plan['selection_rule'],'input_hashes_match_original_plan':True,'human_reviews':0})
for e in entries:
 for lang in ['ar','en']:
  path=out/'initial'/f"task-{e['number']}"/lang
  if path.exists():
   assert (path/'record.json').exists(),'Existing incomplete directory requires inspection'
   continue
  assert hashes(e['task_id'])==plan['task_input_sha256_before_inference'][e['task_id']]
  print(json.dumps({'starting':e['number'],'language':lang,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}),flush=True)
  _,summary=run(model=plan['model'],provider='bedrock',region=plan['region'],prompt_cache=plan['prompt_cache'],live=True,timeout_seconds=180,max_output_tokens=32768,task_id=e['task_id'],tool_language=lang,output=path)
  export(path)
  ev=json.loads((path/'evaluation.pending.json').read_text())
  print(json.dumps({'completed':e['number'],'language':lang,'termination':summary['termination'],'requests':summary['model_requests'],'automatic_failures':ev.get('known_required_failures'),'evaluation_status':ev['evaluation_status']},ensure_ascii=False),flush=True)
  attempts=json.loads((path/'attempts.json').read_text())
  if any(a.get('error',{}).get('provider_code')=='AccessDeniedException' for a in attempts):
   print('ACCESS_STILL_DENIED_STOPPED',flush=True);sys.exit(2)
print('INITIAL_SERIES_COMPLETE',flush=True)
