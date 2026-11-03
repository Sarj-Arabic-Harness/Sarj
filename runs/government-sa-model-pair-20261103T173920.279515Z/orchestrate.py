import argparse,hashlib,json,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
from zoneinfo import ZoneInfo
MAIN=Path('/workspace/Sarj');R=Path('/tmp/sarj-sa-rerun-1d9a1ed');sys.path.insert(0,str(R))
PRIOR=MAIN/'runs/government-sa-model-pair-20261103T172209.110832Z'
from scripts import run_government_model as runner
from scripts.export_government_walkthrough import export
TASK='GOV-GI-SA-001-ar';STATE=Path('/tmp/saudi_live_pair_timeout90_state.json')
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def read(p):return json.loads(p.read_text())
def stripped(x):
 if isinstance(x,dict):return {k:stripped(v) for k,v in x.items() if k!='description'}
 if isinstance(x,list):return [stripped(v) for v in x]
 return x

def prepare():
 if STATE.exists():raise SystemExit('Existing plan/episode must not be overwritten or silently retried')
 if subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip():raise SystemExit('Require clean committed checkout')
 now=datetime.now(timezone.utc);stamp=now.strftime('%Y%m%dT%H%M%S.%fZ');commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 p=MAIN/'runs'/('government-sa-model-pair-'+stamp);p.mkdir()
 hashes=runner.snapshot_inputs(p);previews={};conditions={};binding=runner.TASK_BINDINGS[TASK][0]
 from scripts.grade_saudi_vat import required_input_paths
 assert required_input_paths()<=set(hashes)
 for lang in ('ar','en'):
  trial=binding.load_condition_trial(lang);public=trial.public_view();conditions[lang]=binding.condition_metadata(lang)
  previews[lang]={'model':'gpt-6-astra','instructions':trial.policy,'input':[{'role':'developer','content':runner._runtime_message(public['protocol'])},{'role':'user','content':public['agent_input']['user_request']}],'tools':runner._api_tools(public['tools'],lang),'parallel_tool_calls':False,'store':False,'include':['reasoning.encrypted_content'],'max_output_tokens':4096}
  save(p/('initial_request_preview.'+lang+'.json'),previews[lang]);limits=trial.task['protocol']['limits']
 assert stripped(previews['ar'])==stripped(previews['en'])
 assert hashes==read(PRIOR/'plan.json')['input_sha256_before_inference'],'Inputs differ from original frozen experiment'
 for lang in ('ar','en'):
  assert previews[lang]==read(PRIOR/('initial_request_preview.'+lang+'.json')),'Initial payload differs from original experiment'
 script=Path(__file__).read_bytes();(p/'orchestrate.py').write_bytes(script)
 plan={'experiment_type':'paired_development_pilot','task_number':6,'task_id':TASK,'created_at_utc':now.isoformat(),'created_at_beirut':now.astimezone(ZoneInfo('Asia/Beirut')).isoformat(),'frozen_commit':commit,'branch':'government-domain','requested_model':'gpt-6-astra','adapter_version':runner.ADAPTER_VERSION,'prompt_presentation':runner.PROMPT_PRESENTATION,'condition_order':['ar','en'],'episodes_per_condition':1,'settings':{'timeout_seconds':90,'max_output_tokens':4096,'reasoning_effort':None,'automatic_retries':0,'store':False,'parallel_tool_calls':False,'fresh_history_per_episode':True},'protocol_limits':limits,'conditions':conditions,'input_sha256_before_inference':hashes,'orchestrator_sha256':hashlib.sha256(script).hexdigest(),'credential_binding':'SARJ_OPENAI_API_KEY','preflight':{'initial_requests_equal_except_tool_documentation':True,'strict_grader_dependencies_captured':True,'new_model_calls_before_plan':0},'method':'Complete retained59page guide; generic search/read; model-selected previously observed page/line citations; no public privateanswer/reference map','abort_rule':'Stop remaining conditions on changedinputs, infrastructure/evaluator or evidence export failure; preserve everyattempt. Normalmodelfailure continues to nextcondition. No retry, modelsubstitution or post-inference rubric/source/budgetchange.','human_review_status':'pending; no AI or fixture label supplies humanapproval','limitations':'Onefixed-orderpair is an integrationpilot, not language-effect estimate. Fulltext interface has recorded Arabic/PDFextraction limits; no calculator/vision/browser/memory/officialsystem is offered.'}
 plan.update(prior_aborted_attempt=PRIOR.relative_to(MAIN).as_posix(),user_authorization='User explicitly requested try again now after the published HTTP429 failure.',execution_checkout='Detached worktree at the original frozen commit; byte-identical329inputs and both initialrequests verified before inference.',same_frozen_inputs_and_requests_as_prior_attempt=True,automatic_retries_within_this_pair=0)
 plan.update(recent_interrupted_attempt='runs/government-sa-model-pair-20261103T173525.884747Z',transport_adjustment_before_inference={'previous_request_timeout_seconds':45,'request_timeout_seconds':90,'reason':'Previous fresh Arabic run returned seven tool-call responses, then request8 timed out at45seconds before an answer. Preserve that interruption; this is a separate fresh pair with only the transport deadline changed.','unchanged_task_wall_seconds':300,'unchanged_question_sources_rubric_tools_and_initial_payloads':True,'all_prior_attempts_preserved':True},automatic_retries_within_this_pair=0)
 save(p/'plan.json',plan);save(STATE,{'path':str(p),'frozen_commit':commit,'plan_sha256':hashlib.sha256((p/'plan.json').read_bytes()).hexdigest(),'completed':False})
 print(json.dumps({'prepared':str(p),'frozen_commit':commit,'captured_input_files':len(hashes),'model_calls':0}),flush=True)

