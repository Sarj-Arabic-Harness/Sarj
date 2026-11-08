"""One fresh API episode for each failed Task71–73 condition requested by user."""
import sys,json,hashlib,datetime,subprocess,importlib,shutil
from pathlib import Path
sys.path.insert(0,'/workspace/Sarj')
from domains.government.shared.workspace_snapshot import required_input_paths
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export
ROOT=Path('/workspace/Sarj')
def read(p):return json.loads(p.read_text())
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def hashes(task):return {p:sha((ROOT/p).read_bytes()) for p in sorted(required_input_paths(task))}
report=read(ROOT/'docs/government/forms71_73_live_pilot.json')
selected=[e for e in report['episodes'] if e['phase']=='followups' and (e['termination']!='final' or e['corrected_required_failures'])]
assert [(e['task_number'],e['language']) for e in selected]==[(n,l) for n in [71,72,73] for l in ['ar','en']]
entries={e['task_id']:e for e in read(ROOT/'domains/government/scenarios/manifest.json')['tasks']}
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
out=ROOT/'runs'/('government-bedrock-forms71-73-requested-reruns-'+stamp);out.mkdir()
Path('/tmp/failed_forms_rerun_root').write_text(str(out)+'\n')
shutil.copyfile(__file__,out/'controller.py')
selected_inputs=[]
for e in selected:
 c=importlib.import_module(entries[e['task_id']]['path'].replace('/','.')+'.conditions')
 trial=c.load_condition_trial(e['language'])
 try:
  public=trial.public_view();previous=read(ROOT/e['episode']/'public_initial.json')
  assert public==previous,(e['task_number'],e['language'],'public inputs changed')
  selected_inputs.append({'number':e['task_number'],'task_id':e['task_id'],'language':e['language'],'previous_episode':e['episode'],'previous_required_failures':e['corrected_required_failures'],'public_initial_matches_previous':True,'public_initial_canonical_sha256':sha(json.dumps(public,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())})
 finally:trial.handler.close()
plan={'kind':'User-requested rerun of failed Task71–73 API conditions','selection_rule':'Select every latest condition with non-final termination or a required automatic failure after the documented private correction. One fresh episode per selected condition, serial task71,72,73 AR then EN; no retry-until-pass. No task, public input, model, runtime-budget or grader changes during this series. Stop on a renewed authentication failure.','requested_by_user':'rerun failled test before we move to next batch','provider':'bedrock','model':report['model'],'region':report['region'],'prompt_cache':'5m','request_timeout_seconds':180,'max_output_tokens':32768,'automatic_transport_retries':0,'frozen_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'task_input_sha256_before_inference':{task:hashes(task) for task in sorted({e['task_id'] for e in selected})},'selected_conditions':selected_inputs,'previous_report':'docs/government/forms71_73_live_pilot.json','private_evaluator_correction_already_applied':'docs/government/forms71_73_layout_correction/README.md','environment_observed_revision':'49','human_reviews':0,'task_success':None,'software_regressions':'All41 test methods previously passed; there are no failed software tests to repeat. Runtime dependency versions match the preserved validation.'}
save(out/'plan.json',plan)
(out/'README.md').write_text('# User-requested failed-condition reruns: Tasks71–73\n\nOne fresh model episode for each of the six latest failed conditions, with identical public inputs, model and limits. The existing corrected private evaluator is frozen before inference. Earlier answers are not fed back to the model. Every attempt, actual file and blank review is retained; human review remains pending. See plan.json for selection and exact input hashes.\n')
print('OUTPUT '+str(out),flush=True)
for e in selected_inputs:
 assert hashes(e['task_id'])==plan['task_input_sha256_before_inference'][e['task_id']]
 path=out/'reruns'/f"task-{e['number']}"/e['language']
 print(json.dumps({'starting':e['number'],'language':e['language'],'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}),flush=True)
 _,summary=run(model=plan['model'],provider='bedrock',region=plan['region'],prompt_cache='5m',live=True,timeout_seconds=180,max_output_tokens=32768,task_id=e['task_id'],tool_language=e['language'],output=path)
 export(path)
 assert read(path/'public_initial.json')==read(ROOT/e['previous_episode']/'public_initial.json')
 assert read(path/'api_calls/001.request.json')==read(ROOT/e['previous_episode']/'api_calls/001.request.json')
 ev=read(path/'evaluation.pending.json')
 print(json.dumps({'completed':e['number'],'language':e['language'],'termination':summary['termination'],'requests':summary['model_requests'],'automatic_failures':ev.get('known_required_failures'),'evaluation_status':ev['evaluation_status'],'initial_native_request_matches_previous':True},ensure_ascii=False),flush=True)
 if any(a.get('error',{}).get('provider_code')=='AccessDeniedException' for a in read(path/'attempts.json')):
  print('ACCESS_DENIED_STOPPED',flush=True);sys.exit(2)
print('REQUESTED_RERUNS_COMPLETE',flush=True)
