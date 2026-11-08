from pathlib import Path
import json,hashlib,collections,re
import sys
OUT=Path(__file__).resolve().parent;R=OUT.parents[1];sys.path.insert(0,str(R));rel=lambda p:p.relative_to(R).as_posix()
def read(p):return json.loads(p.read_text())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
plan=read(OUT/'plan.json');execution=read(OUT/'execution_summary.json');rows=execution['episodes'];comparisons=[]
for row in rows:
 d=R/row['path'];record=read(d/'record.json');ev=read(d/'evaluation.pending.json')
 row['automatic_failures']=[k for k,v in ev.get('checks',{}).items() if v.get('passed') is False]
 row['failure_reasons']={k:ev['checks'][k].get('reason') for k in row['automatic_failures']}
 row['evaluation_status']=ev['evaluation_status']
 row['display_findings']=', '.join(row['automatic_failures']) or ('unscored: '+', '.join(e['category'] for e in row['errors']) if row['errors'] else 'none')
 answer=record.get('final_answer'); (d/'final_answer.md').write_text(answer if isinstance(answer,str) and answer else 'No accepted final answer is present. Inspect the exact API walkthrough and rejected/partial response logs.\n')
 links=['# Actual model answer and artifacts','',f"Termination: `{row['termination']}`. Automatic findings: `{row['automatic_failures']}`. Human review pending.",'','[Literal accepted answer](final_answer.md) · [Exact API calls](api_walkthrough.md) · [Frozen inputs](inputs/) · [Pending evaluation](evaluation.pending.json) · [Blank review](review.template.json)','', 'Saved files below are actual output bytes. No authored reference is presented as a model answer.','']
 for p in sorted((d/'artifacts').rglob('*')):
  if p.is_file():links.append(f'- [{p.relative_to(d).as_posix()}]({p.relative_to(d).as_posix()})')
 if any(e.get('category')=='request_size_limit' for e in row['errors']):
  attempts=read(d/'attempts.json');blocked=[a['number'] for a in attempts if a.get('error',{}).get('category')=='request_size_limit']
  note='Prepared request bodies '+str(blocked)+' were rejected locally before network dispatch by the500000-byte total-request guard. Their messages were not observed by the model. Earlier actual responses and resulting files remain retained; this termination is unscored infrastructure failure.\n'
  (d/'transport_note.md').write_text(note);links+=['','[Local transport-limit explanation](transport_note.md)']
 (d/'answer_and_artifacts.md').write_text('\n'.join(links)+'\n')
for n in range(91,101):
 dirs=[OUT/'initial'/f'task-{n}'/l for l in ['ar','en']]
 if not all((d/'api_calls/001.request.json').is_file() for d in dirs):continue
 a,b=[read(d/'api_calls/001.request.json') for d in dirs]
 def normalized_tools(request):
  from domains.government.shared.conditions import structure
  return structure(request['toolConfig'])
 comparisons.append(dict(task=n,same_initial_user_input=a['messages']==b['messages'],same_system_input=a['system']==b['system'],same_normalized_tools=normalized_tools(a)==normalized_tools(b),same_inference_settings=all(a.get(k)==b.get(k) for k in ['inferenceConfig','additionalModelRequestFields']),same_frozen_input_files=read(dirs[0]/'manifest.json')['sha256']==read(dirs[1]/'manifest.json')['sha256']))
 assert all(v for k,v in comparisons[-1].items() if k!='task'),comparisons[-1]
usage=collections.Counter();unknown=0
for row in rows:
 for p in (R/row['path']/'api_calls').glob('*.response.json'):
  u=read(p).get('usage',{})
  for k in ['inputTokens','outputTokens','cacheReadInputTokens','cacheWriteInputTokens']:
   if isinstance(u.get(k),int):usage[k]+=u[k]
initial=[r for r in rows if not r['followup']];follow=[r for r in rows if r['followup']]
selected=[]
for n in range(91,101):
 for l in ['ar','en']:
  options=[r for r in rows if r['task']==n and r['language']==l]
  if options:selected.append(options[-1])
