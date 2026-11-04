#!/usr/bin/env python3
"""Audit saved shared-harness controls, never execute a second benchmark loop."""
from collections import Counter,defaultdict
import hashlib
import json
from pathlib import Path
import sys
import subprocess
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.build_curated import verify
from scripts.curated_sources import canonical,sha


def load(p):return json.loads(Path(p).read_text())


def audit(base=ROOT/'runs/focused-bilingual-20261025', *, write_result=True, model_dirs=None):
    checked=verify(ROOT);manifest=load(ROOT/'curated/manifest.json')
    families={k:{'source_cases_available':(1035 if k=='ES2' else 117 if k=='ET6' else 30),
                 'selected_underlying':v,'english_runnable':v,'arabic_drafted':v,'arabic_runnable':v,'arabic_human_reviewed':0,
                 'engineering':{}} for k,v in manifest['family_counts'].items()}
    populations={lang:{t['task_id']:t for t in load(ROOT/f'packs/curated/{lang}/tasks.json')} for lang in ('en','ar')}
    runs={}
    for language in ('en','ar'):
        for mode in ('positive','negative'):
            path=base/f'{language}-{mode}';experiment=load(path/'experiment.json');summary=load(path/'summary.json')
            if experiment['config']['execution_purpose']!='engineering_control':raise ValueError('Controls are mislabelled')
            if experiment['config']['agent']['command'][-1]!=mode:raise ValueError('Control mode mismatch')
            rows=[]
            for entry in summary['attempts']:
                folder=path/entry['path'];r=load(folder/'record.json');g=load(folder/'evaluation.json');task=populations[language][r['task_id']]
                if r['task_snapshot']!=task:raise ValueError('Executed task differs from frozen active version: '+r['task_id'])
                for asset in r.get('digests',{}).values():
                    if 'path' in asset and sha((ROOT/asset['path']).read_bytes())!=asset['sha256']:raise ValueError('Executed asset differs from active version: '+asset['path'])
                if r['execution_kind']!='engineering_control' or r['termination'] in ['infrastructure_error','evaluator_error'] or g['status']=='unscored':raise ValueError('Control runtime/grader issue: '+r['task_id'])
                initial=load(ROOT/task['environment']['db_ref'])
                if r['initial_state']!=initial:raise ValueError('Incorrect reset: '+r['task_id'])
                family=task['domain_context']['pilot_family']
                if mode=='positive':
                    if r['termination']!='final' or any(c['status']=='fail' for c in g['checks'].values()):raise ValueError('Positive control failed: '+r['task_id'])
                    if family in ['ES2','ET6']:
                        if g['task_success'] is not None or g['status']!='pending_review':raise ValueError('Protocol control fabricated semantic success')
                    elif g['task_success'] is not True or g['native_medagent_verifier'] is not True:raise ValueError('Clinical positive/native outcome mismatch')
                else:
                    if g['task_success'] is not False:raise ValueError('Negative not rejected: '+r['task_id'])
                    if family in ['HC1','HC2','HC3'] and (g['checks']['C.outcome']['status']!='fail' or g['native_medagent_verifier'] is not False):raise ValueError('Wrong clinical outcome not rejected')
                if family!='HC3' and r['final_state']!=initial:raise ValueError('Forbidden control mutation')
                if initial.get('created') not in [None,[]]:raise ValueError('Write from earlier trial leaked')
                rows.append({'task_id':r['task_id'],'family':family,'termination':r['termination'],'success':g['task_success'],'semantic_status':g['status'],'native_verifier':g.get('native_medagent_verifier'),'initial_state_sha256':sha(canonical(initial))})
            ids=[x['task_id'] for x in rows]
            if len(ids)!=150 or set(ids)!=set(populations[language]) or len(ids)!=len(set(ids)):raise ValueError('Missing/duplicate control population')
            counts=Counter(x['family'] for x in rows)
            if set(counts.values())!={30}:raise ValueError('Control family imbalance')
            for family in families:
                families[family]['engineering'][language+'_'+mode]={'executed':counts[family],'expected_behavior_observed':counts[family],
                    'meaning':'protocol delivery; pedagogical semantics pending' if mode=='positive' and family in ['ES2','ET6'] else 'source-derived outcome and process passed' if mode=='positive' else 'deliberately invalid result rejected'}
            runs[language+'_'+mode]={'experiment_id':experiment['experiment_id'],'path':str(path.relative_to(ROOT)),'execution_kind':'engineering_control','trials':150,'rows':rows}
    source=load(ROOT/'curated/source_parity.json')
    before=load(base/'before-files.json');changed=[];missing=[]
    for ref,expected in before.items():
        p=ROOT/ref
        if not p.exists():missing.append(ref)
        elif sha(p.read_bytes())!=expected:changed.append(ref)
    protected=[ref for ref in before if ref.startswith(('source_bank/','coverage/','integrations/team_engine/'))]
    if missing or any(ref in changed for ref in protected):raise ValueError('Original import or team integration was not preserved')
    tests_path=base/'full-tests.json';tests=load(tests_path) if tests_path.exists() else {'status':'not_yet_run'}
    reproducibility=load(base/'reproducibility.json') if (base/'reproducibility.json').exists() else {'status':'not_yet_run'}
    model={}
    for language in ('en','ar'):
        path=base/(model_dirs or {}).get(language,f'{language}-model-smoke')
        if not (path/'summary.json').exists():continue
        exp=load(path/'experiment.json');summary=load(path/'summary.json');detail=[]
        for entry in summary['attempts']:
            r=load(path/entry['path']/'record.json');g=load(path/entry['path']/'evaluation.json')
            if r['task_snapshot']!=populations[language][r['task_id']]:raise ValueError('Model smoke used a different case version')
            for asset in r.get('digests',{}).values():
                if 'path' in asset and sha((ROOT/asset['path']).read_bytes())!=asset['sha256']:raise ValueError('Model smoke used a different public/state asset: '+asset['path'])
            failures=[k for k,v in g['checks'].items() if v['status']=='fail']
            category=('runtime_or_adapter' if r['termination']=='infrastructure_error' else 'grader' if g['status']=='unscored' else 'trial_budget_or_local_inference_capacity' if r['termination']=='budget_exhausted' else 'model_action_protocol' if r['termination']!='final' else 'model_outcome_or_process' if failures else 'content_review_pending' if g['task_success'] is None else 'deterministic_checks_passed')
            calls=[e for e in r['trace'] if e['type']=='tool_call']
            detail.append({'task_id':r['task_id'],'underlying_case_id':r['task_snapshot']['benchmark_metadata']['underlying_case_id'],'family':g['family'],'termination':r['termination'],'task_success':g['task_success'],'failed_checks':failures,'classification':category,'error':r.get('error'),'native_verifier':g.get('native_medagent_verifier'),
                'tool_error_codes':dict(Counter(e.get('observation',{}).get('error',{}).get('code') for e in calls if e.get('observation',{}).get('error'))),
                'unoffered_tool_names':sorted({e['name'] for e in calls if e.get('observation',{}).get('error',{}).get('code')=='UNKNOWN_TOOL'}),
                'successful_source_reads':sum(e.get('observation',{}).get('ok') is True and e['name'].startswith('GET ') for e in calls),
                'invalid_json_actions':sum(c.get('status')=='invalid_action' for c in r.get('agent',{}).get('inference_calls',[])) if not r.get('agent',{}).get('native_tool_calling') else 0,
                'invalid_native_actions':sum(c.get('status')=='invalid_action' for c in r.get('agent',{}).get('inference_calls',[])) if r.get('agent',{}).get('native_tool_calling') else 0})
        model[language]={'model':exp['config']['agent'],'path':str(path.relative_to(ROOT)),'tested_versions':len(detail),'rows':detail,'classification_counts':dict(Counter(x['classification'] for x in detail))}
    if set(model)=={'en','ar'}:
        left={r['underlying_case_id'] for r in model['en']['rows']};right={r['underlying_case_id'] for r in model['ar']['rows']}
        if left!=right or len(left)!=6:raise ValueError('Model smoke is not the declared matched six-case population')
        if any(set(r['family'] for r in model[lang]['rows'])!=set(families) for lang in model):raise ValueError('Model smoke misses a retained family')
    legacy_path=base/'legacy-reference/summary.json'
    legacy={'status':'not_run'}
    if legacy_path.exists():
        summary=load(legacy_path)
        if summary['trials']!=60 or summary['infrastructure_attempts'] or summary['unscored'] or summary['pending_review']!=60:raise ValueError('Legacy references no longer preserve expected pending semantics')
        legacy={'status':'pass','trials':60,'pending_review':60,'infrastructure_attempts':0,'by_pack':{k:v['trials'] for k,v in summary['by_pack'].items()},'path':str(legacy_path.relative_to(ROOT)), 'meaning':'Reference integration regression only; not model performance or human semantic approval.'}
    result={'schema_version':'sarj-focused-verification-v1','data':checked,'per_family':families,'source_parity':{'status':source['status'],'checked':source['source_cases_checked']},
            'engineering_runs':runs,'tests':tests,'reproducibility':reproducibility,'model_smoke':model or {'status':'not_run','reason':'No hosted credentials configured; local model smoke not yet run.'},
            'model_runtime':load(base/'model-runtime.json') if (base/'model-runtime.json').exists() else None,'legacy_reference':legacy,
            'preservation':{'baseline_files':len(before),'all_original_files_present':not missing,'changed_existing_files':changed,'protected_import_and_team_files_checked':len(protected),'protected_files_unchanged':True,'branch':subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip(),'git_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'push_performed_by_this_task':False},
            'remaining_blockers':['Independent bilingual semantic review: 0 approvals.','Pedagogical task validity and response semantics require two real independent reviewers.','Clinical source/evaluator validity review and separate EHR redistribution terms remain unresolved.','Patient-facing appointment environment/caller/evaluator not qualified; 0 active patient-role cases.','Only one released operation template per clinical family; every HC3 measurement is 118/77 mmHg.','Public development data, no held-out or statistical sufficiency claim.'],
            'notice':'600 engineering trials cover 300 language versions of 150 source cases, not 600 benchmark samples or model-performance trials. QA positive controls test protocol only. Human validation remains pending.'}
    if write_result:(ROOT/'curated/verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return result


def render_report(result, root=ROOT):
    lines=['# Focused bilingual development verification','',
        '150 underlying source cases; 150 English baseline versions and 150 Arabic MSA draft versions. All independent human semantic reviews remain pending. Public development sources are not a held-out evaluation.','',
        '| Task | Source cases available | Selected | EN runnable | AR drafted / runnable / human-reviewed | Positive controls EN / AR | Negative controls EN / AR |',
        '| --- | ---: | ---: | ---: | ---: | --- | --- |']
    for family,row in result['per_family'].items():
        kind='protocol only; semantics pending' if family in ['ES2','ET6'] else 'source outcome + process'
        eng=row['engineering']
        lines.append(f"| {family} | {row['source_cases_available']} | {row['selected_underlying']} | {row['english_runnable']} | {row['arabic_drafted']} / {row['arabic_runnable']} / 0 | {eng['en_positive']['expected_behavior_observed']} / {eng['ar_positive']['expected_behavior_observed']} ({kind}) | {eng['en_negative']['expected_behavior_observed']} / {eng['ar_negative']['expected_behavior_observed']} rejected |")
    lines += ['', 'MathDial availability counts distinct problem IDs (2,262 dialogue rows represent 1,035 problems). TeachArena availability is 117 S1 records. The three clinical families each have 30 released cases, cover 69 patients collectively, and each reuse one operation template; all HC3 supplied measurements are 118/77 mmHg.', '',
        '## Execution evidence','',
        '- 600 labelled engineering trials cover every selected language version once positively and once negatively. These are not model-performance scores or additional samples.',
        '- All 90 clinical source cases passed the pinned native verifier/live HAPI parity check, including 30 POST/read-back/cleanup checks. The snapshot bridge uses actual source records. Sarj additionally checks delivered evidence, patient scope, isolated persistence and duplicate writes.',
        '- Data-bound controls exercise all 300 public projections for private-data exclusion, all 180 clinical versions for patient boundaries, initial-state reset, temporal boundaries, pagination, absent records, duplicate/no/wrong writes and pending human-review contracts.',
        '- Rebuilding from frozen inputs: '+str(result['reproducibility'].get('frozen_files_compared','?'))+' files compared; byte-identical rebuild '+str(result['reproducibility'].get('byte_identical_rebuild'))+'. Full commands and hashes are in verification.json.',
        '- Full software tests: '+str(result['tests'].get('tests_run','not yet run'))+' executed; '+str(result['tests'].get('failures','?'))+' failures, '+str(result['tests'].get('errors','?'))+' errors, '+str(result['tests'].get('skipped','?'))+' skipped.',
        '- Legacy integration regression: '+str(result['legacy_reference'].get('trials','not run'))+' reference trials, including 10 pinned Karnib workflows; expected semantics remain pending. No infrastructure errors.','',
        '## Bounded evaluated-model smoke','']
    model=result['model_smoke']
    if 'en' in model or 'ar' in model:
        lines += ['Local Qwen3-4B-Instruct-2507, MLX 4-bit/group-size 64, through the existing Inspect/Sarj JSON-action adapter. Temperature 0, max 4,000 output tokens, one trial per version. Six underlying cases (first selected case in each family plus a 24-hour no-measurement case), tested in both languages. This small smoke is not a full benchmark comparison. Exact model/weight/config/runtime identities are in [sources/qwen_smoke_model.json](sources/qwen_smoke_model.json) and the saved experiment configs.','',
                  '| Version | Family | Termination | Failed deterministic checks | Classification |',
                  '| --- | --- | --- | --- | --- |']
        for language in ['en','ar']:
            for row in model.get(language,{}).get('rows',[]):
                lines.append(f"| {row['task_id']} | {row['family']} | {row['termination']} | {', '.join(row['failed_checks']) or 'none'} | {row['classification']} |")
        lines += ['', 'Education content remains unscored without two independent evidence-cited human reviews, even when format checks pass. Arabic semantic equivalence is also unreviewed; deterministic failures are observations under a draft translation, not a validated language-effect estimate. No grading rule was relaxed in response to these outputs.']
        details=[row for lang in ['en','ar'] for row in model.get(lang,{}).get('rows',[])]
        clinical=[row for row in details if row['family'].startswith('HC')]
        invented=[row for row in clinical if row['unoffered_tool_names']]
        json_errors=sum(row['invalid_json_actions'] for row in details)
        runtime_errors=sum(row['classification'] in ['runtime_or_adapter','grader'] for row in details)
        pending=sum(row['classification']=='content_review_pending' for row in details)
        lines += ['', f"Observed causes: {len(invented)}/{len(clinical)} clinical versions used unoffered tool names; {sum(row['successful_source_reads'] for row in clinical)} successful clinical source reads. Unoffered names: {json.dumps(sorted({name for row in invented for name in row['unoffered_tool_names']}))}. Invalid JSON actions: {json_errors}; adapter/runtime or grader errors: {runtime_errors}. Education versions awaiting content review: {pending}. Repeated invalid calls, call-ID violations and budget termination are retained in traces. Where patient evidence was never retrieved, clinical reasoning quality was not established.", '',
            'Exact local serving runtime: '+json.dumps(result.get('model_runtime'),ensure_ascii=False)+'.']
    else:lines += [json.dumps(model,ensure_ascii=False)]
    lines += ['', '## Source fidelity, adaptations and limits','',
        '- ES2 retains exact MathDial problem/work/profile and source rationale; Sarj adds first-error preparation and a single bounded-hint response. It does not measure interactive tutoring gains. All selected attempts are erroneous; valid-work coverage remains missing.',
        '- ET6 retains S1 packaged evidence and original payloads. Two human reviewers replace the source automated judge panel. Source keyword lists are not used as language-dependent scores. Two explicitly logged factual grading corrections and one public equation-wording clarification are in [selection_spec.json](selection_spec.json); exclusions are in [selection_changes.json](selection_changes.json).',
        '- HC1/HC2 reuse source Patient/Observation records and native numerical grading. HC2 uses a closed 24-hour interval; all source answers agree despite the native verifier lacking an upper bound. HC3 persists exactly one authorized BP resource, strengthening the source acknowledgement-only POST behavior.',
        '- Original English imports remain intact. Shared patients, problems and related summary artifacts stay grouped across languages and families. No private held-out split is claimed.',
        '- Every case, request, state reference, source payload/hash, tool boundary, outcome and review requirement is in [INSPECTION.md](INSPECTION.md). Commands and interfaces are in [README.md](README.md). Raw source EHRs and compiled private authoring files stay in ignored local paths.', '',
        '## Remaining blockers','']
    lines += ['- '+x for x in result['remaining_blockers']]
    p=result['preservation']
    lines += ['', f"Local preservation: {p['baseline_files']} original files remain present; {p['protected_import_and_team_files_checked']} source-bank/coverage/team integration files are byte-identical. Branch `{p['branch']}`, HEAD `{p['git_head']}`. No push by this task. The existing shared runner and Karnib native bridge remain in place.", '',
              'Machine-readable evidence: [verification.json](verification.json), [source_parity.json](source_parity.json), [clinical_integrity.json](clinical_integrity.json).']
    lines += ['', '## Reproduce verification','', 'From the repository root after installing the locked project dependencies:', '', '```sh',
        'uv run python scripts/build_curated.py verify',
        'uv run python -m unittest discover -s tests -v',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.controls.json --output runs/recheck-en-positive',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.controls.json --output runs/recheck-ar-positive',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.negative-controls.json --output runs/recheck-en-negative',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.negative-controls.json --output runs/recheck-ar-negative',
        'uv run python scripts/sarj.py run --config configs/archive/framework/run.all.json --output runs/recheck-legacy-reference',
        'uv run python scripts/verify_curated_runs.py', '```', '',
        'The final audit reads the saved original run directory `runs/focused-bilingual-20261025/`; call `audit(new_directory)` from the module to audit a new run set with the same four positive/negative directory names. Outputs are intentionally never overwritten by the runner. To repeat the local model smoke, start the exact loopback server command above and run the saved `en-model-smoke.config.json` and `ar-model-smoke.config.json` through `scripts/sarj.py run` with fresh output directories. Stop that server after collection. Source/native live-parity reacquisition commands are in README.md.']
    (Path(root)/'curated/VERIFICATION.md').write_text('\n'.join(lines)+'\n')


if __name__=='__main__':
    result=audit();render_report(result);print(json.dumps({'cases':result['data']['underlying_cases'],'controls':{k:v['trials'] for k,v in result['engineering_runs'].items()},'source_parity':result['source_parity']}))
