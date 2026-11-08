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

previous = read(OUT/'selection.json')
carried = read(OUT/'retained_conditions.json')
primary = [r for r in rows if r['phase'] == 'rerun']
recoveries = [r for r in rows if r['phase'] == 'recovery']
latest = {(r['task'], r['language']): dict(r, carried_forward=True) for r in carried}
selected_latest = {}
for row in rows:
    current = dict(row, frozen_commit=plan['source_commit'], carried_forward=False,
                   effective_automatic_failures=row['automatic_failures'])
    selected_latest[row['task'], row['language']] = current
    latest[row['task'], row['language']] = current
pending = [r for r in previous if (r['task'], r['language']) not in selected_latest]
for row in pending:
    latest[row['task'], row['language']] = dict(row, rerun_pending=True, carried_forward=True)
latest_rows = [latest[key] for key in sorted(latest)]
assert len(latest_rows) == 20
for row in latest_rows:
    row['effective_automatic_failures'] = row.get('effective_automatic_failures', row['automatic_failures'])
    if row['carried_forward'] and not row.get('rerun_pending'):
        row['display_findings'] = ('none after published separate grading correction'
            if row['automatic_failures'] and not row['effective_automatic_failures'] else
            ', '.join(row['effective_automatic_failures']) or 'none')

usage = collections.Counter()
for row in rows:
    for path in (R/row['path']/'api_calls').glob('*.response.json'):
        returned = read(path).get('usage', {})
        for key in ['inputTokens','outputTokens','cacheReadInputTokens','cacheWriteInputTokens']:
            if isinstance(returned.get(key), int): usage[key] += returned[key]

report = {
    'kind': 'User-requested targeted reruns; no human approval or semantic success claim',
    'status': 'incomplete' if pending or execution['stopped_early'] else 'retained_human_review_pending',
    'pair_path': rel(OUT), 'frozen_commit': plan['source_commit'],
    'frozen_commit_scope': 'New reruns only; carried-forward rows retain their own frozen commits and separate grading provenance.',
    'provider': plan['provider'], 'model': plan['model'], 'region': plan['region'],
    'task_numbers': list(range(91,101)), 'selected_conditions_count': len(previous),
    'primary_episodes': len(primary), 'recovery_episodes': len(recoveries),
    'stopped_early': execution['stopped_early'], 'pending_conditions': pending,
    'all_attempt_terminations': dict(collections.Counter(r['termination'] for r in rows)),
    'rerun_latest_terminations': dict(collections.Counter(r['termination'] for r in selected_latest.values())),
    'rerun_latest_without_automatic_failures': sum(r['termination']=='final' and not r['automatic_failures'] for r in selected_latest.values()),
    'all_latest_terminations': dict(collections.Counter(r['termination'] for r in latest_rows)),
    'all_latest_without_automatic_failures': sum(r['termination']=='final' and not r['effective_automatic_failures'] for r in latest_rows),
    'API_request_attempts': sum(r['requests'] for r in rows),
    'API_responses': sum(r['responses'] for r in rows),
    'requests_blocked_before_network': sum(e.get('category')=='request_size_limit' for r in rows for e in r['errors']),
    'identical_initial_native_requests': sum(r['initial_native_request_identical'] for r in rows),
    'observed_provider_token_buckets': dict(usage), 'cost_usd': None,
    'cost_basis': 'No verified tariff or credit balance; returned token buckets only. Missing responses may have unknown usage.',
    'human_reviews': 0, 'semantic_successes_claimed': 0,
    'software_tests_rerun': 0, 'software_failures_outstanding': 0,
    'selection_rule': plan['order'], 'recovery_policy': plan['recovery_policy'],
    'preceding_report_ref': 'docs/government/batch10_live_pilot.md',
    'selected_results': latest_rows, 'all_results': rows,
}
save(R/'docs/government/batch10_failed_reruns.json', report)
lines = [
    '# Tasks 91–100: requested reruns of failed API conditions', '',
    f"**{len(primary)}/{len(previous)} selected conditions rerun**, with **{len(recoveries)} separately recorded transient recoveries**. Latest results among these conditions: `{report['rerun_latest_terminations']}`; **{report['rerun_latest_without_automatic_failures']}/{len(previous)}** have a final answer and no automatic findings. Human and semantic review remain pending.", '',
    f"Model: `{plan['model']}` through Bedrock `{plan['region']}`. Frozen commit for these reruns: `{plan['source_commit']}`. [Prospective plan](../../{rel(OUT)}/plan.json) · [Selection](../../{rel(OUT)}/selection.json) · [Input comparisons](../../{rel(OUT)}/preflight.json) · [Machine-readable results](batch10_failed_reruns.json).", '',
    'Every currently unsuccessful condition was selected after the published grading corrections. Task96 EN and Task98 EN were already automatic-clean and are carried forward without new inference. One fresh primary attempt was scheduled per selected condition; only a transient infrastructure interruption qualifies for one further recovery. Ordinary model findings and budget exhaustion do not trigger additional sampling. Earlier failures and answers are never supplied to the model.', '',
    f"The complete first native request matches the preceding attempt for **{report['identical_initial_native_requests']}/{len(rows)}** episodes, including system/user inputs, tools and inference settings. There are no task, source, tool, runtime or grading changes in this series. The preflight explicitly accounts for previously published Task96 grading and native-radio implementation differences in broader snapshots; Tasks95/96/98/99 do not offer PDF-inspection tools; their retained PDF guides, where present, remain unchanged.", '',
    'All preceding software checks passed:18 case-file regressions,20 paired authored controls, two additional Task96 controls and construction checks. No software-test failure was outstanding, so this request reruns the failed hosted-model conditions. Model failures and infrastructure interruptions are separate from task validity.', '',
    '## Every new attempt', '',
    '| Task / tools / phase | Preceding findings | New findings | Termination | Requests / responses | Actual output and review |',
    '|---|---|---|---|---:|---|',
]
for row in sorted(rows, key=lambda r:(r['task'],r['language'],r['phase']=='recovery')):
    prior = ', '.join(row['previous_automatic_failures']) or 'unscored infrastructure interruption'
    lines.append(f"| {row['task']} / {row['language']} / {row['phase']} | {prior} | {row['display_findings']} | {row['termination']} | {row['requests']} / {row['responses']} | [Open](../../{row['path']}/answer_and_artifacts.md) |")
