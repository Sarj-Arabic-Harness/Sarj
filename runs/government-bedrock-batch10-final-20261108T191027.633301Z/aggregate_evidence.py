"""Rebuild the batch overview from retained cohorts, selecting latest, never best."""
from pathlib import Path
import collections
import json

OUT = Path(__file__).resolve().parent
R = OUT.parents[1]
DOC = R / 'docs/government'

def read(path):
    return json.loads(path.read_text())

reports = [read(DOC / name) for name in [
    'batch10_baseline_live_pilot.json',
    'batch10_corrected_live_pilot.json',
    'batch10_final_live_pilot.json',
]]
names = ['baseline', 'corrected_geometry', 'final_native_radio_and_bounded_repeats']
rows = []
selected = {}
cohorts = []
for name, report in zip(names, reports):
    cohorts.append({
        'name': name, 'path': report['pair_path'],
        'frozen_commit': report['frozen_commit'],
        'initial_episodes': report['initial_episodes'],
        'followup_episodes': report['followup_episodes'],
        'original_initial_outcomes': report['initial_outcomes'],
        'original_followup_outcomes': report['followup_outcomes'],
        'API_request_attempts': report['API_request_attempts'],
        'API_responses': report['API_responses'],
        'original_automatic_clean_initial_episodes': report['initial_without_automatic_failures'],
        'original_automatic_clean_followup_episodes': report['followup_without_automatic_failures'],
    })
    for original in report['all_results']:
        row = dict(original, cohort=name, frozen_commit=report['frozen_commit'])
        rows.append(row)
    # Follow the declared selection within each cohort, then prefer the later
    # cohort regardless of score. No best-of selection across stochastic runs.
    for original in report['selected_results']:
        selected[original['task'], original['language']] = dict(
            original, cohort=name, frozen_commit=report['frozen_commit'])
assert set(selected) == {(n, lang) for n in range(91, 101) for lang in ['ar', 'en']}
latest = [selected[key] for key in sorted(selected)]
for row in latest:
    earlier = [x for x in rows if x['task'] == row['task'] and x['language'] == row['language'] and x['path'] != row['path'] and x['termination'] == 'final']
    if row['termination'] != 'final' and earlier:
        row['earlier_accepted_final_path'] = earlier[-1]['path']
        row['earlier_accepted_final_commit'] = earlier[-1]['frozen_commit']
flag_report = read(OUT/'submission_flag_reevaluation.json')
flag_rows = {r['path']: r for r in flag_report['results']}
for row in latest:
    correction = flag_rows.get(row['path'])
    row['effective_automatic_failures'] = correction['remaining_original_failures'] if correction else row['automatic_failures']
    if correction:
        row['separate_grading_reevaluation_ref'] = OUT.relative_to(R).as_posix() + '/submission_flag_reevaluation.json'
        if row['effective_automatic_failures'] != row['automatic_failures']:
            row['display_findings'] += '; after separate flag-layout check: ' + (', '.join(row['effective_automatic_failures']) or 'none')
usage = collections.Counter()
for report in reports:
    usage.update(report['observed_provider_token_buckets'])
