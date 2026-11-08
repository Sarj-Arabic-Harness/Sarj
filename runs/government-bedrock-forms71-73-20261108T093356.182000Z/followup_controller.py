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
selected=[]
for e in entries:
 for lang in ['ar','en']:
  path=out/'initial'/f"task-{e['number']}"/lang
  summary=json.loads((path/'summary.json').read_text());ev=json.loads((path/'evaluation.pending.json').read_text())
  if summary['termination']!='final' or ev.get('known_required_failures'):
   selected.append({'number':e['number'],'task_id':e['task_id'],'language':lang,'initial_termination':summary['termination'],'initial_failures':ev.get('known_required_failures')})
selection=out/'followup_selection.json'
assert not selection.exists(),'Followup selection already exists; inspect before restarting'
save(selection,{'rule':plan['selection_rule'],'selected_before_followup_inference':selected,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_changes':False})
for e in selected:
 assert hashes(e['task_id'])==plan['task_input_sha256_before_inference'][e['task_id']]
 path=out/'followups'/f"task-{e['number']}"/e['language'];assert not path.exists()
 print(json.dumps({'starting':e['number'],'language':e['language'],'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}),flush=True)
 _,summary=run(model=plan['model'],provider='bedrock',region=plan['region'],prompt_cache=plan['prompt_cache'],live=True,timeout_seconds=180,max_output_tokens=32768,task_id=e['task_id'],tool_language=e['language'],output=path)
 export(path);ev=json.loads((path/'evaluation.pending.json').read_text())
 print(json.dumps({'completed':e['number'],'language':e['language'],'termination':summary['termination'],'requests':summary['model_requests'],'automatic_failures':ev.get('known_required_failures'),'evaluation_status':ev['evaluation_status']},ensure_ascii=False),flush=True)
 attempts=json.loads((path/'attempts.json').read_text())
 if any(a.get('error',{}).get('provider_code')=='AccessDeniedException' for a in attempts):
  print('ACCESS_DENIED_STOPPED',flush=True);sys.exit(2)
print('FOLLOWUP_SERIES_COMPLETE',flush=True)
