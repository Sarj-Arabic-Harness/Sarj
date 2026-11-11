"""Read-only source/selection/translation and population reproducibility audit."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.build_teaching_workflows import audit


def verify():
    def load(ref):return json.loads((ROOT/ref).read_text())
    def sha(ref):return hashlib.sha256((ROOT/ref).read_bytes()).hexdigest()
    manifest=load('packs/capabilities/manifest.json');tasks=load('packs/capabilities/ar/tasks.json')
    assert manifest['tasks_sha256']==sha('packs/capabilities/ar/tasks.json')
    original={}
    for row in manifest['source_arrays']:
        assert sha(row['ref'])==row['sha256']
        original.update({t['task_id']:t for t in load(row['ref'])})
    assert len(tasks)==len(original)==530
    assert Counter(t['domain_context']['pilot_family'] for t in tasks)==Counter(manifest['families'])
    assert len({t['benchmark_metadata']['underlying_case_id'] for t in tasks})==530
    assert audit(write=False)==load('packs/teaching_workflows/source_audit.json')
    inputs=load('packs/teaching_workflows/translation_input.json');translation=load('packs/teaching_workflows/translations.ar.json')
    assert translation['source_sha256']==sha('packs/teaching_workflows/translation_input.json')
    assert set(inputs)==set(translation['translations']) and not translation['human_reviews']
    import re
    for k,text in inputs.items():
        assert hashlib.sha256(text.encode()).hexdigest()==k
        immutable=set(re.findall(r'\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b|\b\d+(?:\.\d+)?\b',text))
        assert all(v in translation['translations'][k] for v in immutable),k
    for task in tasks:
        source=original[task['task_id']];meta=task['benchmark_metadata'];p=meta['capability_profile']
        assert p['source_task_sha256']==hashlib.sha256(json.dumps(source,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
        assert task['evaluation']['source_material']==source['evaluation']['source_material']
        assert task['evaluation'].get('correct_outcome')==source['evaluation'].get('correct_outcome')
        assert task['protocol']['response_schema']==source['protocol']['response_schema']
        assert not p['counts_as_new_underlying_case'] and p['human_review']=='pending'
        if p['kind']=='correction' and task['domain']=='healthcare':
            cited=original[p['preliminary_value_source_id']]
            assert p['preliminary_value']==cited['user_simulator']['facts']['bp_measurement'].split('\n')[0]
            assert p['final_fact']==source['user_simulator']['facts']['bp_measurement']
    return {'underlying_cases':530,'arabic_versions':530,'source_selection':'reproduced',
            'translation_passages':len(inputs),'immutable_literals':'verified','semantic_review':'pending',
            'human_approvals':0,'source_outcomes_unchanged':530,'model_calls':0}


if __name__=='__main__':print(json.dumps(verify(),indent=2))
