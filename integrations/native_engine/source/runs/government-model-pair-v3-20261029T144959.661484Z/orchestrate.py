import json,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path('/workspace/Sarj');sys.path.insert(0,str(ROOT))
from scripts.run_government_model import run,snapshot_inputs,_inputs_unchanged,ADAPTER_VERSION,PROMPT_PRESENTATION
from scripts.export_government_walkthrough import export
from domains.government.scenarios.lb_civil_extract_inquiry.conditions import condition_metadata

def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
if subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).strip():raise SystemExit('Requires clean frozen committed checkout')
now=datetime.now(timezone.utc);pair=ROOT/'runs'/('government-model-pair-v3-'+now.strftime('%Y%m%dT%H%M%S.%fZ'));pair.mkdir()
Path('/tmp/task1_v3_live_pair_path').write_text(str(pair))
hashes=snapshot_inputs(pair)
task=json.loads((ROOT/'domains/government/scenarios/lb_civil_extract_inquiry/task.json').read_text())
plan={'experiment_type':'paired_development_pilot','task_id':task['task_id'],'task_version':'3.0','created_at_utc':now.isoformat(),'created_at_beirut':now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),'requested_model':'gpt-6-astra','frozen_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'branch':'government-domain','adapter_version':ADAPTER_VERSION,'prompt_presentation':PROMPT_PRESENTATION,'condition_order':['ar','en'],'episodes_per_condition':1,'settings':{'timeout_seconds':45,'max_output_tokens':4096,'reasoning_effort':None,'automatic_retries':0,'fresh_history_per_episode':True,'store':False,'parallel_tool_calls':False},'protocol_limits':task['protocol']['limits'],'conditions':{lang:condition_metadata(lang) for lang in ['ar','en']},'credential_binding':'SARJ_OPENAI_API_KEY','input_sha256_before_inference':hashes,'scoring':'Three automatic integrity checks; semantic/Quality results and source review stay pending independent human review. AI inspection is labelled separately.','abort_rule':'Stop remaining conditions after infrastructure/evaluator error or changed frozen inputs. Preserve all attempts. No silent retries, source edits or model substitutions. Ordinary model failure does not prevent the other condition.','limitations':'One episode per condition in fixed AR then EN order; development execution test, not statistical language comparison. V1/v2 outcomes do not test this revision.'}
save(pair/'plan.json',plan)
(pair/'orchestrate.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'pair_path':str(pair),'frozen_commit':plan['frozen_commit'],'input_files':len(hashes)}),flush=True)
rows=[]
for lang in plan['condition_order']:
 if not _inputs_unchanged(hashes):raise SystemExit('Frozen inputs changed; inference aborted')
 print('Starting tools-'+lang,flush=True)
 path,summary=run(model=plan['requested_model'],live=True,output=pair/lang,task_id=task['task_id'],tool_language=lang,timeout_seconds=45,max_output_tokens=4096)
 manifest=json.loads((path/'manifest.json').read_text());assert manifest['sha256']==hashes
 export(path)
 rows.append({'language':lang,'summary':summary})
 save(pair/'pair_summary.json',{'conditions':rows,'input_files_unchanged_after_completed_conditions':_inputs_unchanged(hashes),'model_reruns':0,'human_reviews_completed':0})
 print(json.dumps({'language':lang,'termination':summary['termination'],'evaluation_status':summary['evaluation_status'],'requests':summary['model_requests'],'tools':summary['tool_calls']}),flush=True)
 if summary['termination']=='infrastructure_error' or not summary['input_files_unchanged_during_run'] or summary['evaluation_status'] in ['infrastructure_error','evaluator_error']:
  print('Aborting remaining conditions after infrastructure/evaluation problem',flush=True);break
print('Retained pair: '+str(pair),flush=True)
