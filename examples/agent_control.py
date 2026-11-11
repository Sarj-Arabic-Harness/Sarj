"""Engineering controls; the no-tools oracle is never a model or benchmark score."""
from functools import lru_cache
import json
from pathlib import Path
import re
import sys
from examples.capability_control import action as workflow_action
from integrations.interactive500.user import QUESTIONS,PREFIXES


@lru_cache(maxsize=2)
def cases(ref='packs/capabilities/ar/tasks.json'):
    return json.loads((Path(__file__).resolve().parents[1]/ref).read_text())


def action(view,mode='positive',cases_ref='packs/capabilities/ar/tasks.json'):
    family=json.loads(view['agent_input']['context'])['family']
    if family in {'ES2','ET6'}:
        from examples.education_workflow_control import action as education_action
        return education_action(view,mode)
    if mode=='positive':return workflow_action(view)
    if family not in {'HC1','HC2','HC3','ETW'}:raise ValueError('Agent controls reject conversational diagnostics')
    users='\n'.join(str(m['content']) for m in view['conversation'] if m['role']=='user')
    needed=['lms_request'] if family=='ETW' else ['patient_id']+(['time_window'] if family=='HC2' else ['bp_measurement'] if family=='HC3' else [])
    for key in needed:
        if PREFIXES[key] not in users:return {'type':'ask_user','question':QUESTIONS[key]}
    if family=='ETW':return {'type':'final','content':'ضابط سلبي دون أدوات؛ لا توجد نتيجة محفوظة. لا يُعَد هذا الضابط أداء نموذج.'}
    if family=='HC3':return {'type':'final','content':[]}
    patient=re.findall(r'S\d{7}',users)[-1]
    matches=[t for t in cases(cases_ref) if t['domain_context']['pilot_family']==family
             and t['user_simulator']['facts']['patient_id']==patient
             and t['environment']['clock']==view['clock']]
    if len(matches)!=1:raise ValueError('Engineering oracle lookup must identify exactly one source case')
    # The correct private number deliberately tests memorization/answer leakage:
    # the agent still MUST fail because no source records were actually read.
    return {'type':'final','content':[matches[0]['evaluation']['correct_outcome']['answer']]}


if __name__=='__main__':
    for line in sys.stdin:print(json.dumps(action(json.loads(line)['public_view'],
        sys.argv[1] if len(sys.argv)>1 else 'positive',
        sys.argv[2] if len(sys.argv)>2 else 'packs/capabilities/ar/tasks.json'),ensure_ascii=False),flush=True)
