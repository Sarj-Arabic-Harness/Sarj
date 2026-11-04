#!/usr/bin/env python3
"""Private bilingual inspection and new unfilled pair notes; no approvals."""
from html import escape
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from scripts.build_expanded100 import DATA,CACHE,COMPILED,load,sha,canonical,write,verify
from scripts.render_curated_review import CSS,public_pairs,pair_table


def main():
    verify();index=load(DATA/'index.json');tasks={l:{t['benchmark_metadata']['underlying_case_id']:t for t in load(COMPILED/('tasks.'+l+'.json'))} for l in ['en','ar']}
    baseline={r['underlying_case_id'] for r in load(ROOT/'curated/index.json')}
    out=CACHE/'inspection';out.mkdir(exist_ok=True)
    selected={r['underlying_case_id'] for r in index}
    for note in (out/'reviews').glob('*.json'):
        if note.stem not in selected:
            archived=out/'reviews-excluded'/note.name;archived.parent.mkdir(exist_ok=True)
            if archived.exists() and archived.read_bytes()!=note.read_bytes():raise ValueError('Excluded review-note archive collision')
            note.replace(archived)
    html=['<!doctype html><html><head><meta charset="utf-8"><title>Sarj 100 cases per family</title><style>'+CSS+'</style></head><body>',
      '<header class="intro"><h1>100 cases per family — 500 English–Arabic pairs</h1><p>Private authoring copy. Human equivalence and task-validity reviews remain pending. Original 150 cases are unchanged. Clinical additions are explicitly labelled source-record adaptations.</p><details class="toc"><summary>Choose a case</summary><nav>']
    html+=['<a href="#'+escape(r['underlying_case_id'])+'">'+escape(r['underlying_case_id'])+'</a>' for r in index]
    html+=['</nav></details></header><main>'];md=['# Expanded source-backed bilingual inspection','', '500 underlying cases / 1000 language versions. Zero new human approvals. Private source answers follow; do not supply this document to an evaluated model.','']
    new_forms=0
    for item in index:
        cid=item['underlying_case_id'];en,ar=tasks['en'][cid],tasks['ar'][cid]
        fields=public_pairs(en['agent_input'],ar['agent_input'])
        fields += [('Public policy', (ROOT/en['environment']['policy_ref']).read_text(),(ROOT/ar['environment']['policy_ref']).read_text()),
                   ('Tools and descriptions',json.dumps(load(ROOT/en['environment']['tools_ref']),ensure_ascii=False,indent=2),
                    json.dumps(load(ROOT/ar['environment']['tools_ref']),ensure_ascii=False,indent=2))]
        label='Unchanged baseline' if cid in baseline else 'New source-backed case'
        html+=['<article class="case" id="'+escape(cid)+'"><h2>'+escape(cid)+'</h2><p>'+escape(label)+' · '+escape(item['source'])+'</p>',pair_table(fields)]
        md+=['## '+cid,'',label+'; source='+item['source'],'']
        for key,left,right in fields:md+=['### '+key+' — English','',left,'','### '+key+' — العربية','',right,'']
        state=load(ROOT/en['environment']['db_ref'])
        evidence={'source_record_id':item['source_record_id'],'source_material':en['evaluation']['source_material'],
                  'adaptation':en['benchmark_metadata']['adaptation'],'groups':item['split_group_ids'],
                  'protocol_and_budgets':en['protocol'],'clock':en['environment'].get('clock'),
                  'state_summary':{'authorization':state.get('authorization'),'source_observations':len(state.get('observations',{}))},
                  'initial_state_ref':en['environment']['db_ref'],'correct_outcome':en['evaluation']['correct_outcome'],
                  'checks_en':en['evaluation']['checks'],'checks_ar':ar['evaluation']['checks'],
                  'translation_status':ar['benchmark_metadata']['translation_status'],'human_review':'pending'}
        html+=['<details><summary>Private source evidence, transformations and grading</summary><pre>'+escape(json.dumps(evidence,ensure_ascii=False,indent=2))+'</pre><p><a href="'+escape(str(ROOT/en['environment']['db_ref']))+'">Open the exact private initial-state JSON</a></p></details>']
        md+=['### Source, outcome and grading','','```json',json.dumps(evidence,ensure_ascii=False,indent=2),'```','']
        if cid in baseline:notes=ROOT/'curated/reviews'/(cid+'.json')
        else:
            notes=out/'reviews'/(cid+'.json')
            if not notes.exists():
                write(notes,{'schema_version':'sarj-expanded-pair-review-v1','underlying_case_id':cid,
                   'english_public_sha256':sha(canonical(en['agent_input'])),'arabic_public_sha256':sha(canonical(ar['agent_input'])),
                   'decision':'pending','human_reviews':[],'meaning_and_terminology_notes':'','values_math_units_timestamps_notes':'',
                   'policy_tools_permissions_equivalence_notes':'','grading_criteria_notes':''})
            new_forms+=1
        html+=['<p>Human review: pending. <a href="'+escape(str(notes))+'">Existing or new unfilled notes</a></p></article>']
    html+=['</main></body></html>']
    (out/'INSPECTION.html').write_text(''.join(html)+'\n');(out/'INSPECTION.md').write_text('\n'.join(md)+'\n')
    print(json.dumps({'pairs':len(index),'new_unfilled_forms':new_forms,'human_approvals':0,'inspection':str(out/'INSPECTION.html')}))


if __name__=='__main__':main()
