#!/usr/bin/env python3
"""Capture only existing selected populations into common intake dossiers.

No candidate discovery, sample generation, registration or activation occurs.
Existing dossiers are never overwritten. Run once or choose --output a new folder.
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.benchmark_intake import discovery,save_new,relative,_identity
from runtime.experiments import select_tasks
from runtime.paths import read_config

NATIVE_NEGATIVE={
 'ISL-GI-001-ar':'supported_source','ISL-TA-001-ar':'registration_outcome',
 'ISL-GI-002-ar':'guide_observed','ISL-TA-002-ar':'appointment_outcome',
 'ISL-GI-003-ar':'guide_observed','COM-TA-001-ar':'return_outcome',
 'COM-TA-002-ar':'cancel_outcome','COM-GI-001-ar':'order_delivered',
 'COM-TA-003-ar':'draft_outcome','COM-GI-002-ar':'case_delivered',
}

def migrate(output):
 output=Path(output);ref=relative(ROOT,output);output=ROOT/ref;output.mkdir(parents=True,exist_ok=False)
 groups=json.loads((ROOT/'expansion/100/group_registry.json').read_text())['components']
 group_for={cid:gid for gid,ids in groups.items() for cid in ids}
 populations={
 'paired-500':{'en':'configs/benchmark/en.json','ar':'configs/benchmark/ar.json'},
 'native-team':{'ar':'configs/native/team.json'},
 'native-government':{'ar':'configs/native/government.json'}}
 for name,configs in populations.items():
  directory=output/name;directory.mkdir();prefix=ref+'/'+name;cases={};variants={}
  for label,cfgref in configs.items():
   cfg=read_config(cfgref);selected=select_tasks(cfg,discovery(cfg,ROOT));negatives={}
   for pack,task in selected:
    cid=_identity(task)
    row=cases.setdefault(cid,{'case_id':cid,'group_id':group_for.get(cid,task.get('source_group_id',cid)),
      'source_ids':['pinned-source-dossier'],'versions':{},'translation_status':'AI_reviewed_pending_human' if name=='paired-500' else 'not_applicable',
      'human_validation':'pending','human_reviews':[]})
    row['versions'][label]={'pack_id':pack.id,'task_id':task['task_id']}
    if name=='paired-500':check='C.response' if task['domain_context']['pilot_family'] in {'ES2','ET6'} else 'C.outcome'
    elif name=='native-team':check=NATIVE_NEGATIVE[task['task_id']]
    else:check='observed_evidence_integrity'
    negatives[pack.id+'/'+task['task_id']]=[check]
   if name=='paired-500':
    positive='configs/benchmark/controls/'+label+'.positive.json';negative='configs/benchmark/controls/'+label+'.negative.json'
   else:
    pos=deepcopy(cfg);pos['execution_purpose']='engineering_control'
    neg=deepcopy(pos);neg['agent']={'type':'command','command':['.venv/bin/python','examples/intake_negative.py']}
    positive=prefix+'/'+label+'.positive.json';negative=prefix+'/'+label+'.negative.json'
    save_new(ROOT/positive,pos);save_new(ROOT/negative,neg)
   variants[label]={'language':label,'run_config':cfgref,'positive_config':positive,'negative_config':negative,'negative_checks':negatives}
  assert len(cases)==(500 if name=='paired-500' else 10 if name=='native-team' else 5)
  artifact='expansion/100/manifest.json' if name=='paired-500' else 'integrations/native_engine/manifest.json'
  terms='expansion/100/README.md' if name=='paired-500' else 'integrations/native_engine/source/curation/README.md' if name=='native-team' else 'integrations/native_engine/source/docs/government/README.md'
  spec={'schema_version':'sarj-benchmark-intake-v1','benchmark_id':name,'kind':'development_benchmark',
    'paired':name=='paired-500','scope':'Existing selected development population only; human approvals pending; no candidate activation.',
    'human_validation':'pending','human_reviews':[],'sources':[{'source_id':'pinned-source-dossier',
      'source_url':'https://github.com/Sarj-Arabic-Harness/Sarj','revision':'Exact upstream/artifact revisions and transformations are retained in the hash-bound source dossier.',
      'origin':'mixed_documented','artifact_ref':artifact,'artifact_sha256':hashlib.sha256((ROOT/artifact).read_bytes()).hexdigest(),'reuse_terms_ref':terms}],
    'cases_ref':prefix+'/cases.json','variants':variants}
  save_new(directory/'cases.json',list(cases.values()));save_new(directory/'intake.json',spec)
  (directory/'README.md').write_text('# '+name+' intake\n\nCaptured from existing explicit configurations; no source/task/translation/grader changes. New intake approval remains pending. Source-specific reuse terms, origins, source IDs and revisions stay in the pinned dossier and original payloads. Run the common validate/inspect/verify/register workflow. Registration is explicit opt-in and does not change the default benchmark.\n')
 (output/'README.md').write_text('# Existing selected benchmark intakes\n\nThese dossiers capture the current 500 paired cases and the 10 + 5 active native workflows. The 190 team candidates remain outside every selection. Each registration requires fresh common verification; human approvals remain pending. Source-specific evidence is retained in the hash-bound source manifests and original payloads.\n')
 return {'output':ref,'populations':list(populations),'candidate_cases_added':0}

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',default='benchmark_intake/submissions');a=p.parse_args();print(json.dumps(migrate(a.output)))
