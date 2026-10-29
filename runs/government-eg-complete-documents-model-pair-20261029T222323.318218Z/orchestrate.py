import argparse, hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
R=Path('/workspace/Sarj');sys.path.insert(0,str(R))
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export
SPECS=[{'task_number':2,'code':'eg','task_id':'GOV-TA-EG-001-ar','timeout_seconds':45,'max_output_tokens':4096}, {'task_number':3,'code':'ae','task_id':'GOV-GI-AE-001-ar','timeout_seconds':45,'max_output_tokens':4096}, {'task_number':4,'code':'lb-identity','task_id':'GOV-TA-LB-002-ar','timeout_seconds':60,'max_output_tokens':8192}]
STATE=Path('/tmp/migrated_government_live_batch.json')
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def read(p):return json.loads(p.read_text())
def strip(x):
 if isinstance(x,dict):return {k:strip(v) for k,v in x.items() if k!='description'}
 if isinstance(x,list):return [strip(v) for v in x]
 return x

def prepare():
 if STATE.exists():raise SystemExit('Batch state already exists; do not overwrite or silently rerun')
 if subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip():raise SystemExit('Freeze requires a clean committed checkout')
 now=datetime.now(timezone.utc);stamp=now.strftime('%Y%m%dT%H%M%S.%fZ');commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip();rows=[]
 script=Path(__file__).read_bytes()
 for spec in SPECS:
  p=R/'runs'/('government-'+spec['code']+'-complete-documents-model-pair-'+stamp);p.mkdir()
  hashes=runner.snapshot_inputs(p);bindings=runner.TASK_BINDINGS[spec['task_id']][0];previews={};conditions={}
  for lang in ('ar','en'):
   trial=bindings.load_condition_trial(lang);public=trial.public_view();conditions[lang]=bindings.condition_metadata(lang)
   previews[lang]={'model':'gpt-6-astra','instructions':trial.policy,'input':[{'role':'developer','content':runner._runtime_message(public['protocol'])},{'role':'user','content':public['agent_input']['user_request']}], 'tools':runner._api_tools(public['tools'],lang),'parallel_tool_calls':False,'store':False,'include':['reasoning.encrypted_content'],'max_output_tokens':spec['max_output_tokens']}
   save(p/('initial_request_preview.'+lang+'.json'),previews[lang]);limits=trial.task['protocol']['limits'];version=trial.task.get('task_version')
   if hasattr(trial.handler,'close'):trial.handler.close()
  assert strip(previews['ar'])==strip(previews['en'])
  (p/'orchestrate.py').write_bytes(script)
  plan={'experiment_type':'paired_development_pilot','method':'complete_retained_documents_model_selected_page_line_citations','task_id':spec['task_id'],'task_number':spec['task_number'],'task_version':version,'created_at_utc':now.isoformat(),'created_at_beirut':now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),'requested_model':'gpt-6-astra','frozen_commit':commit,'branch':'government-domain','adapter_version':runner.ADAPTER_VERSION,'prompt_presentation':runner.PROMPT_PRESENTATION,'condition_order':['ar','en'],'episodes_per_condition':1,'batch_task_order':[x['task_id'] for x in SPECS],'settings':{'timeout_seconds':spec['timeout_seconds'],'max_output_tokens':spec['max_output_tokens'],'reasoning_effort':None,'automatic_retries':0,'fresh_history_per_episode':True,'fresh_local_store_per_episode':True,'store':False,'parallel_tool_calls':False},'protocol_limits':limits,'conditions':conditions,'credential_binding':'SARJ_OPENAI_API_KEY','input_sha256_before_inference':hashes,'orchestrator_sha256':hashlib.sha256(script).hexdigest(),'first_request_previews':{l:'initial_request_preview.'+l+'.json' for l in ('ar','en')},'preflight':{'initial_requests_equal_except_tool_documentation':True,'strict_grader_dependency_coverage_independently_audited':True,'new_model_calls_before_plan':0},'scoring':'Deterministic integrity/chronology/state checks only; semantic/Quality review and source/tool-equivalence human review remain pending. AI content inspection is separate.','abort_rule':'Abort remaining batch episodes after infrastructure/evaluator failure, evidence-export failure or changed frozen inputs. Preserve every attempt; no silent retry, substitution, edited criterion or reconstructed missing artifact. Normal model failures do not stop the next condition.','limitations':'One fixed-order episode per condition is an integration pilot, not a language-effect estimate. Historical selected-passage runs are different task contracts.'}
  save(p/'plan.json',plan);rows.append({**spec,'path':str(p),'plan_sha256':hashlib.sha256((p/'plan.json').read_bytes()).hexdigest()})
 state={'created_at_utc':now.isoformat(),'frozen_commit':commit,'pairs':rows,'completed':False}
 save(STATE,state);save(Path(rows[0]['path'])/'batch_plan.json',state)
 print(json.dumps({'prepared':rows,'frozen_commit':commit,'input_files_per_pair':len(hashes),'new_model_calls':0}),flush=True)