def run():
 state=read(STATE);p=Path(state['path']);plan=read(p/'plan.json');hashes=plan['input_sha256_before_inference']
 assert hashlib.sha256((p/'plan.json').read_bytes()).hexdigest()==state['plan_sha256']
 assert hashlib.sha256(Path(__file__).read_bytes()).hexdigest()==plan['orchestrator_sha256'],'Orchestrator changed after plan'
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==plan['frozen_commit'],'Checkout commit changed after plan'
 assert not (p/'ar').exists() and not (p/'en').exists(),'Never overwrite/rerun a started episode'
 rows=[];aborted=False
 for lang in ('ar','en'):
  assert runner._inputs_unchanged(hashes),'Frozen inputs changed beforeepisode'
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
     (dest/'attempted_answer.md').write_text(text);save(dest/'attempted_answer_provenance.json',{'source_response':responses[-1].relative_to(dest).as_posix(),'provider_status':response.get('status'),'characters':len(text),'text_sha256':hashlib.sha256(text.encode()).hexdigest(),'accepted_final':False,'termination':record['termination'],'interpretation':'Original rejected/unaccepted providertext; never substituted into acceptedrecord or formalgrade.'})
  rows.append({'language':lang,'summary':summary});save(p/'pair_summary.json',{'conditions':rows,'inputs_unchanged':runner._inputs_unchanged(hashes),'model_retries':0,'human_reviews_completed':0})
  print(json.dumps({'completed':lang,'termination':summary['termination'],'evaluation_status':summary['evaluation_status'],'requests':summary['model_requests'],'tools':summary['tool_calls'],'tokens':record['metrics']['total_tokens']}),flush=True)
  if summary['termination']=='infrastructure_error' or not summary['input_files_unchanged_during_run'] or summary['evaluation_status'] in ('infrastructure_error','evaluator_error'):
   aborted=True;break
 state.update(completed=not aborted,aborted=aborted);save(STATE,state)
 print(json.dumps({'pair_completed':not aborted,'aborted':aborted}),flush=True)

parser=argparse.ArgumentParser();parser.add_argument('action',choices=['prepare','run']);args=parser.parse_args();prepare() if args.action=='prepare' else run()