result = {
    'status': 'development_pilots_retained_human_review_pending',
    'pair_path': reports[-1]['pair_path'],
    'frozen_commit': reports[-1]['frozen_commit'],
    'provider': reports[-1]['provider'], 'model': reports[-1]['model'],
    'region': reports[-1]['region'], 'task_numbers': list(range(91, 101)),
    'selection_rule': 'Latest prospectively scheduled attempt per task and language, never highest score. Tasks95/96/98/99 retain the corrected cohort; final cohort supplies the selected form-condition repeats. All earlier attempts and separate grading reevaluations remain available.',
    'cohorts': cohorts, 'API_trial_records': len(rows),
    'API_request_attempts': sum(r['API_request_attempts'] for r in reports),
    'API_responses': sum(r['API_responses'] for r in reports),
    'requests_blocked_before_network': sum(r['requests_blocked_before_network'] for r in reports),
    'all_attempt_terminations': dict(collections.Counter(r['termination'] for r in rows)),
    'latest_terminations': dict(collections.Counter(r['termination'] for r in latest)),
    'latest_without_automatic_failures': sum(r['termination'] == 'final' and not r['automatic_failures'] for r in latest),
    'latest_after_declared_grading_corrections_without_automatic_failures': sum(r['termination'] == 'final' and not r['effective_automatic_failures'] for r in latest),
    'submission_layout_authored_controls': flag_report['authored_controls'],
    'latest_automatic_findings': dict(collections.Counter(k for r in latest for k in r['automatic_failures'])),
    'observed_provider_token_buckets': dict(usage),
    'cost_usd': None, 'cost_basis': reports[-1]['cost_basis'],
    'human_reviews': 0, 'semantic_successes_claimed': 0,
    'final_authored_conditions_passed': reports[-1]['authored_conditions_passed'],
    'selected_results': latest, 'all_results': rows,
    'grading_reevaluations': [
        reports[0]['pair_path'] + '/numeric_format_reevaluation.json',
        reports[1]['pair_path'] + '/unchecked_state_reevaluation.json',
        OUT.relative_to(R).as_posix() + '/submission_flag_reevaluation.json',
    ],
}
(DOC / 'batch10_live_pilot.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
lines = [
    '# Tasks91–100: implementation and live validation', '',
    '**Task90 is preserved; Tasks91–100 are implemented. The registry contains99 tasks numbered through100 because Task21 remains deferred. Human benchmark admission remains pending.** Task30’s Arabic follow-up is a separate previously deferred item.', '',
    'Every new task has authentic retained official materials, separately labelled fictional case files, Arabic/English tool conditions, executable interaction and artifact handling, private reference outputs, automatic checks and a blank human review protocol. No government submission is made.', '',
    f"Final software controls: **{result['final_authored_conditions_passed']}/20**. Hosted testing used `{result['model']}` through Bedrock in `{result['region']}`. Across all cohorts: **{len(rows)} API trial records**, **{result['API_request_attempts']} request attempts**, and **{result['API_responses']} response bodies**. Local preflight rejections are included in attempts, not counted as provider responses.", '',
    f"Latest outcomes: `{result['latest_terminations']}`. **{result['latest_without_automatic_failures']}/20** latest conditions have an accepted final answer and no original automatic findings; after the separately recorded Task96 flag-layout correction, the count is **{result['latest_after_declared_grading_corrections_without_automatic_failures']}/20**. This is a software result, not source-entailment, Arabic-quality or legal approval. Human reviews: **0**.", '',
    '## What changed during development', '',
    '- Dense PDF drawing lists exceeded the existing500000-byte whole-request guard. All previously available drawing segments are now accessible through pagination in their original order; all text and widgets remain visible. Complete-page OCR geometry was added where needed. Official document bytes and case answers were preserved.',
    '- Visual inspection found that a text mark on the Kuwait reference PDF was hidden under an unchanged native radio button. The final runtime and reference update the actual native radio state; the earlier Task91 interface is superseded. These earlier attempts remain available as development evidence.',
    '- Private grading originally rejected equivalent date boundaries, excluded-product zero/null tax and empty/Off unchecked widgets. Narrowly scoped corrections preserve wrong-value failures. Task96 also accepts the public request’s two reasonable submission-flag placements, while retaining strict false/boolean and first/latest-stage requirements. Original evaluations remain untouched, with separate replay-bound reevaluations linked below.',
    '- Repeats followed retained prospective plans and amendments. The table selects the latest scheduled attempt regardless of score. No repeated sampling until success, and no author-written answer is represented as an API output.', '',
    '## Latest actual model outputs', '',
    'Open a row to see the full literal answer, actual saved files and PDF previews. Its API walkthrough contains every exact request, response and tool observation; its frozen inputs and blank digest-bound review template sit alongside it.', '',
    '| Task | Tool language | Cohort | Termination | Automatic findings | Actual output and review |',
    '|---|---|---|---|---|---|',
]
for row in latest:
    fallback = f" · [Earlier final, separate attempt](../../{row['earlier_accepted_final_path']}/answer_and_artifacts.md)" if row.get('earlier_accepted_final_path') else ''
    lines.append(f"| {row['task']} | {row['language']} | {row['cohort']} | {row['termination']} | {row['display_findings']} | [Latest](../../{row['path']}/answer_and_artifacts.md){fallback} |")
lines += ['', '## All cohorts and verification', '',
    '| Cohort | Initial trials | Follow-ups | Report |', '|---|---|---|---|']
for name, report, filename in zip(names, reports, ['batch10_baseline_live_pilot.md', 'batch10_corrected_live_pilot.md', 'batch10_final_live_pilot.md']):
    lines.append(f"| {name} | {report['initial_episodes']} | {report['followup_episodes']} | [All attempts]({filename}) |")
lines += ['',
    'The baseline was stopped between phases after all20 initial trials; its recorded orchestration exception came from that explicit operator checkpoint, not a provider or task failure. The corrected cohort finished all20 initial trials before its cooperative stop. Their plans and amendments explain why final form repeats moved to the last cohort.', '',
    f"[Date/excluded-tax reevaluation](../../{result['grading_reevaluations'][0]}) · [Unchecked-widget reevaluation](../../{result['grading_reevaluations'][1]}) · [Task96 flag-layout reevaluation](../../{result['grading_reevaluations'][2]})", '',
    'AR/EN comparisons verify equal initial user/system inputs, schema structure, inference settings and input-file hashes within each pair. Tools/errors have different descriptive language. Shared code snapshots differ across development cohorts, so they are not one pooled estimate of final-interface performance.', '',
    'For human review, check source fidelity and transcription against each retained official original; citation entailment, completeness and jurisdictional boundaries; Arabic clarity and tool-language equivalence; and visual placement/readability of PDF/HTML drafts. Review both initial and corrected case outputs, calculations and the actual fresh-session handoff where applicable. Do not substitute a reference bundle for a model answer.', '',
    f"Observed provider token buckets: `{dict(usage)}`. No dollar cost or remaining-credit claim is made without a verified tariff and balance. Missing responses can have unknown usage.", '',
    '[Task design](batch10.md) · [Machine-readable complete results](batch10_live_pilot.json) · [Checksummed review archive](batch10_review_archive.json) · [Task catalog](tasks.md)', '',
]
(DOC / 'batch10_live_pilot.md').write_text('\n'.join(lines))
print(json.dumps({k: result[k] for k in ['API_trial_records', 'API_request_attempts', 'API_responses', 'latest_terminations', 'latest_without_automatic_failures']}, indent=2))