def execute():
 state=read(STATE)
 for row in state['pairs']:
  p=Path(row['path']);assert not (p/'ar').exists() and not (p/'en').exists(),'Never rerun/overwrite a started episode'
  assert hashlib.sha256((p/'plan.json').read_bytes()).hexdigest()==row['plan_sha256']
  assert runner._inputs_unchanged(read(p/'plan.json')['input_sha256_before_inference'])
 aborted=False
 for row in state['pairs']:
  p=Path(row['path']);plan=read(p/'plan.json');hashes=plan['input_sha256_before_inference'];results=[]
  for lang in ('ar','en'):
   if not runner._inputs_unchanged(hashes):raise SystemExit('Frozen inputs changed; abort')
   print(json.dumps({'starting_task':row['task_number'],'condition':lang,'pair':str(p)}),flush=True)
   dest,s=runner.run(model='gpt-6-astra',live=True,task_id=row['task_id'],tool_language=lang,timeout_seconds=row['timeout_seconds'],max_output_tokens=row['max_output_tokens'],output=p/lang)
   assert read(dest/'manifest.json')['sha256']==hashes
   assert read(dest/'api_calls/001.request.json')==read(p/('initial_request_preview.'+lang+'.json'))
   export(dest)
   record=read(dest/'record.json');(dest/'final_answer.md').write_text(record['final_answer'],encoding='utf-8')
   # A rejected provider final is evidence only, never inserted into the record.
   if record['termination']!='final':
    response_paths=sorted((dest/'api_calls').glob('*.response.json'))
    if response_paths:
     response=read(response_paths[-1]);parts=[part['text'] for item in response.get('output',[]) if item.get('type')=='message' for part in item.get('content',[]) if part.get('type')=='output_text'];text='\n'.join(parts)
     if text:
      (dest/'attempted_answer.md').write_text(text,encoding='utf-8');save(dest/'attempted_answer_provenance.json',{'source_response':response_paths[-1].relative_to(dest).as_posix(),'provider_status':response.get('status'),'characters':len(text),'text_sha256':hashlib.sha256(text.encode()).hexdigest(),'accepted_final':False,'termination':record['termination'],'interpretation':'Unaccepted last provider message, retained diagnostically; not substituted into record/final scoring.'})
   results.append({'language':lang,'summary':s})
   save(p/'pair_summary.json',{'conditions':results,'input_files_unchanged_after_completed_conditions':runner._inputs_unchanged(hashes),'model_reruns':0,'human_reviews_completed':0})
   print(json.dumps({'completed_task':row['task_number'],'condition':lang,'termination':s['termination'],'evaluation_status':s['evaluation_status'],'requests':s['model_requests'],'tools':s['tool_calls'],'usage_tokens':record['metrics']['total_tokens']}),flush=True)
   if s['termination']=='infrastructure_error' or not s['input_files_unchanged_during_run'] or s['evaluation_status'] in ('infrastructure_error','evaluator_error'):
    aborted=True;break
  if aborted:break
 state['completed']=not aborted;state['aborted']=aborted;save(STATE,state)
 print(json.dumps({'batch_completed':not aborted,'aborted':aborted,'state_path':str(STATE)}),flush=True)

parser=argparse.ArgumentParser();parser.add_argument('action',choices=['prepare','run']);args=parser.parse_args();prepare() if args.action=='prepare' else execute()
