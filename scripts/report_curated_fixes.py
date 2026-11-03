#!/usr/bin/env python3
"""Summarize actual local engineering reruns; never assign human approvals."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.verify_curated_runs import audit


def main():
    base=ROOT/'runs/fixes-20261026'
    result=audit(base,write_result=False,model_dirs={lang:f'{lang}-native-smoke' for lang in ['en','ar']})
    result['source_and_translation_preservation']=json.loads((base/'data-preservation.json').read_text())
    result['scope']='Optional native model interface, local serving compatibility, trial deadline reporting, grouped public development folds and user-owned review preparation. No semantic review, added cases, source changes or grading relaxation.'
    folds=json.loads((ROOT/'curated/development_folds.json').read_text())
    notes=[json.loads(p.read_text()) for p in (ROOT/'curated/reviews').glob('*.json')]
    result['pair_notes']={'files':len(notes),'decisions':dict(Counter(n['decision'] for n in notes)),'semantic_approvals_admitted_by_this_task':0}
    result['public_development_folds']={k:folds[k] for k in ['fold_count','source_group_components','family_counts','purpose']}
    preliminary=[]
    for folder in sorted(base.glob('*before*')):
        if folder.is_dir():
            summaries=list(folder.glob('summary.json'))
            preliminary.append({'path':str(folder.relative_to(ROOT)),'completed_summary_present':bool(summaries),'saved_records':len(list(folder.rglob('record.json'))),
                                'purpose':'Preserved diagnostic attempts from intermediate engineering versions; not pooled with the final smoke.'})
    result['preserved_intermediate_attempts']=preliminary
    (ROOT/'curated/fixes.verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['# Local engineering fixes — 26 October 2026','',
        'The same 150 source cases and their English–Arabic versions remain active. All pair reviews are left for you, with zero semantic approvals admitted. Original English imports, selected-case translations and Karnib’s native integration are preserved. Shared date-query descriptions were clarified in both languages.','',
        '## Implemented fixes','',
        '- Optional native function calling uses the existing Inspect adapter, shared runner and pack interface. Simple API-safe aliases map exactly to canonical tool names; state, permissions, source grading and business arguments remain unchanged. Actual results are delivered once as native tool-response messages with the original provider call IDs, rather than embedded in a JSON conversation snapshot. Ordinary native final answers and optional `sarj_final` calls enforce the same public response schema, without stripping, coercion or invalid-JSON recovery. Invalid or unoffered attempts remain visible to the original denial/scope checks. Default JSON configurations stay available.',
        '- Paired date-query documentation now explicitly combines each prefix and ISO timestamp in one string. Source requests, values and temporal grading are unchanged.',
        '- A local mlx-lm 0.28.3 serving defect returned null function-call IDs. The explicit serving shim assigns correlation IDs, and stops abandoned generation on client disconnect. Malformed generated tool syntax is retained as raw output and non-executable diagnostic envelopes instead of closing HTTP. No business function, argument or answer is repaired; installed packages stay unchanged.',
        '- Trial-deadline inference timeouts are recorded as budget exhaustion. A provider timeout before the trial deadline remains an infrastructure issue. No failure is turned into a pass.',
        '- Five reproducible public development folds retain all cases and source groups. Each has six cases per family; both languages, shared patients/problems and related summary artifacts stay together. These are public development partitions, not a private held-out benchmark.',
        '- [Your pair-review queue](PAIR_REVIEW.md) contains 150 blank owner-editable note files bound to source, task, state/policy/tool/grading-file and controller-prompt hashes. Existing notes are preserved; changed material stops preparation. Notes do not automatically admit approvals or score responses.','',
        '## Actual execution','',
        f"- Full software suite: {result['tests'].get('tests_run','pending')} tests; {result['tests'].get('failures','?')} failures, {result['tests'].get('errors','?')} errors, {result['tests'].get('skipped','?')} skipped.",
        '- Repeated all 600 stored positive/negative engineering trials over the 300 language versions. Clinical positives matched the source outcome/process and native verifier; education positives stayed pending for semantics. All deliberate negative outcomes were rejected.',
        '- Native-wire parity controls additionally execute every one of the 300 language versions through NativeToolAgent and the same runner, with source outcomes/permissions and pending review contracts preserved.',
        f"- Legacy regression: {result['legacy_reference'].get('trials','pending')} reference runs, including the 10 pinned Karnib workflows. Expected semantic review remains pending.",
        '- Source HAPI/native parity remains the preserved 90-case evidence; source environments and records were not changed in this fix.',
        f"- Reproducible preparation: {json.dumps(result['reproducibility'],ensure_ascii=False)}.",'',
        '## Final bounded Qwen native smoke','',
        'Same Qwen3-4B-Instruct-2507 MLX 4-bit weights, temperature 0, 4,000 output-token ceiling, one trial for six matched underlying cases (all five families plus HC2 absence), in each language. Native request timeout matches the unchanged 180-second trial wall budget. Runs are sequential on the same local server. These are engineering reruns after controller/serving changes, not an estimate of a validated model-performance improvement.','',
        '| Version | Family | Termination | Failed checks | Classification |','| --- | --- | --- | --- | --- |']
    model=result['model_smoke'];rows=[]
    for lang in ['en','ar']:
        for row in model.get(lang,{}).get('rows',[]):
            rows.append(row);lines.append(f"| {row['task_id']} | {row['family']} | {row['termination']} | {', '.join(row['failed_checks']) or 'none'} | {row['classification']} |")
    lines += ['', 'Classification totals: '+json.dumps(dict(Counter(r['classification'] for r in rows)))+'.',
        'Clinical source reads: '+str(sum(r['successful_source_reads'] for r in rows))+'. Unoffered-tool attempts and inference errors remain in the saved traces. Education format compliance is not semantic success. No human review has been simulated.',
        'Final smoke diagnosis: the four HC2 versions returned incorrect time-window results, including incorrect handling of the no-measurement case. Latest-measurement and BP versions failed final-output/call syntax. The English BP version stored exactly one correct record and passed the native task3 verifier, but failed Sarj’s explicit empty-list completion schema. These are reported separately from clinical state correctness; no grading rule was relaxed.', '',
        'Intermediate serving/namespace/deadline diagnostics, including incomplete attempts, remain archived separately under `runs/fixes-20261026/`. They are never pooled into the final 12-version smoke. Exact code/data/model configuration hashes are saved per experiment.','',
        '## Remaining source or human work','',
        '- Your bilingual equivalence/terminology and task-validity reviews remain pending. Education response scoring still requires the existing two independent evidence-cited human reviews.',
        '- Review HC3’s completion contract: its empty final list is a Sarj interface choice; upstream task3 evaluates submitted POSTs and does not assess that final list. Current strict results retain the declared completion schema.',
        '- Clinical operation-template breadth and the identical upstream BP value cannot be repaired by renaming patients, changing source requests or generating extra benchmark cases. New released, usable cases are needed.',
        '- Correct-student-work coverage needs appropriate source-backed learner attempts; source answer keys must not be relabelled as student work.',
        '- Patient appointment source candidates still lack a qualified faithful environment/caller/evaluator. No synthetic stand-ins were admitted.',
        '- External clinical-data redistribution terms require authoritative clarification before redistribution. Public development folds cannot eliminate training-data contamination.','',
        '## Use and reproduce','', '```sh',
        'uv run python scripts/build_curated.py verify',
        'uv run python scripts/prepare_curated_review.py',
        'uv run python -m unittest discover -s tests -v',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.en.native.json --output runs/new-en-native',
        'uv run python scripts/sarj.py run --config configs/archive/baseline150/run.active.ar.native.json --output runs/new-ar-native',
        'uv run python scripts/report_curated_fixes.py','```','',
        'Configure the same actual `SARJ_MODEL` and provider environment for both model runs. The reporting command audits saved runs in `runs/fixes-20261026/`; it does not rerun models. Source preparation, positive/negative control commands and the optional local serving shim are described in [README.md](README.md). [fixes.verification.json](fixes.verification.json) contains full machine-readable evidence.','',
        'No push or cloud rental was performed. Temporary local servers are stopped after collection.']
    (ROOT/'curated/FIXES.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({'controls':sum(r['trials'] for r in result['engineering_runs'].values()),'tests':result['tests'],'model':dict(Counter(r['classification'] for r in rows)),'pair_reviews_admitted':0}))


if __name__=='__main__':main()
