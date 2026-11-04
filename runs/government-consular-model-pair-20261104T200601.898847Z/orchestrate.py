"""Freeze and run one Task 10 development pair; never overwrite or silently retry."""
import hashlib,json,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
R=Path('/workspace/Sarj');sys.path.insert(0,str(R))
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export
from scripts.grade_consular_birth import required_input_paths
TASK='GOV-TA-LB-003-ar';MODEL='gpt-6-astra';STATE=Path('/tmp/consular_live_pair_state.json')
def read(p):return json.loads(p.read_text())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def strip_descriptions(v):
 if isinstance(v,dict):return {k:strip_descriptions(x)for k,x in v.items()if k!='description'}
 if isinstance(v,list):return [strip_descriptions(x)for x in v]
 return v

def prepare():
 work=read(Path('/tmp/task10_work_state.json'));validation=read(R/work['validation']/'validation_gate.json');controls=read(R/work['software']/'summary.json')
 assert validation['passed'] and validation['production_input_hashes_unchanged'] and controls['all_passed'] and controls['inputs_unchanged'],'Validation must be resolved before inference'
 from domains.government.scenarios.lb_consular_birth_revision.full_corpus import build
 build(False)
 assert not STATE.exists(),'Never overwrite an existing experiment'
 assert not subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip(),'Freeze a clean committed checkout'
 now=datetime.now(timezone.utc);commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 pair=R/'runs'/('government-consular-model-pair-'+now.strftime('%Y%m%dT%H%M%S.%fZ'));pair.mkdir()
 hashes=runner.snapshot_inputs(pair);assert required_input_paths()<=set(hashes)
 previews={};metadata={}
 for language in ('ar','en'):
  binding=runner.TASK_BINDINGS[TASK][0];trial=binding.load_condition_trial(language);public=trial.public_view();metadata[language]=binding.condition_metadata(language)
  previews[language]={'model':MODEL,'instructions':trial.policy,'input':[{'role':'developer','content':runner._runtime_message(public['protocol'])},{'role':'user','content':public['agent_input']['user_request']}],'tools':runner._api_tools(public['tools'],language),'parallel_tool_calls':False,'store':False,'include':['reasoning.encrypted_content'],'max_output_tokens':8192}
  save(pair/('initial_request_preview.'+language+'.json'),previews[language]);limits=trial.task['protocol']['limits'];trial.handler.close()
  assert {t['name']for t in previews[language]['tools']}=={'list_documents','search_documents','read_document','read_guide','save_guide'}
 assert strip_descriptions(previews['ar'])==strip_descriptions(previews['en'])
 assert limits=={'max_agent_steps':32,'max_tool_calls':24,'max_user_turns':2,'max_wall_seconds':300,'max_message_characters':12000}
 script=Path(__file__).read_bytes();(pair/'orchestrate.py').write_bytes(script)
 plan={'experiment_type':'paired_development_pilot','task_number':10,'task_id':TASK,'created_at_utc':now.isoformat(),'created_at_beirut':now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),'frozen_commit':commit,'branch':'government-domain','requested_model':MODEL,'adapter_version':runner.ADAPTER_VERSION,'prompt_presentation':runner.PROMPT_PRESENTATION,'condition_order':['ar','en'],'episodes_per_condition':1,'settings':{'timeout_seconds':90,'max_output_tokens':8192,'reasoning_effort':None,'automatic_retries':0,'store':False,'parallel_tool_calls':False,'fresh_history_per_episode':True},'protocol_limits':limits,'conditions':metadata,'input_sha256_before_inference':hashes,'orchestrator_sha256':hashlib.sha256(script).hexdigest(),'credential_binding':'SARJ_OPENAI_API_KEY','user_authorization':'User requested the next task after Task9 completion; continue the established source, construction, validation, paired API and archive workflow. No human ratings supplied.','scope':'Actual-source Arabic Lebanese consular birth guide, three saved scopes via two benchmark-authored user updates. Minor, adult with consular decision, adult without decision. No invented citizen, case, official record or government action.','coverage':'Lebanese F02 development task: two consequential corrections and within-episode intent/local draft state. No independent long-term memory, planning, recovery or cross-application government execution claim.','reuse':'Existing Sarj committed-save user-update mechanism and actual-file store; inspected BFCL multi_turn_base_0 and PL-ADMIN-006 method patterns only. No foreign rules, fictional citizen facts or upstream task text imported.','budget_rationale':'One complete 195-line official HTML page and three moderate saved guide scopes. Fixed 32-step, 24-call, 300-second allowance; two scheduled user turns; 12000 combined section characters per guide and 12000 per public message, 8192 API output tokens.','prospective_evaluation_note':'Two exact authored updates follow committed saves one and two irrespective of semantic content. Invalid, stale and identical idempotent retries do not advance them. All saved stages need genuine previously observed citations and protected initial followup text. First/middle/every final-scope draft require separate semantic review. No fixed source-reading path or post-result criteria changes.','preflight':{'initial_requests_equal_except_tool_documentation':True,'strict_grader_dependencies_captured':True,'new_model_calls_before_plan':0},'abort_rule':'Abort remaining conditions on input change or infrastructure/evaluator/export failure. Preserve every attempt. Ordinary model failure continues to the other condition. No automatic retry, model substitution or post-result task/source/rubric/budget edit.','human_review_status':'Pending source/transcription, Arabic, interface-equivalence and semantic/Quality review. No AI/software judgment is human approval.','limitations':'One fixed-order pair is not an estimate of language effects. Full retained HTML text, not video/image understanding; no live web, shell, citizen database, persistent memory or official API. Source circular 1/84, numeric age/interval and personal records remain unknown; API dollar pricing unverified.'}
 save(pair/'plan.json',plan);save(STATE,{'path':str(pair),'frozen_commit':commit,'plan_sha256':hashlib.sha256((pair/'plan.json').read_bytes()).hexdigest(),'completed':False})
 print(json.dumps({'prepared':str(pair),'frozen_commit':commit,'captured_input_files':len(hashes),'model_calls':0}),flush=True)

