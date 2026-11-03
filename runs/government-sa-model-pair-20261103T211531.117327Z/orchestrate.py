import argparse, hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
R=Path('/workspace/Sarj');sys.path.insert(0,str(R))
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export
TASK='GOV-GI-SA-001-ar';STATE=Path('/tmp/saudi_limit12000_pair_state.json')
PRIOR=R/'runs/government-sa-model-pair-20261103T173920.279515Z'
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def read(p):return json.loads(p.read_text())
def stripped(x):
 if isinstance(x,dict):return {k:stripped(v) for k,v in x.items() if k!='description'}
 if isinstance(x,list):return [stripped(v) for v in x]
 return x

def prepare():
 if STATE.exists():raise SystemExit('Existing plan or episode must not be overwritten or silently retried')
 if subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip():raise SystemExit('Require clean committed checkout')
 now=datetime.now(timezone.utc);stamp=now.strftime('%Y%m%dT%H%M%S.%fZ');commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 p=R/'runs'/('government-sa-model-pair-'+stamp);p.mkdir()
 hashes=runner.snapshot_inputs(p);previews={};conditions={};binding=runner.TASK_BINDINGS[TASK][0]
 from scripts.grade_saudi_vat import required_input_paths
 assert required_input_paths()<=set(hashes)
 old_task=read(PRIOR/'ar/inputs/domains/government/scenarios/sa_vat_example_audit/task.json')
 new_task=read(R/'domains/government/scenarios/sa_vat_example_audit/task.json')
 assert old_task['protocol']['limits']['max_message_characters']==6000
 old_task['protocol']['limits']['max_message_characters']=12000
 assert new_task==old_task,'Unexpected task change beyond authorized character budget'
 for lang in ('ar','en'):
  trial=binding.load_condition_trial(lang);public=trial.public_view();conditions[lang]=binding.condition_metadata(lang)
  previews[lang]={'model':'gpt-6-astra','instructions':trial.policy,'input':[{'role':'developer','content':runner._runtime_message(public['protocol'])},{'role':'user','content':public['agent_input']['user_request']}],'tools':runner._api_tools(public['tools'],lang),'parallel_tool_calls':False,'store':False,'include':['reasoning.encrypted_content'],'max_output_tokens':4096}
  old_preview=read(PRIOR/('initial_request_preview.'+lang+'.json'))
  assert old_preview['input'][0]['content'].count('6000')==1
  old_preview['input'][0]['content']=old_preview['input'][0]['content'].replace('6000','12000')
  assert old_preview==previews[lang],'Initial payload differs beyond disclosed character allowance'
  save(p/('initial_request_preview.'+lang+'.json'),previews[lang]);limits=trial.task['protocol']['limits']
 assert stripped(previews['ar'])==stripped(previews['en'])
 prior_hashes=read(PRIOR/'plan.json')['input_sha256_before_inference']
 changed={k for k in set(prior_hashes)|set(hashes) if prior_hashes.get(k)!=hashes.get(k)}
 allowed={'domains/government/scenarios/sa_vat_example_audit/task.json','domains/government/scenarios/sa_vat_example_audit/README.md','domains/government/scenarios/sa_vat_example_audit/evaluation_protocol.md','domains/government/scenarios/README.md'}
 assert changed<=allowed,'Unexpected runtime/source/rubric/schema change: '+str(changed-allowed)
 script=Path(__file__).read_bytes();(p/'orchestrate.py').write_bytes(script)
 plan={'experiment_type':'paired_development_pilot','task_number':6,'task_id':TASK,'created_at_utc':now.isoformat(),'created_at_beirut':now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),'frozen_commit':commit,'branch':'government-domain','requested_model':'gpt-6-astra','adapter_version':runner.ADAPTER_VERSION,'prompt_presentation':runner.PROMPT_PRESENTATION,'condition_order':['ar','en'],'episodes_per_condition':1,'settings':{'timeout_seconds':90,'max_output_tokens':4096,'reasoning_effort':None,'automatic_retries':0,'store':False,'parallel_tool_calls':False,'fresh_history_per_episode':True},'protocol_limits':limits,'conditions':conditions,'input_sha256_before_inference':hashes,'orchestrator_sha256':hashlib.sha256(script).hexdigest(),'credential_binding':'SARJ_OPENAI_API_KEY','preflight':{'initial_requests_equal_except_tool_documentation':True,'initial_request_change_from_previous_pair':'Only shared Arabic developer budget text6000→12000','strict_grader_dependencies_captured':True,'new_model_calls_before_plan':0},'user_authorization':'User explicitly requested increasing Task6 character limit and trying again.','prospective_protocol_change':{'old_max_message_characters':6000,'new_max_message_characters':12000,'scope':'Task6 only; shared runtime continues to enforce per-task limits','rationale':'Double the existing bounded allowance to give the numerical audit, table and citations headroom; not merely a threshold above observed6303/6372answers.','unchanged':'Question, sources, tools, shared policy, runtime/evaluator code, V1–V8 content criteria, all other task budgets and other tasks. API tokens/time unchanged from the preceding90s pair.','prior_results':'All old6kattempts and failures retained under their original protocol; not rescored or substituted.'},'prior_pair':PRIOR.relative_to(R).as_posix(),'changed_input_paths_from_prior_pair':sorted(changed),'automatic_retries_within_this_pair':0,'abort_rule':'Stop remaining conditions on changed inputs, infrastructure/evaluator or evidence-export failure. Preserve every attempt. Normal model failure continues to the other condition; no retry, model substitution or post-inference budget/source/rubric change.','human_review_status':'pending; software or AI labels are not human approval','limitations':'One fixed-order pair is a development pilot, not a language-effect estimate. Historical6000-character protocols are distinct. API4096-token limit still applies; no PDF vision/browser/calculator/persistent memory/government transaction tool is offered.'}
 save(p/'plan.json',plan);save(STATE,{'path':str(p),'frozen_commit':commit,'plan_sha256':hashlib.sha256((p/'plan.json').read_bytes()).hexdigest(),'completed':False})
 print(json.dumps({'prepared':str(p),'frozen_commit':commit,'captured_input_files':len(hashes),'character_limit':12000,'changed_inputs_from_prior':sorted(changed),'model_calls':0}),flush=True)

