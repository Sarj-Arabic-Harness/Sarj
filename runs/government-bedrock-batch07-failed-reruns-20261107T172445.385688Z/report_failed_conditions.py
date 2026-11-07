"""Summarize a fixed failure-selected cohort; never overwrite original grades."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[1];sys.path.insert(0,str(ROOT))
from evaluation.document_inquiry import CITATION,BRACKETED
from domains.government.shared.workspace_checks import FORMAT_EXAMPLES
REL=D.relative_to(ROOT).as_posix()
def read(p):return json.loads(p.read_text())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def citation_details(record, directory, package):
 trace=record['trace'];calls={x['payload']['call_id']:x for x in trace if x['kind']=='tool_call'};writes=[];observed=[]
 for row in trace:
  value=row['payload']
  if row['kind']=='commit' and value['name']=='save_bundle':writes.append({'seq':calls[value['call_id']]['seq'],'version':record['final_state']['versions'][len(writes)]})
  if row['kind']=='tool_result':
   result=value['result']
   if 'error' in result:continue
   windows=[result] if value['name']=='read_document' else result['matches'] if value['name']=='search_documents' else []
   for w in windows:
    if w['lines']:observed.append({'seq':row['seq'],'id':w['document']['document_id'],'page':w['page'],'lines':{x['line'] for x in w['lines']}})
 selected=([writes[0],writes[-1]] if any(x['kind']=='user_message' for x in trace) and len(writes)>1 else writes[-1:]);targets=[]
 for w in selected:
  for f in w['version']['arguments']['texts']:targets.append((w['seq'],f['name'],f['content'],f['name'].endswith('.md')))
 targets.extend((row['seq'],row['kind'],row['payload']['content'],False) for row in trace if row['actor']=='agent' and row['kind'] in {'assistant_message','final'})
 corpus=read(directory/'inputs'/package/'full_sources.json');lengths={(d['document_id'],p['page']):len(p['lines']) for d in corpus['documents'] for p in d['pages']};bad=[]
 if not selected:bad.append({'target':'workspace','reason':'no committed bundle'})
 for before,name,text,required in targets:
  markers=list(CITATION.finditer(text))
  if required and not markers:bad.append({'seq':before,'target':name,'reason':'required markdown has no page/line marker'})
  for token in BRACKETED.findall(text):
   if '#' in token and token not in FORMAT_EXAMPLES and not CITATION.fullmatch(token):bad.append({'seq':before,'target':name,'reason':'malformed page/line syntax','citation':token})
  for marker in markers:
   did,p,a,b=marker.groups()
   if any(len(v)>9 for v in (p,a,b)):bad.append({'seq':before,'target':name,'reason':'oversized address','citation':marker.group()});continue
   p,a,b=int(p),int(a),int(b)
   if not 1<=a<=b<=lengths.get((did,p),0):bad.append({'seq':before,'target':name,'reason':'out-of-bounds address','citation':marker.group()});continue
   seen=set()
   for o in observed:
    if o['seq']<before and o['id']==did and o['page']==p:seen.update(o['lines'])
   if not set(range(a,b+1))<=seen:bad.append({'seq':before,'target':name,'reason':'cited lines not previously observed','citation':marker.group()})
 return bad

P=read(D/'plan.json');cohort=read(D/'report.json')
assert not cohort['stopped_early'],'Partial cohorts need a partial report'
rows=[r for pair in cohort['results'] for r in pair['results']]
expected={(r['task_number'],r['language']):r for r in P['selected_previous_results']}
assert len(rows)==14 and {(r['task_number'],r['language']) for r in rows}==set(expected)
F=ROOT/'runs/government-bedrock-batch07-task70-timeout-20261107T175240.712435Z'
rejected=read(F/'report.json')
assert rejected['stopped_early'] and not list(F.rglob('*.request.json'))
assert rejected['results'][0]['results'][0]['status']=='orchestration_error'
rejected_followup={'path':F.relative_to(ROOT).as_posix(),'task_number':70,'language':'ar','requested_timeout_seconds':360,'maximum_supported_timeout_seconds':180,'status':'rejected_before_API','API_requests':0,'reason':'timeout_seconds must be positive and at most 180','runtime_modified':False}
packages={r['number']:r['path'] for r in P['tasks']};comparisons=[];usage=Counter()
for row in rows:
 old=expected[row['task_number'],row['language']];episode=ROOT/row['path'];prior=ROOT/old['prior_episode']
 assert read(episode/'api_calls/001.request.json')==read(prior/'api_calls/001.request.json'),'Changed initial native API payload'
 actual=read(episode/'manifest.json')['sha256'];assert actual==read(episode.parent/'plan.json')['input_sha256_before_inference']
 assert all(hashlib.sha256((episode/'inputs'/name).read_bytes()).hexdigest()==h for name,h in actual.items())
 ev=read(episode/'evaluation.pending.json');previous=read(ROOT/old['prior_evaluation_ref']);assert previous['known_required_failures']==old['prior_automatic_failures']
 assert ev['task_success'] is None
 record=read(episode/'record.json');row.update(prior_episode=old['prior_episode'],prior_evaluation_ref=old['prior_evaluation_ref'],prior_automatic_failures=old['prior_automatic_failures'],prior_termination=old['prior_termination'],first_API_input_identical=True,responses=len(list((episode/'api_calls').glob('*.response.json'))))
 row['cleared_failures']=sorted(set(old['prior_automatic_failures'] or [])-set(row['automatic_failures'] or [])) if row['automatic_failures'] is not None else []
 row['new_failures']=sorted(set(row['automatic_failures'] or [])-set(old['prior_automatic_failures'] or []))
 row['failure_reasons']={k:v['reason'] for k,v in ev.get('checks',{}).items() if v['passed'] is False}
 row['citation_diagnostics']=citation_details(record,episode,packages[row['task_number']]) if 'citation_references' in (row['automatic_failures'] or []) else []
 row['tool_errors']=dict(Counter(x['payload']['result']['error']['code'] for x in record['trace'] if x['kind']=='tool_result' and 'error' in x['payload']['result']))
 row['delivered_updates']=sum(x['kind']=='user_message' for x in record['trace']);row['termination_details']=[x['payload'] for x in record['trace'] if x['kind']=='termination']
 usage.update(row['usage'].get('observed_bedrock_usage') or row['usage'].get('bedrock_usage') or {})
 comparisons.append({'task':row['task_number'],'language':row['language'],'prior_episode':old['prior_episode'],'rerun_episode':row['path'],'identical_initial_native_API_payload':True,'frozen_manifest_matches_prospective_plan':True})
save(D/'input_comparisons.json',comparisons)
clean=sum(r['termination']=='final' and not r['automatic_failures'] for r in rows)
summary={'kind':'User-requested reruns selected for previous failure; not an unbiased language comparison','frozen_commit':P['source_commit'],'pair_path':REL,'provider':P['provider'],'model':P['model'],'region':P['region'],'episodes':len(rows),'outcomes':dict(Counter(r['termination'] for r in rows)),'now_without_automatic_failures':clean,'still_with_automatic_failures_or_nonfinal':len(rows)-clean,'API_requests':sum(r['requests'] for r in rows),'API_responses':sum(r['responses'] for r in rows),'observed_billing_buckets':dict(usage),'usage_coverage':'Observed returned responses only; any failed request has unknown usage','cost_usd':None,'cost_basis':'No verified tariff or AWS credit accounting','all_initial_API_payloads_identical_to_prior':True,'selected_results':rows,'human_reviews':0,'semantic_successes_claimed':0,'selection_rule':P['selection_rule'],'interpretation':P['interpretation']}
summary.update(distinct_failed_conditions_repeated=14,additional_model_episodes=0,rejected_transport_followup=rejected_followup)
save(ROOT/'docs/government/batch07_failed_reruns.json',summary)
lines=['# Tasks 61–70: requested reruns of failed conditions','',f"One fresh attempt for each of the 14 currently failed task/tool-language conditions. Frozen commit `{P['source_commit']}`; model `{P['model']}` in `{P['region']}`. All initial native API requests exactly match their previous attempts. Sources, requests, tools, events, graders and budgets are unchanged. The earlier typo-affected Task 61 trials are not additional current failures; the corrected contract is used.",'',f"{clean}/14 reruns now have no automatic required-check failures; {14-clean}/14 retain findings or did not finish normally. Terminations: `{summary['outcomes']}`. The six previously clear conditions were not repeated. These are failure-selected repetitions, not an unbiased new success rate or Arabic-versus-English comparison. Original results remain intact, and human semantic reviews remain pending.",'','Software verification before the calls passed 71 tests and 97 subtests. These tests and authored controls do not provide human government-source approval.','','| Task | Tools | Previous findings | Rerun outcome / findings | Full new output | Every API call | Blank review | Previous output |','|---|---|---|---|---|---|---|---|']
for r in rows:
 base='../../'+r['path'];old='../../'+r['prior_episode'];finding=', '.join(r['automatic_failures'] or []) or ('none detected; human pending' if r['termination']=='final' else 'ungraded / incomplete')
 lines.append(f"| {r['task_number']} | {r['language']} | {', '.join(r['prior_automatic_failures'] or [])} | {r['termination']}: {finding} | [Answer/files]({base}/answer_and_artifacts.md) | [Walkthrough]({base}/api_walkthrough.md) | [Template]({base}/review.template.json) | [Previous]({old}/answer_and_artifacts.md) |")
lines+=['','## Findings and interpretation','']
for r in rows:
 if r['termination']=='final' and not r['automatic_failures']:continue
 lines += [f"### Task {r['task_number']} / {r['language']}",'',f"Termination `{r['termination']}`; committed revisions {r['revisions']}; delivered updates {r['delivered_updates']}; tool errors `{r['tool_errors']}`.",'']+[f'- `{k}`: {v}' for k,v in r['failure_reasons'].items()]
 if r['citation_diagnostics']:lines+=['',f"Citation diagnostics: `{dict(Counter(x['reason'] for x in r['citation_diagnostics']))}`. Exact addresses and trace positions are in the structured report. Syntax, address validity, prior observation and semantic support are different questions; a format error alone does not establish a false source claim."]
 if r['new_failures']:lines+=['',f"New automatic findings relative to the prior attempt: `{r['new_failures']}`. They remain retained; the better attempt is not substituted."]
 if r['termination']=='infrastructure_error':lines+=['','This is an ungraded infrastructure failure with retained partial work, not a correctness verdict.']
 if r['termination']=='budget_exhausted':lines+=['','The declared interaction budget ended the episode. Missing-final checks do not establish that the model deliberately made a false statement.']
 lines+=['']
lines+=['## Rejected transport follow-up','',f"After Task 70 Arabic timed out at request 42, one follow-up was declared with a 360-second client timeout. The runner rejected it before any API request because it permits at most 180 seconds. [The plan, zero-call failure and traceback](../../{rejected_followup['path']}/README.md) are retained separately. This is not a fifteenth model episode. No runner limit was changed, and the Task 70 Arabic transport outcome remains unresolved.",'','Settings for all 14 actual repetitions: 32768 output tokens per response, 180-second client timeout, 5-minute prompt cache, one tool call per response; 60 agent steps, 50 tool calls, 1800 seconds and 32000 characters per action. At most two episodes ran concurrently.','',
'## Review and coverage revision','','Inspect the original source packet, actual saved files and every required stage. Authored reference answers are private examples, not model outputs. Copy a blank digest-bound review template before filling it; leave original records and templates unchanged. Do not combine passing attempts into a benchmark accuracy score.','','The separate [69-task capability audit](coverage_matrix.md) distinguishes existing retrieval, correction and local-state demands from missing complete-form, browser, clarification and cross-session-memory capabilities. The [revised next-batch requirements](next_capability_batch.md) specify resources, runtime work and evaluation before further tasks are registered. This audit makes no new task or human-review claim.','',f"Retained API traffic: {summary['API_requests']} requests, {summary['API_responses']} responses. Observed billing buckets: `{dict(usage)}`; no unverified cost or remaining-credit estimate is inferred.",'',f'[Prospective selection](../../{REL}/plan.json) · [Input comparisons](../../{REL}/input_comparisons.json) · [Software log](../../{REL}/validation/regression.log) · [Structured results](batch07_failed_reruns.json) · [Archive hashes](batch07_failed_reruns_archive.json) · [Original batch](batch07_live_pilot.md)']
(ROOT/'docs/government/batch07_failed_reruns.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='selected_results'},indent=2))