report=dict(kind='Corrected-interface pilots with bounded form repeats and one baseline repeat for unchanged inference contracts; no human approval or benchmark admission',frozen_commit=plan['source_commit'],pair_path=rel(OUT),provider=plan['provider'],model=plan['model'],region=plan['region'],task_numbers=list(range(91,101)),status='retained_human_review_pending',selection_rule=plan['order'],stopped_early=execution['stopped_early'],initial_episodes=len(initial),followup_episodes=len(follow),initial_outcomes=dict(collections.Counter(r['termination'] for r in initial)),followup_outcomes=dict(collections.Counter(r['termination'] for r in follow)),initial_without_automatic_failures=sum(r['termination']=='final' and not r['automatic_failures'] for r in initial),followup_without_automatic_failures=sum(r['termination']=='final' and not r['automatic_failures'] for r in follow),API_requests=sum(r['requests'] for r in rows),API_responses=sum(r['responses'] for r in rows),observed_provider_token_buckets=dict(usage),cost_usd=None,cost_basis='No verified Sonnet4.6 tariff or credit balance. Observed token buckets only; missing responses may have unknown usage except known local preflight rejections.',human_reviews=0,semantic_successes_claimed=0,authored_conditions_passed=len(read(OUT/'software/summary.json')),input_comparisons=comparisons,selected_results=selected,all_results=rows)
report['API_request_attempts']=report['API_requests']
report['requests_blocked_before_network']=sum(e.get('category')=='request_size_limit' for row in rows for e in row['errors'])
report['local_request_byte_guard']=500000
save(R/'docs/government/batch10_corrected_live_pilot.json',report)
lines=['# Tasks91–100 corrected live development pilots','',f"Frozen commit: `{plan['source_commit']}`. Model: `{plan['model']}` through Bedrock in `{plan['region']}`. Inputs and prospective selection are retained in [the campaign plan](../../{rel(OUT)}/plan.json).",'',f"Initial episodes: **{len(initial)}**; bounded repeats: **{len(follow)}**. Initial final answers: **{sum(r['termination']=='final' for r in initial)}/{len(initial)}**. Initial episodes without automatic findings: **{report['initial_without_automatic_failures']}/{len(initial)}**. Human reviews: **0**; semantic successes claimed: **0**.",'','Every attempt is retained. The latest repeat is linked for convenience, with original and repeated findings reported separately below. Automatic findings identify software-observable deficiencies; a clean automatic result does not establish source fidelity, Arabic quality or legal correctness. Model failure alone does not invalidate a task.','',f"{len(comparisons)} initial AR/EN pairs have identical initial user/system input, normalized native tool schemas, inference settings and frozen file hashes. Only documented tool/error language changes. Each episode has a fresh workspace; Tasks96/100 additionally create genuinely separate native conversations while preserving saved files.",'','## Latest retained result per condition','','| Task | Language | Termination | Automatic findings | Actual answer, artifacts and blank review |','|---|---|---|---|---|']
for row in selected:lines.append(f"| {row['task']} | {row['language']} | {row['termination']} | {row['display_findings']} | [Open](../../{row['path']}/answer_and_artifacts.md) |")
lines+=['','## All attempts','','| Task | Language | Attempt | Termination | Automatic findings | Native log |','|---|---|---|---|---|---|']
for row in sorted(rows,key=lambda r:(r['followup'],r['task'],r['language'])):lines.append(f"| {row['task']} | {row['language']} | {'repeat' if row['followup'] else 'initial'} | {row['termination']} | {row['display_findings']} | [Exact calls](../../{row['path']}/api_walkthrough.md) |")
lines+=['','## Review and reproducibility','','Use the run-specific frozen originals, task/case, private rubric, actual saved artifacts and blank `review.template.json`. The model does not receive private references or future corrections. Full sources carry mechanical page/line addresses throughout; no answer-selected citation list is supplied. Complete PDF layout/Arabic reading order and legal interpretation need human review.','',f"Authored AR/EN controls: **{report['authored_conditions_passed']}**. Native request attempts/response bodies: **{report['API_requests']}/{report['API_responses']}**. Provider token buckets: `{dict(usage)}`. Dollar cost is unreported because no verified tariff is available.",'','The transport caps the entire serialized request at500000bytes, including tool definitions and accumulated history. A local request_size_limit rejection is not a provider inference or model correctness verdict. See the machine-readable preflight count.\n\n[Task design and capability boundaries](batch10.md) · [Machine-readable findings](batch10_corrected_live_pilot.json) · [Review archive checksums](batch10_review_archive.json) · [Task catalog](tasks.md)','']
(R/'docs/government/batch10_corrected_live_pilot.md').write_text('\n'.join(lines))
print(json.dumps({k:report[k] for k in ['initial_episodes','followup_episodes','initial_outcomes','followup_outcomes','initial_without_automatic_failures','followup_without_automatic_failures','API_requests','API_responses']},indent=2))
