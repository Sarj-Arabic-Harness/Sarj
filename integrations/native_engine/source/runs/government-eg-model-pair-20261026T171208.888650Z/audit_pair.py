"""Read-only audit of retained actual API episodes; no model calls or ratings."""
from pathlib import Path
import hashlib
import json
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from scripts import run_government_model as runner
from scripts.grade_attestation import verify_run_inputs
from evaluation.evaluate import digest_record
P=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text())
plan=read(P/'plan.json'); expected_hashes=plan['input_sha256_before_inference']
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in expected_hashes.items())
rows={}
for lang in ('ar','en'):
 d=P/lang;r=read(d/'record.json');m=verify_run_inputs(r,d/'manifest.json');s=read(d/'summary.json');ev=read(d/'evaluation.pending.json')
 assert m['sha256']==expected_hashes
 assert read(d/'api_calls/001.request.json')==read(P/f'initial_request_preview_{lang}.json')
 assert digest_record(r)==s['run_digest']
 assert r['initial_state']=={'guide':{'revision':0,'versions':[]}}
 settings=r['model_run_settings']
 assert (settings['requested_model'],settings['timeout_seconds'],settings['max_output_tokens'],settings['reasoning_effort'])==('gpt-6-astra',45,4096,None)
 requests=sorted((d/'api_calls').glob('*.request.json'));history=read(requests[0])['input']
 tracecalls=[e for e in r['trace'] if e['kind']=='tool_call'];call_index=0;reasoning_tokens=0
 for reqfile in requests:
  req=read(reqfile);resp=read(reqfile.with_name(reqfile.name.replace('.request.','.response.')))
  assert req['input']==history,reqfile
  assert req['tools']==read(requests[0])['tools'] and req['instructions']==read(requests[0])['instructions']
  assert resp['status']=='completed' and resp['model']=='gpt-6-astra'
  reasoning_tokens+=resp.get('usage',{}).get('output_tokens_details',{}).get('reasoning_tokens',0)
  history+=resp['output']
  for item in resp['output']:
   if item.get('type')!='function_call':continue
   call=tracecalls[call_index];call_index+=1
   assert item['name']==call['payload']['name'] and runner._decode(item['arguments'])==call['payload']['arguments']
   result=next(e for e in r['trace'] if e['kind']=='tool_result' and e['payload']['call_id']==call['payload']['call_id'])
   history.append({'type':'function_call_output','call_id':item['call_id'],'output':runner._json(result['payload']['result'])})
   boundary=tracecalls[call_index]['seq'] if call_index<len(tracecalls) else len(r['trace'])
   for e in r['trace']:
    if result['seq']<e['seq']<boundary and e['kind']=='user_message' and e['visibility']=='agent':
     history.append({'role':'user','content':e['payload']['content']})
 assert call_index==len(tracecalls)
 versions=r['final_state']['guide']['versions'];assert len(versions)==2
 birth=[v['sections']['birth_certificate'] for v in versions];assert birth[0]==birth[1]
 update=r['task']['events'][0]['effect']['message']
 updates=[e for e in r['trace'] if e['kind']=='user_message'];assert len(updates)==1
 assert updates[0]['payload']['content']==update
 initial_request=read(requests[0]);assert update not in json.dumps(initial_request,ensure_ascii=False)
 delivered_requests=[i+1 for i,f in enumerate(requests) if any(x.get('role')=='user' and x.get('content')==update for x in read(f)['input'])]
 first_update_request=read(requests[delivered_requests[0]-1]);assert first_update_request['input'][-1]=={'role':'user','content':update}
 before=first_update_request['input'][-2];assert before['type']=='function_call_output' and json.loads(before['output'])['revision']==1
 deterministic={k:c['passed'] for k,c in ev['checks'].items() if c['method']=='deterministic'}
 assert len(deterministic)==6 and all(deterministic.values())
 assert ev['evaluation_status']=='pending_review' and ev['task_success'] is None
 template=read(d/'review.template.json');assert template['reviewer']=='' and all(c['passed'] is None for c in template['checks'].values())
 (d/'final_answer.md').write_text(r['final_answer']+'\n')
 attempts=read(d/'attempts.json')
 rows[lang]={'run_digest':s['run_digest'],'returned_models':r['model']['returned'],'termination':r['termination'],'api_requests':len(requests),'tool_calls':len(tracecalls),'tool_sequence':[e['payload']['name'] for e in tracecalls],
  'saved_revisions':len(versions),'delivered_user_updates':len(updates),'update_first_in_api_request':delivered_requests[0],
  'birth_section_sha256':hashlib.sha256(birth[0].encode()).hexdigest(),'birth_section_preserved':True,
  'input_tokens':r['metrics']['input_tokens'],'output_tokens':r['metrics']['output_tokens'],'total_tokens':r['metrics']['total_tokens'],
  'reasoning_tokens':reasoning_tokens,'api_seconds':round(sum(a['elapsed_seconds'] for a in attempts),3),
  'tool_errors':sum(e['kind']=='tool_result' and 'error' in e['payload']['result'] for e in r['trace']),
  'infrastructure_errors':sum(a['status']=='infrastructure_error' for a in attempts),
  'initial_request_matches_preview':True,'history_reconstructed_from_actual_provider_outputs_and_tool_observations':True,
  'all_input_hashes_match_plan_snapshot_and_current':True,'deterministic_checks':deterministic,'formal_task_success':None,'independent_human_review':False}
a=read(P/'ar/api_calls/001.request.json');b=read(P/'en/api_calls/001.request.json')
assert {k:v for k,v in a.items() if k!='tools'}=={k:v for k,v in b.items() if k!='tools'}
summary={'task_id':'GOV-TA-EG-001-ar','task_version':'1.0','frozen_commit':plan['frozen_commit'],'pair_path':str(P.relative_to(ROOT)),
 'created_at_beirut':plan['created_at_beirut'],'requested_model':'gpt-6-astra','episodes_completed':2,'captured_input_files':len(expected_hashes),
 'matched_initial_request_except_tools':True,'all_technical_audit_assertions_passed':True,'conditions':rows,
 'totals':{key:sum(row[key] for row in rows.values()) for key in ('api_requests','tool_calls','input_tokens','output_tokens','total_tokens')},
 'cost_usd':None,'cost_basis':'pricing_not_verified','formal_human_run_reviews':0,'limitations':['One episode per interface; no statistical language-effect or benchmark-accuracy estimate.','Semantic and Quality scores remain pending human review.','No ordinary tool error occurred; live recovery/error-localization was not exercised.','AI content inspection is separate from formal evaluation.']}
runner.save(P/'comparison.json',summary)
runner.save(P/'summary.json',summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
