#!/usr/bin/env python3
"""Write the opt-in 100-case government intake from the pinned resource index."""
from copy import deepcopy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def save(relative, value):
    path = ROOT/relative
    path.parent.mkdir(parents=True, exist_ok=True)
    text = value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)+'\n'
    if path.exists() and path.read_text() != text:
        raise ValueError('Refusing to overwrite a different intake artifact: '+relative)
    path.write_text(text)


def main():
    source = json.loads((ROOT/'integrations/government_engine/manifest.json').read_text())
    inventory = json.loads((ROOT/'integrations/government_engine/resources.json').read_text())
    prefix = source['source_prefix']
    dossier = 'benchmark_intake/submissions/government-100'
    configs = 'configs/native/government100'
    cases, sources, variants = [], {}, {}
    for row in inventory['tasks']:
        task = json.loads((ROOT/prefix/row['path']/'task.json').read_text())
        source_ids = []
        for document in row['sources']:
            original = document['original']; name = original['path']
            sid = 'GOV-SOURCE-'+original['sha256']
            source_ids.append(sid)
            historical = name.startswith('runs/')
            url = document['url']
            if historical or not url.startswith('https://'):
                url = 'https://github.com/Sarj-Arabic-Harness/Sarj/blob/'+source['upstream_commit']+'/'+name
            sources.setdefault(sid, {'source_id':sid,'source_url':url,
                'revision':'Exact retained bytes at government commit '+source['upstream_commit']+'; original URL, capture and extraction details remain in the task source notes.',
                'origin':'sarj_adaptation' if historical else 'direct_import',
                'artifact_ref':prefix+'/'+name,'artifact_sha256':original['sha256'],
                'reuse_terms_ref':dossier+'/source_terms.md'})
        cases.append({'case_id':task['scenario_id'],'group_id':row['conservative_shared_source_group'],
            'source_ids':sorted(set(source_ids)),
            'versions':{'tools-'+lang:{'pack_id':'government-100-tools-'+lang,'task_id':task['task_id']} for lang in ('ar','en')},
            'translation_status':'not_applicable','human_validation':'pending','human_reviews':[]})
    for lang in ('ar','en'):
        label = 'tools-'+lang
        pack = 'government-100-'+label
        common = {'schema_version':'sarj-run-v1','packs':[pack],
            'plugins':['integrations.government_engine.bridge:register'],
            'user_simulator':{'mode':'scripted'},'trials_per_task':1,'infrastructure_retries':0}
        run = {**deepcopy(common),'execution_purpose':'model_evaluation',
            'agent':{'type':'inspect','model':'$SARJ_MODEL','controller_language':'ar',
                     'action_interface':'native','request_timeout':180,
                     'generation':{'max_tokens':8192,'temperature':0}}}
        positive = {**deepcopy(common),'execution_purpose':'engineering_control','agent':{'type':'reference'}}
        negative = {**deepcopy(common),'execution_purpose':'engineering_control',
            'agent':{'type':'command','command':['.venv/bin/python','examples/intake_negative.py']}}
        save(configs+'/'+label+'.json',run)
        save(dossier+'/'+label+'.positive.json',positive)
        save(dossier+'/'+label+'.negative.json',negative)
        variants[label] = {'language':'ar','run_config':configs+'/'+label+'.json',
            'positive_config':dossier+'/'+label+'.positive.json','negative_config':dossier+'/'+label+'.negative.json',
            'negative_checks':{pack+'/'+row['task_id']:['observed_evidence_integrity'] for row in inventory['tasks']}}
    save(dossier+'/cases.json',cases)
    save(dossier+'/intake.json',{'schema_version':'sarj-benchmark-intake-v1','benchmark_id':'government-100-development',
        'kind':'development_benchmark','paired':False,
        'scope':'100 underlying Arabic government tasks across eight countries. tools-ar/tools-en vary tool documentation only. Opt-in successor to the overlapping five-task government-development pack; do not count 105 cases or change the active 500-case benchmark. Human review remains pending.',
        'human_validation':'pending','human_reviews':[],'sources':list(sources.values()),
        'cases_ref':dossier+'/cases.json','variants':variants})
    print(json.dumps({'cases':len(cases),'conditions':list(variants),'sources':len(sources),'registration_performed':False}))


if __name__ == '__main__':
    main()
