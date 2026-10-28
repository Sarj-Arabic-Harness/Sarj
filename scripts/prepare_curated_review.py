#!/usr/bin/env python3
"""Prepare public development folds and owner-editable, hash-bound pair notes.

No semantic review is performed, no approval is admitted, and no case is added.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))


def digest(value):return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def read(path):return json.loads(Path(path).read_text())
def write(path,value):Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def folds(index, number=5):
    families=sorted({r['family'] for r in index});totals=Counter(r['family'] for r in index)
    if any(n%number for n in totals.values()):raise ValueError('Exact grouped public folds require divisible family totals')
    target=[totals[f]//number for f in families]
    parents={}
    def find(group):
        parents.setdefault(group,group)
        if parents[group]!=group:parents[group]=find(parents[group])
        return parents[group]
    for row in index:
        groups=row['split_group_ids']
        if not groups:raise ValueError('Source grouping is required')
        root=find(groups[0])
        for group in groups[1:]:parents[find(group)]=root
    grouped={}
    for row in index:grouped.setdefault(find(row['split_group_ids'][0]),[]).append(row)
    components=[]
    for rows in grouped.values():
        counts=Counter(r['family'] for r in rows)
        vector=tuple(counts[f] for f in families)
        if any(x>y for x,y in zip(vector,target)):raise ValueError('A source group exceeds the fold capacity; never split it')
        components.append((sorted(r['underlying_case_id'] for r in rows),vector))
    components.sort(key=lambda c:(-len(c[0]),digest(['sarj-public-dev-folds-v1',c[0]])))
    counts=[[0]*len(families) for _ in range(number)];assignment={};failed=set();nodes=0
    def place(i):
        nonlocal nodes
        nodes+=1
        if nodes>200000:raise ValueError('Fold search bound reached; do not split groups or drop cases')
        if i==len(components):return True
        state=(i,tuple(sorted(tuple(c) for c in counts)))
        if state in failed:return False
        ids,vector=components[i];seen=set()
        for fold in sorted(range(number),key=lambda k:(sum(counts[k]),tuple(counts[k]),k)):
            shape=tuple(counts[fold])
            if shape in seen:continue
            seen.add(shape)
            if any(x+y>z for x,y,z in zip(counts[fold],vector,target)):continue
            counts[fold]=[x+y for x,y in zip(counts[fold],vector)]
            for cid in ids:assignment[cid]=fold
            if place(i+1):return True
            counts[fold]=list(shape)
            for cid in ids:assignment.pop(cid)
        failed.add(state);return False
    if not place(0):raise ValueError('No exact allocation exists without breaking source groups')
    return {'schema_version':'sarj-public-development-folds-v1','purpose':'Reproducible grouped public development analysis only. Not a private held-out set, contamination guarantee or statistical sufficiency claim.',
            'algorithm':'Deterministic bounded assignment of complete source-group components; five folds, six cases per family in this population. No sampling, added cases or performance-based selection.',
            'fold_count':number,'source_group_components':len(components),'search_nodes':nodes,'assignments':dict(sorted(assignment.items())),
            'family_counts':{str(i):dict(zip(families,c)) for i,c in enumerate(counts)}}


def build_folds(root=ROOT):
    root=Path(root);index=read(root/'curated/index.json');result=folds(index)
    result['input_index_sha256']=digest(index)
    result['paired_task_sha256']={lang:hashlib.sha256((root/f'packs/curated/{lang}/tasks.json').read_bytes()).hexdigest() for lang in ['en','ar']}
    write(root/'curated/development_folds.json',result)
    return result


def prepare(root=ROOT):
    root=Path(root);index=read(root/'curated/index.json');tasks={lang:{t['benchmark_metadata']['underlying_case_id']:t for t in read(root/f'packs/curated/{lang}/tasks.json')} for lang in ['en','ar']}
    folder=root/'curated/reviews';folder.mkdir(exist_ok=True)
    created=0
    from runtime.adapters import SYSTEM_PROMPT
    from runtime.controller_locales import ARABIC_SYSTEM_PROMPT
    from runtime.native_tools import PROMPTS
    controller_hashes={name:hashlib.sha256(text.encode()).hexdigest() for name,text in {'json_en':SYSTEM_PROMPT,'json_ar':ARABIC_SYSTEM_PROMPT,'native_en':PROMPTS['en'],'native_ar':PROMPTS['ar']}.items()}
    def assets(task):
        found={}
        def visit(node):
            if isinstance(node,dict):
                for key,value in node.items():
                    if key.endswith('_ref') and isinstance(value,str):
                        p=(root/value).resolve()
                        if p.is_relative_to(root.resolve()) and p.is_file():found[value]=hashlib.sha256(p.read_bytes()).hexdigest()
                    visit(value)
            elif isinstance(node,list):
                for item in node:visit(item)
        visit(task);return dict(sorted(found.items()))
    for row in index:
        cid=row['underlying_case_id'];bindings={'underlying_case_id':cid,'source_record_sha256':read(root/row['case_ref'])['source']['record_sha256'],
                    'english_task_sha256':digest(tasks['en'][cid]),'arabic_task_sha256':digest(tasks['ar'][cid]),
                    'review_assets_sha256':{lang:assets(tasks[lang][cid]) for lang in ['en','ar']},'controller_prompts_sha256':controller_hashes}
        path=folder/(cid+'.json')
        if path.exists():
            if read(path).get('bindings')!=bindings:raise ValueError('Your existing notes refer to a different pair; preserved without overwrite: '+cid)
        else:
            write(path,{'schema_version':'sarj-owner-pair-notes-v1','bindings':bindings,'case_ref':row['case_ref'],
                        'decision':'pending','reviewer_id':None,'reviewed_at':None,'meaning_and_terminology_notes':'','values_math_units_timestamps_notes':'',
                        'policy_tools_permissions_equivalence_notes':'','grading_criteria_notes':'','required_corrections':[],
                        'notice':'Owner-authored notes only. No semantic approval is inferred or admitted by this script.'})
            created+=1
    from scripts.render_curated_review import write_review
    rendered=write_review(root,index,tasks)
    return {'pairs':len(index),'new_blank_note_files':created,'existing_notes_preserved':len(index)-created,'semantic_approvals_performed':0,'documents':rendered}


if __name__=='__main__':
    print(json.dumps({'folds':build_folds()['family_counts'],'review_queue':prepare()},ensure_ascii=False))