def run():
 state=read(STATE);p=Path(state['path']);plan=read(p/'plan.json');hashes=plan['input_sha256_before_inference']
 assert hashlib.sha256((p/'plan.json').read_bytes()).hexdigest()==state['plan_sha256']
 assert hashlib.sha256(Path(__file__).read_bytes()).hexdigest()==plan['orchestrator_sha256']
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==plan['frozen_commit']
 assert not (p/'ar').exists() and not (p/'en').exists(),'Never overwrite or rerun a started episode'
 rows=[];aborted=False
 for lang in ('ar','en'):
  assert runner._inputs_unchanged(hashes),'Frozen inputs changed before episode'
  print(json.dumps({'starting':lang,'pair':str(p)}),flush=True)
  dest,summary=runner.run(model='gpt-6-astra',live=True,task_id=TASK,tool_language=lang,timeout_seconds=90,max_output_tokens=4096,output=p/lang)
  assert read(dest/'manifest.json')['sha256']==hashes
  if (dest/'api_calls/001.request.json').exists():assert read(dest/'api_calls/001.request.json')==read(p/('initial_request_preview.'+lang+'.json'))
  export(dest);record=read(dest/'record.json');(dest/'final_answer.md').write_text(record['final_answer'])
  if record['termination']!='final':
   responses=sorted((dest/'api_calls').glob('*.response.json'))
   if responses:
    response=read(responses[-1]);parts=[c['text'] for item in response.get('output',[]) if item.get('type')=='message' for c in item.get('content',[]) if c.get('type')=='output_text'];text='\n'.join(parts)
    if text:
     (dest/'attempted_answer.md').write_text(text);save(dest/'attempted_answer_provenance.json',{'source_response':responses[-1].relative_to(dest).as_posix(),'provider_status':response.get('status'),'characters':len(text),'text_sha256':hashlib.sha256(text.encode()).hexdigest(),'accepted_final':False,'termination':record['termination'],'interpretation':'Rejected or unaccepted provider text retained verbatim, not substituted into accepted final or formal grade.'})
  rows.append({'language':lang,'summary':summary});save(p/'pair_summary.json',{'conditions':rows,'inputs_unchanged':runner._inputs_unchanged(hashes),'automatic_retries_within_pair':0,'human_reviews_completed':0})
  print(json.dumps({'completed':lang,'termination':summary['termination'],'evaluation_status':summary['evaluation_status'],'requests':summary['model_requests'],'tools':summary['tool_calls'],'tokens':record['metrics']['total_tokens'],'accepted_final_characters':len(record['final_answer'])}),flush=True)
  if summary['termination']=='infrastructure_error' or not summary['input_files_unchanged_during_run'] or summary['evaluation_status'] in ('infrastructure_error','evaluator_error'):
   aborted=True;break
 state.update(completed=not aborted,aborted=aborted);save(STATE,state)
 print(json.dumps({'pair_completed':not aborted,'aborted':aborted}),flush=True)

parser=argparse.ArgumentParser();parser.add_argument('action',choices=['prepare','run']);args=parser.parse_args();prepare() if args.action=='prepare' else run()
