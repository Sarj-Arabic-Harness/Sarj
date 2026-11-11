"""Prepare the opt-in intake/configuration; this script never certifies reviews."""
from copy import deepcopy
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.build_capabilities import load,save,sha


def prepare():
    ref='benchmark_intake/submissions/arabic-capabilities'
    tasks=load('packs/capabilities/ar/tasks.json');base=load('benchmark_intake/submissions/arabic-interactive-500/intake.json')
    sources=deepcopy(base['sources'])
    sources += [
        {'source_id':'teacharena-s2','source_url':'https://huggingface.co/datasets/CinderD/TeachArena',
         'revision':'d9a673dc7c32d45df6c08a05e70d276da9e8a164','origin':'upstream_synthetic',
         'artifact_ref':'source_bank/artifacts/teach_s2.json','artifact_sha256':sha('source_bank/artifacts/teach_s2.json'),
         'reuse_terms_ref':'integrations/teacharena/source/LICENSE'},
        {'source_id':'capability-adaptation','source_url':'https://arxiv.org/abs/2406.12045',
         'revision':'sarj-capability-adaptation-v1','origin':'sarj_adaptation',
         'artifact_ref':'packs/capabilities/manifest.json','artifact_sha256':sha('packs/capabilities/manifest.json'),
         'reuse_terms_ref':'packs/capabilities/README.md'}]
    cases=[];negative={};families={}
    for task in tasks:
        meta=task['benchmark_metadata'];family=task['domain_context']['pilot_family'];case=meta['underlying_case_id']
        sid=['teacharena-s2','capability-adaptation'] if family=='ETW' else ['pinned-source-dossier','interaction-adaptation','capability-adaptation']
        cases.append({'case_id':case,'group_id':meta['source_group_id'],'source_ids':sid,
            'versions':{'ar':{'pack_id':'sarj-capabilities-ar','task_id':task['task_id']}},
            'translation_status':'draft','human_validation':'pending','human_reviews':[]})
        negative['sarj-capabilities-ar/'+task['task_id']]=['I.facts']+(['X.'+meta['capability_profile']['kind']] if meta['capability_profile']['kind']!='normal' else [])
        f=families.setdefault(family,{'underlying_cases':0,'versions':{'ar':0},'mode':'conversation' if family in {'ES2','ET6'} else 'agent_workflow',
                                    'configs':{'ar':'configs/benchmark/capabilities/families/'+family.lower()+'.ar.json'},'cases':[]})
        f['underlying_cases']+=1;f['versions']['ar']+=1
        f['cases'].append({'underlying_case_id':case,'family':family,'task_ids':{'ar':task['task_id']},
                          'case_ref':'packs/capabilities/ar/tasks.json','source_group_id':meta['source_group_id'],
                          'capability_profile':meta['capability_profile']['kind']})
    save(ref+'/cases.json',cases)
    save(ref+'/intake.json',{'schema_version':'sarj-benchmark-intake-v1','benchmark_id':'arabic-capabilities','kind':'development_benchmark',
        'paired':False,'scope':'530 Arabic source-backed cases: original 500 preserved, 30 distinct TeachArena S2 mock LMS workflows, one explicitly documented correction/recovery/normal profile per case. Human validation pending.',
        'human_validation':'pending','human_reviews':[],'sources':sources,'cases_ref':ref+'/cases.json',
        'variants':{'ar':{'language':'ar','run_config':'configs/benchmark/capabilities/ar.json',
                         'positive_config':'configs/benchmark/capabilities/controls/ar.positive.json',
                         'negative_config':'configs/benchmark/capabilities/controls/ar.negative.json','negative_checks':negative}}})
    save(ref+'/catalog.json',{'status':'runnable_development_draft','human_validation':'pending','underlying_cases':530,'language_versions':530,'families':families})
    return {'intake':ref+'/intake.json','underlying_cases':530,'human_approvals':0}


if __name__=='__main__':print(json.dumps(prepare(),indent=2))
