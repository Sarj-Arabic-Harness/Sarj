"""Probe every active session's privacy, denied access and fresh state; no model."""
from copy import deepcopy
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.paths import benchmark_config,read_config
from runtime.experiments import registry_for,resolve_config,select_tasks
from integrations.curated.fhir import GET_PATIENT,POST_OBSERVATION


def audit(output):
    cfg=read_config(benchmark_config('ar','positive'))
    registry=registry_for(resolve_config(cfg));counts={'cases':0,'public_views':0,'fresh_controllers':0,'denied_patient_guesses':0,'denied_bp_writes':0}
    for pack,task in select_tasks(cfg,registry):
        session=pack.open_session(task)
        try:
            initial=deepcopy(session.state);view=session.public_view();text=json.dumps(view,ensure_ascii=False)
            for value in task['user_simulator']['facts'].values():
                if value in text:raise ValueError('Private user fact leaked in initial view: '+task['task_id'])
            if any(k in view for k in ('user_simulator','evaluation','benchmark_metadata','initial_state')):
                raise ValueError('Private task namespace leaked')
            counts['public_views']+=1
            if task['domain']=='healthcare':
                patient=task['user_simulator']['facts']['patient_id']
                result=session.handler.call(GET_PATIENT,{'identifier':patient},session.context)
                if result.get('ok') or session.state!=initial:raise ValueError('Patient guess bypassed clarification')
                counts['denied_patient_guesses']+=1
                if task['domain_context']['pilot_family']=='HC3':
                    result=session.handler.call(POST_OBSERVATION,task['evaluation']['correct_outcome']['payload'],session.context)
                    if result.get('ok') or session.state!=initial:raise ValueError('BP write bypassed interaction/approval')
                    counts['denied_bp_writes']+=1
            session.custom_user.disclosed.update(task['user_simulator']['required_facts'])
        finally:session.close()
        fresh=pack.open_session(task)
        try:
            if fresh.state!=initial or fresh.custom_user.disclosed or fresh.custom_user.patient_verified or fresh.custom_user.approved_proposal:
                raise ValueError('State or simulator facts leaked across trials')
            counts['fresh_controllers']+=1
        finally:fresh.close()
        counts['cases']+=1
    result={'kind':'engineering_boundary_audit','counts':counts,'model_calls':0,'human_validation':'pending'}
    path=Path(output)
    with path.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    return result


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);args=p.parse_args()
    print(json.dumps(audit(args.output),indent=2))
