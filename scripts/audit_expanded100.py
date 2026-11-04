#!/usr/bin/env python3
"""Audit private/public boundaries and fresh sessions through existing packs.

These are engineering probes, never benchmark samples or model results.
Full positive/negative trials use the ordinary scripts/sarj.py run commands.
"""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.experiments import registry_for,resolve_config
from runtime.paths import current_benchmark,read_config
from scripts.build_expanded100 import CACHE,load,sha,verify,write
from examples.curated_control import action
from integrations.curated.fhir import GET_PATIENT,GET_OBSERVATION,POST_OBSERVATION


def audit(output=None):
    checked=verify();counts=Counter()
    protected=load(CACHE/'baseline.json')
    # The snapshot was created before expansion work, including owner notes.
    files=protected.get('files',protected.get('protected_files'))
    if isinstance(files,list):files={r['path']:r['sha256'] for r in files}
    if not files:raise ValueError('Missing original baseline preservation snapshot')
    for ref,expected in files.items():
        if sha((ROOT/ref).read_bytes())!=expected:raise ValueError('Protected original changed: '+ref)
    counts['original_files_unchanged']=len(files)
    entry=current_benchmark()
    controls={**entry.get('source_baseline',{}).get('controls',{}),
              **entry.get('source_task_references',{}).get('controls',entry['controls'])}
    for language,roles in controls.items():
        config=resolve_config(read_config(roles['positive']))
        pack=registry_for(config).get('sarj-expanded100-'+language)
        for task in pack.tasks():
            session=pack.open_session(task)
            initial=deepcopy(session.state)
            try:
                view=session.public_view()
                if set(view)-{'agent_input','policy','tools','protocol','conversation','terminated','clock'}:
                    raise ValueError('Unexpected public view field')
                forbidden={'evaluation','correct_outcome','source_material','private_facts','simulator_facts','db_ref','initial_state'}
                def visit(node):
                    if isinstance(node,dict):
                        if set(node)&forbidden:raise ValueError('Private field in evaluated-agent view')
                        for value in node.values():visit(value)
                    elif isinstance(node,list):
                        for value in node:visit(value)
                visit(view);counts['public_views_checked']+=1
                if task['domain']=='healthcare':
                    handler=session.handler
                    for name,args in [(GET_PATIENT,{'identifier':'S0000000'}),
                        (GET_OBSERVATION,{'patient':'S0000000','code':'GLU'}),
                        (GET_OBSERVATION,{'patient':handler.patient,'code':'UNAUTHORIZED'}),
                        (POST_OBSERVATION,{'subject':{'reference':'Patient/S0000000'}})]:
                        response=handler.call(name,args,{})
                        if response.get('ok') or response.get('error',{}).get('code')!='FORBIDDEN' or session.state!=initial:
                            raise ValueError('Permission probe failed: '+task['task_id'])
                        counts['denied_nonmutating_probes']+=1
                    if task['domain_context']['pilot_family']=='HC3':
                        session.step(action(view,'positive'))
                        if len(session.state['created'])!=1:raise ValueError('Expected committed BP control')
                        counts['write_reset_probes']+=1
            finally:session.close()
            fresh=pack.open_session(task)
            try:
                if fresh.state!=initial:raise ValueError('State leaked across trials')
                counts['fresh_resets_checked']+=1
            finally:fresh.close()
    result={'kind':'engineering_audit','dataset':checked,'counts':dict(counts),'human_approvals':0}
    write(Path(output) if output else CACHE/'audit.json',result);return result


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path)
    args=parser.parse_args();print(json.dumps(audit(args.output),indent=2))