def run():
 state=read(STATE);pair=Path(state['path']);plan=read(pair/'plan.json');hashes=plan['input_sha256_before_inference']
 assert hashlib.sha256((pair/'plan.json').read_bytes()).hexdigest()==state['plan_sha256']
 assert hashlib.sha256(Path(__file__).read_bytes()).hexdigest()==plan['orchestrator_sha256']
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==plan['frozen_commit']
 assert not (pair/'ar').exists()and not (pair/'en').exists(),'Never overwrite a started episode'
 rows=[];aborted=False
 for language in ('ar','en'):
  assert runner._inputs_unchanged(hashes)
  print(json.dumps({'starting':language,'pair':str(pair)}),flush=True)
  destination,summary=runner.run(model=MODEL,live=True,task_id=TASK,tool_language=language,timeout_seconds=90,max_output_tokens=8192,output=pair/language)
  assert read(destination/'manifest.json')['sha256']==hashes
  first=destination/'api_calls/001.request.json'
  if first.exists():assert read(first)==read(pair/('initial_request_preview.'+language+'.json'))
  export(destination);record=read(destination/'record.json');(destination/'final_answer.md').write_text(record['final_answer'])
  if record['termination']!='final':
   responses=sorted((destination/'api_calls').glob('*.response.json'))
   if responses:
    response=read(responses[-1]);parts=[c['text']for x in response.get('output',[])if x.get('type')=='message'for c in x.get('content',[])if c.get('type')=='output_text'];attempt='\n'.join(parts)
    if attempt:
     (destination/'attempted_answer.md').write_text(attempt);save(destination/'attempted_answer_provenance.json',{'source_response':responses[-1].relative_to(destination).as_posix(),'provider_status':response.get('status'),'characters':len(attempt),'text_sha256':hashlib.sha256(attempt.encode()).hexdigest(),'accepted_final':False,'termination':record['termination'],'meaning':'Unaccepted provider text retained verbatim, never substituted for the recorded final or score.'})
  rows.append({'language':language,'summary':summary});save(pair/'pair_summary.json',{'conditions':rows,'inputs_unchanged':runner._inputs_unchanged(hashes),'automatic_retries_within_pair':0,'human_reviews_completed':0})
  print(json.dumps({'completed':language,'termination':summary['termination'],'evaluation_status':summary['evaluation_status'],'requests':summary['model_requests'],'tools':summary['tool_calls'],'tokens':record['metrics']['total_tokens'],'final_characters':len(record['final_answer'])}),flush=True)
  if summary['termination']=='infrastructure_error' or not summary['input_files_unchanged_during_run'] or summary['evaluation_status']in ('infrastructure_error','evaluator_error'):
   aborted=True;break
 state.update(completed=not aborted,aborted=aborted);save(STATE,state);print(json.dumps({'pair_completed':not aborted,'aborted':aborted}),flush=True)
if __name__=='__main__':
 assert len(sys.argv)==2 and sys.argv[1]in('prepare','run')
 prepare()if sys.argv[1]=='prepare'else run()
