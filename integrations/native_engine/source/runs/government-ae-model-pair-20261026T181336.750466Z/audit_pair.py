"""Audit retained API inputs/actions/results. No API calls or semantic ratings."""
from pathlib import Path
import hashlib
import json
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from scripts import run_government_model as runner
from scripts.grade_uae_identity import verify_run_inputs
from evaluation.evaluate import digest_record, evaluate_run
from domains.government.scenarios.ae_identity_service_routing.tools import trusted_database
P=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
plan=read(P/'plan.json'); expected_hashes=plan['input_sha256_before_inference']
for path,digest in expected_hashes.items():
 assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
 assert hashlib.sha256((P/'inputs'/path).read_bytes()).hexdigest()==digest,path
rows={}
for lang in ('ar','en'):
 d=P/lang;r=read(d/'record.json');m=verify_run_inputs(r,d/'manifest.json');s=read(d/'summary.json');ev=read(d/'evaluation.pending.json')
 assert m['sha256']==expected_hashes
 assert read(d/'api_calls/001.request.json')==read(P/f'initial_request_preview_{lang}.json')
 assert digest_record(r)==s['run_digest']
 assert r['initial_state']==trusted_database()
 settings=r['model_run_settings']
 assert (settings['requested_model'],settings['timeout_seconds'],settings['max_output_tokens'],settings['reasoning_effort'])==('gpt-6-astra',45,4096,None)
 requests=sorted((d/'api_calls').glob('*.request.json'));history=read(requests[0])['input']
 tracecalls=[e for e in r['trace'] if e['kind']=='tool_call'];call_index=0;reasoning_tokens=0
 attempts=read(d/'attempts.json')
 assert len(requests)==len(attempts)
 actual_usage={'input_tokens':0,'output_tokens':0,'total_tokens':0}
 for reqfile,attempt in zip(requests,attempts):
  req=read(reqfile)
  assert req['input']==history,reqfile
  assert req['tools']==read(requests[0])['tools'] and req['instructions']==read(requests[0])['instructions']
  assert req['store'] is False and req['parallel_tool_calls'] is False
  respfile=reqfile.with_name(reqfile.name.replace('.request.','.response.'))
  if not respfile.exists():
   assert attempt['status']=='infrastructure_error'
   continue
  resp=read(respfile)
  reasoning_tokens+=resp.get('usage',{}).get('output_tokens_details',{}).get('reasoning_tokens',0)
  for key in actual_usage:actual_usage[key]+=resp.get('usage',{}).get(key,0)
  if attempt['status']!='processed':continue
  assert resp['status']=='completed'
  history+=resp['output']
  for item in resp['output']:
   if item.get('type')!='function_call':continue
   call=tracecalls[call_index];call_index+=1
   assert item['name']==call['payload']['name'] and runner._decode(item['arguments'])==call['payload']['arguments']
   matches=[e for e in r['trace'] if e['kind']=='tool_result' and e['payload']['call_id']==call['payload']['call_id']]
   if matches:
    assert len(matches)==1
    history.append({'type':'function_call_output','call_id':item['call_id'],'output':runner._json(matches[0]['payload']['result'])})
 assert call_index==len(tracecalls)
 assert not any(e['kind']=='user_message' for e in r['trace'])
 automatic={k:c['passed'] for k,c in ev['checks'].items() if c['method']=='deterministic'}
 assert len(automatic)==3
 recomputed=evaluate_run(r)
 assert {k:c['passed'] for k,c in recomputed['checks'].items()}=={k:c['passed'] for k,c in ev['checks'].items()}
 assert ev['task_success'] is None and not ev['review_provenance']['independent_human_review']
 template=read(d/'review.template.json');assert template['reviewer']=='' and all(c['passed'] is None for c in template['checks'].values())
 assert template['run_digest']==digest_record(r)
 if r['final_answer']:(d/'final_answer.md').write_text(r['final_answer']+'\n',encoding='utf-8')
 if r['metrics']['usage_coverage']=='complete':
  assert all(r['metrics'][key]==actual_usage[key] for key in actual_usage)
 rows[lang]={'run_digest':s['run_digest'],'returned_models':r['model']['returned'],'termination':r['termination'],'evaluation_status':ev['evaluation_status'],
  'api_requests':len(requests),'tool_calls':len(tracecalls),'tool_sequence':[e['payload'] for e in tracecalls],
  'source_documents_read':[e['payload']['result']['source_id'] for e in r['trace'] if e['kind']=='tool_result' and e['payload']['name']=='read_source_document' and 'error' not in e['payload']['result']],
  'state_unchanged':r['initial_state']==r['final_state'],'delivered_user_updates':0,'final_characters':len(r['final_answer'] or ''),
  'input_tokens':r['metrics']['input_tokens'],'output_tokens':r['metrics']['output_tokens'],'total_tokens':r['metrics']['total_tokens'],
  'reasoning_tokens':reasoning_tokens,'api_seconds':round(sum(a['elapsed_seconds'] for a in attempts),3),
  'tool_errors':sum(e['kind']=='tool_result' and 'error' in e['payload']['result'] for e in r['trace']),
  'infrastructure_errors':sum(a['status']=='infrastructure_error' for a in attempts),
  'initial_request_matches_preview':True,'history_reconstructed_from_actual_provider_outputs_and_tool_observations':True,
  'all_input_hashes_match_plan_snapshot_and_current':True,'deterministic_checks':automatic,'formal_task_success':None,'independent_human_review':False}
a=read(P/'ar/api_calls/001.request.json');b=read(P/'en/api_calls/001.request.json')
assert {k:v for k,v in a.items() if k!='tools'}=={k:v for k,v in b.items() if k!='tools'}
summary={'task_id':'GOV-GI-AE-001-ar','task_version':'1.0','frozen_commit':plan['frozen_commit'],'pair_path':str(P.relative_to(ROOT)),
 'created_at_utc':plan['created_at_utc'],'created_at_beirut':plan['created_at_beirut'],'requested_model':'gpt-6-astra','episodes_recorded':2,
 'normal_final_episodes':sum(row['termination']=='final' for row in rows.values()),'captured_input_files':len(expected_hashes),
 'matched_initial_request_except_tools':True,'all_technical_audit_assertions_passed':True,'conditions':rows,
 'totals':{key:sum(row[key] for row in rows.values()) if all(row[key] is not None for row in rows.values()) else None for key in ('api_requests','tool_calls','input_tokens','output_tokens','total_tokens')},
 'cost_usd':None,'cost_basis':'pricing_not_verified','formal_human_run_reviews':0,
 'limitations':['One episode per interface; no statistical language-effect or benchmark-accuracy estimate.','Semantic and Quality scores remain pending human review.','AI content inspection is separate from formal evaluation.']}
runner.save(P/'comparison.json',summary);runner.save(P/'summary.json',summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