lines += ['', '## Current review navigation', '',
    f"Including the two carried-forward conditions gives `{report['all_latest_terminations']}` and **{report['all_latest_without_automatic_failures']}/20** conditions without automatic findings. These targeted development counts are not a pooled success estimate or a language-effect result. The latest scheduled attempt is selected regardless of score.", '',
    '| Task | Tools | Findings | Output and blank review |', '|---|---|---|---|']
for row in latest_rows:
    suffix = ' (preceding; not rerun)' if row['carried_forward'] else ''
    if row.get('separate_grading_reevaluation_ref'):
        suffix += f" · [Separate corrected check](../../{row['separate_grading_reevaluation_ref']})"
    lines.append(f"| {row['task']} | {row['language']} | {row['display_findings']} | [Open](../../{row['path']}/answer_and_artifacts.md){suffix} |")
lines += ['', '## Interpretation and preservation', '',
    'Each output page links the literal accepted final answer (or explicitly states that none was accepted), exact native API calls, actual saved files, rendered PDF previews, frozen inputs, pending evaluation and the original blank digest-bound review template. A reference bundle or authored control is never represented as the model answer.', '',
    'A correct citation address does not establish entailment. Source/transcription fidelity, legal scope, Arabic quality, tool-language equivalence and visual form readability require human review. Automatic-clean results do not admit a task or establish semantic success.', '',
    'Task96 EN is carried forward under its published submission-flag placement correction; the original evaluation and separately bound re-evaluation remain in the preceding report. All previous attempts and corrections are preserved in the [construction pilots](batch10_live_pilot.md).', '',
    f"This series contains **{report['API_request_attempts']} request attempts** and **{report['API_responses']} response bodies**; local preflight rejections: **{report['requests_blocked_before_network']}**. Returned token buckets: `{dict(usage)}`. No dollar cost is inferred without a verified tariff; missing responses may have unknown usage.", '',
    'Limits remain90 agent steps,80 tool calls,1800 seconds per episode,40000 characters per assistant message,32768 output tokens per request,180 seconds per request and the500000-byte whole-request guard. Five-minute prompt caching is requested. Automatic transport retries are disabled; any fresh recovery has its own retained plan and episode.', '',
    '[Archive checksums](batch10_failed_reruns_archive.json) · [Task design](batch10.md) · [Human review guide](human_review_guide.md) · [Task catalog](tasks.md)', '',
]
if (OUT/'task99_en_no_bundle_diagnosis.json').exists():
    at = lines.index('## Interpretation and preservation') + 2
    lines[at:at] = [f"Task99 EN saved no bundle. Its `source_file_integrity` check also requires a committed bundle, so that finding does not establish that official source bytes changed. Input hashes and trusted replay passed. The original check and its misleading default reason remain intact; see the [record-bound diagnostic](../../{rel(OUT)}/task99_en_no_bundle_diagnosis.json). Missing first/latest-stage artifacts also cause downstream findings; the check count is not a count of independent errors.", '']
if pending or execution['stopped_early']:
    lines.insert(2, '**Incomplete campaign:** inspect the execution summary and pending-condition list before treating this request as completed.\n')
(R/'docs/government/batch10_failed_reruns.md').write_text('\n'.join(lines))
print(json.dumps({k: report[k] for k in ['primary_episodes','recovery_episodes','all_attempt_terminations','rerun_latest_without_automatic_failures','all_latest_without_automatic_failures','API_request_attempts','API_responses']}, indent=2))
