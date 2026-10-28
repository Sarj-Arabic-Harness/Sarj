#!/usr/bin/env python3
"""Generate the complete local inspection view from frozen paired case data."""
from pathlib import Path
import json
import hashlib
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.build_curated import verify


def context_text(value):
    try: decoded=json.loads(value)
    except (ValueError,TypeError): return value
    if not isinstance(decoded,dict): return value
    return '\n\n'.join('#### '+key+'\n\n'+(item if isinstance(item,str) else json.dumps(item,ensure_ascii=False,indent=2)) for key,item in decoded.items())


def generate(root=ROOT):
    root=Path(root); verify(root)
    read=lambda ref:json.loads((root/ref).read_text())
    manifest=read('curated/manifest.json')
    tasks={lang:{t['benchmark_metadata']['underlying_case_id']:t for t in read(f'packs/curated/{lang}/tasks.json')} for lang in ('en','ar')}
    lines=['# Sarj focused bilingual development draft — complete case inspection','',
           '150 underlying source cases; 150 English baselines and 150 aligned MSA Arabic drafts. No human semantic approvals. This is public development material, not a private held-out benchmark. This document contains private evaluation evidence and must not be supplied to an evaluated model.','',
           '## How to inspect','',
           'Every numbered entry below identifies the exact source record, original payload, both public requests, private state and correct outcome. Full original English payloads are in the linked case JSON. Hashes, source revisions, terms, origin and transformations are retained there and locked in [manifest.json](manifest.json).','',
           'A case JSON is an authoring artifact, not the model prompt. The shared runner exposes only agent_input, public policy, offered tools, public protocol, conversation and clock. It withholds evaluation, source gold answers, private initial state and file paths. No caller/student simulator is used in these five families.','',
           '## Shared execution and review contracts','',
           '- Education: one final response; zero tools, zero user turns, 180 seconds. ES2 returns diagnosis and hint strings; ET6 returns prose. Semantic content and communication require two independent evidence-cited human reviews under the existing Sarj contract. Pending criteria are never converted to success.','- Clinical: at most 8 agent steps, 7 tool calls, zero user turns, 180 seconds. HC1/HC2 return one numeric element; HC3 uses Sarj’s explicit empty-list completion schema; the source task3 verifier grades the POST payload separately. EN and AR use identical state, scope, tool names, parameter schemas, clock, budgets and outcome.','- HC1/HC2 permit only the named patient and GLU reads. HC1 needs the latest observation actually delivered; HC2 needs every contributing observation delivered, or a complete window-covering absence query. HC2 accepts numeric error strictly below 0.1 mg/dL.','- HC3 permits exactly one actual authorized BP insertion and preserves every source record. Wrong/missing/duplicate writes and other-patient attempts fail. The pinned source verifier is also reported separately.','- Source MedAgentBench deliberately acknowledges POST without persistence. Sarj uses a documented isolated snapshot bridge with real source records and stronger persistence, evidence and scope checks. Date windows are closed at the source clock. Actual source parity checks passed all 90 cases; this is a declared adaptation, not an unchanged leaderboard score.','- Arabic requests, controller instructions, policies, tool descriptions and grading prose are drafted. FHIR resource bodies are original coded source payloads. Codes, JSON keys, IDs, timestamps, units and mathematical expressions remain literal. Human bilingual/pedagogical/clinical review is still required.','',
           'Policies/tools: [English](../packs/curated/en/manifest.json), [Arabic](../packs/curated/ar/manifest.json). Schema: [case.schema.json](case.schema.json). Glossary: [terminology.json](terminology.json). Groups: [group_registry.json](group_registry.json). Candidate exclusions: [patient_candidate_audit.json](patient_candidate_audit.json), [selection_spec.json](selection_spec.json).','',
           '## Coverage and limits','',
           f"Source availability: {json.dumps(manifest['source_availability'],ensure_ascii=False)}.",'',
           'All selected MathDial attempts contain errors; valid-work false positives are not measured. Seven audited ambiguous/defective candidates are quarantined. TeachArena S1 evidence is packaged in its prompt; S2 Canvas-write policy is excluded. Source semantic assertions are preserved; English keyword lists are not imposed on Arabic.','',
           manifest['clinical_template_notice'],'',
           'Patient appointment coverage: 59 imported source scenarios; 21 voice/timing-specific titles excluded before text adaptation, 38 text candidates remain unqualified, zero active. A working controlled caller, stateful environment and faithful evaluator have not been established. Legacy synthetic appointments do not fill this gap.','',
           'Clinical origin: deidentified, time-jittered STARR records with synthesized demographics. Repository code/tasks are MIT; a separate blanket patient-data redistribution grant is not established. Raw records and this complete authoring document remain private local files. MathDial license metadata discrepancy is retained; the pinned GitHub declaration is CC-BY-SA-4.0. TeachArena is CC-BY-4.0.','']
    for number,item in enumerate(read('curated/index.json'),1):
        cid=item['underlying_case_id'];case=read(item['case_ref']);en=tasks['en'][cid];ar=tasks['ar'][cid];source=case['source'];state=read(case['private_state_ref'])
        lines.extend([f'## {number}. {cid} — {case["family"]}','',f'Case: [{cid}](cases/{cid}.json). Source: [{source["name"]}]({source["url"]}); native record `{source["record_id"]}`, zero-based row {source["record_index"]}; revision `{source["revision"]}`.',f'Original payload SHA256: `{source["record_sha256"]}`. Source artifact SHA256: `{source["artifact_sha256"]}`.',f'Origin: {source["origin"]}',f'Terms: {source["terms"]}',f'Groups: {", ".join(case["split_group_ids"])}; both languages inherit all groups.',f'Adaptation: {" ".join(case["adaptations"])}','', '### English public request','',en['agent_input']['user_request'],'',context_text(en['agent_input']['context']),'','### Arabic public request (draft)','',ar['agent_input']['user_request'],'',context_text(ar['agent_input']['context']),'','### Private state, outcome and grading','',f'Initial state: `../{case["private_state_ref"]}`. '+(f'Actual source patient `{state["authorization"]["patient"]}`; {len(state["observations"])} original observations; created=[]; write_bp={state["authorization"]["write_bp"]}.' if state else 'Empty business state; all learner evidence is public in the request.'),f'Initial-state SHA256: `{hashlib.sha256((root/case["private_state_ref"]).read_bytes()).hexdigest()}`.',f'Tools: {json.dumps(en["environment"]["allowed_tools"])}. EN definitions: `../{en["environment"]["tools_ref"]}`; AR: `../{ar["environment"]["tools_ref"]}`.','Correct outcome / evidence (private):','', '```json',json.dumps(case['correct_outcome'],ensure_ascii=False,indent=2),'```',''])
        for left,right in zip(en['evaluation']['checks'],ar['evaluation']['checks']):
            lines.append(f'- `{left["id"]}` ({left["method"]}, required={left["required"]}): {left["rule"]} / {right["rule"]}')
        lines.extend(['','Translation status: '+ar['benchmark_metadata']['translation_status']+'. Semantic review: **pending**, human approvals: **0**. Original English and every transformation are retained; automated value/signature checks do not certify meaning.',''])
    path=root/'curated/INSPECTION.md';path.write_text('\n'.join(lines)+'\n');return {'cases':len(tasks['en']),'path':str(path)}

if __name__=='__main__':print(json.dumps(generate()))
