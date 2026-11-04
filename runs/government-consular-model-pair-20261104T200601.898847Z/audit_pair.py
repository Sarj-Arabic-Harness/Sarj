import hashlib,json,re,sys
from pathlib import Path
from datetime import datetime,timezone
R=Path('/workspace/Sarj');sys.path.insert(0,str(R));P=Path(json.loads(Path('/tmp/consular_live_pair_state.json').read_text())['path'])
from scripts.grade_consular_birth import verify_run_inputs,required_input_paths
from evaluation.evaluate import evaluate_run,digest_record
from domains.government.scenarios.lb_consular_birth_revision import tools,conditions,checks
from evaluation.document_inquiry import CITATION, BRACKETED
read=lambda p:json.loads(p.read_text())
jsonstr=lambda v:json.dumps(v,ensure_ascii=False,allow_nan=False,separators=(',',':'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
plan=read(P/'plan.json');hashes=plan['input_sha256_before_inference'];hash_report={'status':'passed','captured_inputs':len(hashes),'all_snapshots_and_frozen_Git_match':True}
import subprocess
for name,digest in hashes.items():
 assert sha(R/name)==digest,(name,'current')
 raw=subprocess.check_output(['git','show',plan['frozen_commit']+':'+name],cwd=R)
 assert hashlib.sha256(raw).hexdigest()==digest,(name,'Git')
 for sub in ('inputs','ar/inputs','en/inputs'):
  assert sha(P/sub/name)==digest,(name,sub)
rows=[]
languages=sys.argv[1:] or ['ar','en']
for lang in languages:
 d=P/lang;record=read(d/'record.json');manifest=read(d/'manifest.json');summary=read(d/'summary.json');review=read(d/'review.template.json');evaluation=read(d/'evaluation.pending.json');attempts=read(d/'attempts.json')
 assert manifest['sha256']==hashes
 verify_run_inputs(record,d/'manifest.json')
 assert record['task']['task_id']=='GOV-TA-LB-003-ar';assert record['condition']['tool_language']==lang
 assert record['input_files_unchanged_during_run'] is True
 fresh=conditions.load_condition_trial(lang); assert read(d/'public_initial.json')==fresh.public_view();fresh.handler.close()
 freshinitial=read(P/('initial_request_preview.'+lang+'.json'))
 request_paths=sorted((d/'api_calls').glob('*.request.json'));response_paths=sorted((d/'api_calls').glob('*.response.json'))
 assert len(request_paths)==len(response_paths)==len(attempts)==summary['model_requests']
 assert request_paths[0].name=='001.request.json';assert read(request_paths[0])==freshinitial
 history=freshinitial['input'].copy()
 public=[e for e in record['trace']if e['visibility']=='agent']
 cursor=0;provider_calls=[];provider_messages=[];received_ids=[];usage={k:0 for k in ('input_tokens','output_tokens','total_tokens')};chain=0;all_text=[]
 def consume(kind,content=None):
  global cursor
  event=public[cursor];cursor+=1
  assert event['kind']==kind,(lang,'event kind',kind,event)
  if content is not None:assert event['payload']['content']==content,(lang,'message')
  return event
 for index,(request_path,response_path,attempt)in enumerate(zip(request_paths,response_paths,attempts),1):
  assert request_path.name==f'{index:03d}.request.json';assert response_path.name==f'{index:03d}.response.json'
  request,response=read(request_path),read(response_path)
  expected={**freshinitial,'input':history};assert request==expected,(lang,index,'history differs')
  assert response['status']=='completed',(lang,index,'noncompleted',response['status'])
  assert attempt['number']==index and attempt['status']=='processed'
  assert response['id']==attempt['response_id'];assert response['model']==attempt['model'];received_ids.append(response['id'])
  assert attempt['usage']=={k:response['usage'][k]for k in usage}
  assert response['usage']['input_tokens']+response['usage']['output_tokens']==response['usage']['total_tokens']
  for k in usage:usage[k]+=response['usage'][k]
  output=response['output'];calls=[x for x in output if x['type']=='function_call'];messages=[x for x in output if x['type']=='message'];assert len(calls)<=1
  assert all(x['type']in('function_call','message','reasoning')for x in output)
  text_parts=[]
  for message in messages:
   assert message['role']=='assistant'
   for part in message['content']:
    assert part['type']in('output_text','refusal');text_parts.append(part['text']if part['type']=='output_text'else part['refusal'])
  history=history+output
  if calls:
   for content in text_parts:
    e=consume('assistant_message',content);provider_messages.append({'request':index,'seq':e['seq'],'kind':'assistant_message','characters':len(content)})
   call=calls[0];args=json.loads(call['arguments']);e=consume('tool_call');assert e['payload']['name']==call['name']and e['payload']['arguments']==args
   result=consume('tool_result');assert result['payload']['call_id']==e['payload']['call_id'];assert result['payload']['name']==call['name']
   observation={'type':'function_call_output','call_id':call['call_id'],'output':jsonstr(result['payload']['result'])}
   history=history+[observation]
   while cursor < len(public) and public[cursor]['kind']=='user_message':
    user=consume('user_message');history.append({'role':'user','content':user['payload']['content']})
   provider_calls.append({'request':index,'provider_call_id':call['call_id'],'runtime_call_id':e['payload']['call_id'],'name':call['name'],'arguments':args,'tool_call_seq':e['seq'],'result_seq':result['seq'],'next_request_exact_observation':index<len(request_paths)})
  else:
   joined='\n'.join(text_parts);kind='assistant_message'if messages and all(x.get('phase')=='commentary'for x in messages)else'final'
   e=consume(kind,joined);provider_messages.append({'request':index,'seq':e['seq'],'kind':kind,'characters':len(joined)})
   if kind=='final':assert index==len(request_paths);assert joined==record['final_answer'];all_text.append(joined)
  chain+=1
 assert cursor==len(public),(lang,'unmatched public events',cursor,len(public))
 assert len(received_ids)==len(set(received_ids))
 assert len(provider_calls)==record['metrics']['tool_calls']==summary['tool_calls']
 assert all(record['metrics'][k]==usage[k]for k in usage)
 assert record['metrics']['usage_coverage']=='complete'and record['metrics']['measurement_status']=='provider_reported'
 assert record['metrics']['cost_usd'] is None and record['metrics']['cost_basis']=='not_verified'
 assert (d/'final_answer.md').read_text()==record['final_answer']
 assert json.dumps(record['final_answer'],ensure_ascii=False) in (d/'api_walkthrough.md').read_text()
 assert len(record['final_answer'])<=plan['protocol_limits']['max_message_characters']
 assert review['run_digest']==digest_record(record)==summary['run_digest'];assert review['review_kind']=='human'and review['reviewer']==''and review['template_status']=='unfilled_not_a_review'
 assert all(c['passed']is None and c['evidence']==[]and c['reason']==''for c in review['checks'].values())
 assert all(review['quality'][k]is None for k in ('evidence_fidelity','essential_information','clarity','material_misinformation','outcome_branch'))
 assert review['quality']['evidence']==[]and review['quality']['reason']==''
 with checks.artifact_context(d):expected_evaluation=evaluate_run(record)
 expected_evaluation['condition']=record['condition'];assert evaluation==expected_evaluation
 assert evaluation['task_success']is None and evaluation['evaluation_status']=='pending_review'
 assert summary['human_review_completed']is False
 replay=checks._replay(record);assert replay['bad']==[]
 pages={(doc['document_id'],page['page']):len(page['lines'])for doc in replay['corpus']['documents']for page in doc['pages']}
 cite_regex=re.compile(r'\[([^\[\]\s#]+)#p([1-9][0-9]*):L([1-9][0-9]*)-L([1-9][0-9]*)\]')
 brackets=re.compile(r'\[[^\[\]\n]*(?:\]|(?=\n|$))')
 citation_rows=[];notation=[];citation_errors=[]
 targets=[e for e in public if e['kind']in('assistant_message','final')]
 guides=[]
 for write in replay['writes']:
  version=write['version'];file=d/'artifacts'/version['guide_path']
  assert file.read_text()==version['guide_text'];assert sha(file)==version['sha256']
  guides.append({'revision':version['revision'],'path':file.relative_to(R).as_posix(),'characters':len(file.read_text()),'sha256':sha(file),'save_call_seq':write['call_seq'],'followup_sha256':hashlib.sha256(version['sections']['followup'].encode()).hexdigest()})
  targets.append({'seq':write['call_seq'],'kind':'saved_guide','payload':{'content':file.read_text()}})
 latest=guides[-1] if guides else None
 for event in targets:
  content=event['payload']['content'];seq=event['seq']
  for token in brackets.findall(content):
   if '#'not in token:continue
   if token in checks.CITATION_FORMAT_EXAMPLES:notation.append({'seq':seq,'token':token});continue
   if not cite_regex.fullmatch(token):citation_errors.append({'seq':seq,'token':token,'reason':'malformed'})
  for match in cite_regex.finditer(content):
   doc,page,start,end=match.groups();page,start,end=map(int,(page,start,end));needed=set(range(start,end+1));observed=set();earlier=[]
   if not 1<=start<=end<=pages.get((doc,page),0):citation_errors.append({'seq':seq,'token':match.group(),'reason':'out_of_bounds'})
   for obs in replay['observed']:
    if obs['seq']<seq and obs['document_id']==doc and obs['page']==page:
     observed|=obs['lines']
     if needed&obs['lines']:earlier.append(obs['seq'])
   if not needed<=observed:citation_errors.append({'seq':seq,'token':match.group(),'reason':'unobserved'})
   citation_rows.append({'seq':seq,'kind':event['kind'],'citation':match.group(),'observation_seqs':earlier,'all_lines_observed_before_message':needed<=observed})
 assert [x['payload']for x in replay['updates']]==[x['payload']for x in public if x['kind']=='user_message']
 preserved=bool(guides)and len({x['followup_sha256']for x in guides})==1
 rows.append({'language':lang,'termination':record['termination'],'evaluation_status':evaluation['evaluation_status'],'task_success':evaluation['task_success'],'model_requested':record['model']['requested'],'model_returned':record['model']['returned'],'API_requests':len(request_paths),'API_responses':len(response_paths),'tools':len(provider_calls),'agent_steps':record['metrics']['agent_steps'],'final_characters':len(record['final_answer']),'usage':usage,'usage_coverage':record['metrics']['usage_coverage'],'run_digest':digest_record(record),'strict_dependencies':len(required_input_paths()),'episode_snapshot_current_and_plan_match':True,'public_initial_matches_fresh_runtime':True,'provider_request_response_trace_chain_exact':True,'provider_messages_trace_exact':True,'final_verbatim_in_record_markdown_walkthrough':True,'provider_usage_sum_exact':True,'evaluator_replay_exact':True,'authentic_observation_replay_errors':replay['bad'],'citation_occurrences':len(citation_rows),'unique_citations':len({x['citation']for x in citation_rows}),'citation_errors':citation_errors,'exact_notation_examples_ignored':notation,'citations':citation_rows,'tool_sequence':provider_calls,'public_messages':provider_messages,'actual_saved_guide':latest['path']if latest else None,'guide_characters':latest['characters']if latest else None,'guide_sha256':latest['sha256']if latest else None,'all_saved_guides':guides,'saved_revisions':len(guides),'delivered_user_updates':replay['updates'],'followup_preserved_across_all_drafts':preserved,'actual_file_bytes_and_replay_match':True,'blank_review_matches_exact_digest':True,'human_ratings':0,'new_API_calls':0,'automatic_evaluation':evaluation})
result={'audit_kind':'AI_technical_audit_not_independent_human_review','audited_at_utc':datetime.now(timezone.utc).isoformat(),'pair':P.relative_to(R).as_posix(),'status':'passed','input_integrity':hash_report,'conditions':rows,'new_API_calls':0,'human_ratings':0,'semantic_review':'Pending; no human or model-judge ratings assigned.'}
(P/'technical_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','conditions':[{k:v for k,v in row.items()if k in ('language','termination','evaluation_status','API_requests','tools','final_characters','usage','citation_occurrences','unique_citations','citation_errors')}for row in rows]},ensure_ascii=False))
