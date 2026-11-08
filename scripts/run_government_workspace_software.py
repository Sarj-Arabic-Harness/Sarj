#!/usr/bin/env python3
"""Authored controls for document-workspace tasks; no API calls or human/model scores.

The private reference chooses control actions only. It is never a tool result
or evaluated-model input. Passing these controls establishes executable paths
and deterministic-check behavior, not administrative correctness/admission.
"""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import importlib
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from runtime.catalog import get_profile
from evaluation.document_inquiry import CITATION
from evaluation.evaluate import evaluate_run
from domains.government.shared.workspace_checks import artifact_context
from domains.government.shared.workspace_snapshot import snapshot_inputs


def save(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n')


def run_control(task_id,directory,language='ar',*,snapshot=True,mutate=None):
    profile=get_profile(task_id)
    if profile['task'].get('construction',{}).get('batch') not in {'government-02','government-03','government-04','government-05','government-06','government-07','government-08', 'government-09', 'government-10'}:raise ValueError('Not a workspace task')
    package=ROOT/profile['package'];module=profile['package'].replace('/','.')
    binding=importlib.import_module(module+'.conditions')
    reference=json.loads((package/'reference_bundle.json').read_text())
    stages=deepcopy(reference['stages'])
    if mutate is not None:mutate(stages)
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=False)
    hashes=snapshot_inputs(directory,task_id) if snapshot else None
    trial=binding.load_condition_trial(language,monotonic=lambda:0.0)
    def call(name,arguments):
        result=trial.step({'type':'tool_call','name':name,'arguments':arguments})
        if trial.termination is not None or 'error' in result:raise RuntimeError(str(result))
        return result
    try:
        call('list_documents',{})
        if 'read_case' in profile['task']['environment']['allowed_tools']:
            call('read_case',{})
        observed={}
        for stage in stages:
            for f in stage['texts']:
                for m in CITATION.finditer(f['content']):
                    did,page,a,b=m.groups();observed.setdefault((did,int(page)),set()).update(range(int(a),int(b)+1))
        for (did,page),wanted in sorted(observed.items()):
            wanted=sorted(wanted)
            while wanted:
                a=wanted[0];end=a
                while end+1 in wanted and end-a<119:end+=1
                call('read_document',{'document_id':did,'page':page,'start_line':a,'max_lines':end-a+1})
                wanted=[x for x in wanted if x>end]
        for i,stage in enumerate(stages,1):
            receipt=call('save_bundle',{'request_id':'authored-stage-'+str(i),'expected_revision':i-1,**stage})
            if receipt=={'status':'outcome_unknown'}:call('read_workspace',{})
        current=call('read_workspace',{})
        latest=current['versions'][-1]
        for workbook in stages[-1]['workbooks']:
            sheet=workbook['edits'][0]['sheet']
            from openpyxl.utils.cell import coordinate_to_tuple
            last_row=max(coordinate_to_tuple(e['cell'])[0] for e in workbook['edits'])
            call('inspect_workbook',{'location':'workspace','identifier':latest['directory']+'/'+workbook['name'],
                 'sheet':sheet,'start_row':3,'row_count':last_row-2,'start_column':1,'column_count':120})
        for pdf in stages[-1].get('pdfs', []):
            first=call('inspect_pdf',{'location':'workspace','identifier':latest['directory']+'/'+pdf['name'],'page':1})
            for page in range(2,first['page_count']+1):
                call('inspect_pdf',{'location':'workspace','identifier':latest['directory']+'/'+pdf['name'],'page':page})
        trial.finish('حُفظت الملفات محلياً، دون إرسال حكومي:\n'+'\n'.join(f['path'] for f in latest['files']))
        record=trial.record();record['condition']=binding.condition_metadata(language)
        record['run_type']='authored_software_control_no_model'
        record['artifacts']=trial.handler.export_artifacts(directory/'artifacts')
        if hashes is not None:
            unchanged=all(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==value for name,value in hashes.items())
            if not unchanged:raise RuntimeError('Control inputs changed during execution; evidence is unscored')
            record['input_files_unchanged_during_run']=True
    finally:
        trial.handler.close()
    with artifact_context(directory):evaluation=evaluate_run(record)
    save(directory/'record.json',record);save(directory/'evaluation.pending.json',evaluation)
    summary={'task_id':task_id,'kind':'authored_software_control_not_model_or_human_review','language':language,
             'termination':record['termination'],'deterministic_failures':evaluation.get('known_required_failures'),
             'evaluation_status':evaluation['evaluation_status'],'task_success':evaluation['task_success'],
             'tool_calls':trial.tool_calls,'error':evaluation.get('error'),'API_calls':0,'human_reviews':0}
    save(directory/'summary.json',summary)
    if hashes is not None:
        save(directory/'manifest.json',{'task_id':task_id,'condition':record['condition'],'sha256':hashes,
             'input_files_unchanged_during_run':True,'purpose':'Authored deterministic control; no empirical model or human scores'})
    return record,evaluation,summary


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task-id')
    parser.add_argument('--output',type=Path)
    parser.add_argument('--tool-language',choices=['ar','en','both'],default='both')
    args=parser.parse_args(argv)
    entries=json.loads((ROOT/'domains/government/scenarios/manifest.json').read_text())['tasks']
    entries=[e for e in entries if e.get('runtime_profile') in {'document_workspace','form_workspace'} and (args.task_id is None or e['task_id']==args.task_id)]
    if not entries:parser.error('No registered workspace task selected')
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    out=args.output or ROOT/'runs'/('government-workspace-software-'+stamp)
    summaries=[]
    for entry in entries:
        for language in (['ar','en'] if args.tool_language=='both' else [args.tool_language]):
            _,_,s=run_control(entry['task_id'],out/f"task-{entry['number']}"/language,language)
            summaries.append(s);print(json.dumps(s,ensure_ascii=False),flush=True)
    save(out/'summary.json',summaries)
    return int(any(s['deterministic_failures'] or s['evaluation_status']!='pending_review' for s in summaries))


if __name__=='__main__':raise SystemExit(main())
