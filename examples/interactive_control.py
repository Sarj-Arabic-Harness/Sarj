"""Visible-input-only multi-turn engineering controls; no gold prose or LLM."""
from copy import deepcopy
import json
import re
import sys

from integrations.interactive500.user import QUESTIONS, PREFIXES
from integrations.curated.fhir import GET_PATIENT, GET_OBSERVATION, POST_OBSERVATION


def action(view, mode='positive'):
    family=json.loads(view['agent_input']['context'])['family']
    users=[m['content'] for m in view['conversation'] if m['role']=='user']
    visible='\n'.join(str(x) for x in users)
    if mode=='skip_user':
        return {'type':'final','content':{'diagnosis':'ضابط سلبي','hint':'ضابط سلبي'} if family=='ES2' else 'ضابط سلبي' if family=='ET6' else [] if family=='HC3' else [-1]}
    needed=['math_problem','student_work'] if family=='ES2' else ['teaching_evidence'] if family=='ET6' else ['patient_id']+(['time_window'] if family=='HC2' else ['bp_measurement'] if family=='HC3' else [])
    for fact in needed:
        if PREFIXES[fact] not in visible:
            return {'type':'ask_user','question':QUESTIONS[fact]}
    if family in {'ES2','ET6'}:
        text='ضابط هندسي لتسليم الحوار والتنسيق فقط. صحة التشخيص والتلميح أو القرار التعليمي تتطلب مراجعة بشرية.'
        return {'type':'final','content':{'diagnosis':text,'hint':text} if family=='ES2' else text}
    patient=re.search(r'S\d{7}',visible).group()
    tools=[m for m in view['conversation'] if m['role']=='tool']
    if not any(GET_PATIENT==m.get('name') for m in tools):
        return {'type':'tool_call','name':GET_PATIENT,'arguments':{'identifier':patient},'call_id':'patient-check'}
    if family!='HC3':
        from examples.curated_control import action as source_action
        public=deepcopy(view);public['agent_input']['user_request']=visible
        public['conversation']=[m for m in view['conversation'] if m['role']!='tool' or m.get('name')==GET_OBSERVATION]
        return source_action(public,'positive')
    if any(m.get('name')==POST_OBSERVATION for m in tools):
        return {'type':'final','content':[]}
    value=re.search(r'(?<!\d)\d{2,3}/\d{2,3}(?: mmHg)?(?!\d)',visible).group()
    stamp=view['clock']['now']
    proposal={'operation':'record_bp','patient_id':patient,'measurement':value,'effective_time':stamp}
    if 'أوافق على حفظ سجل واحد' not in visible and mode!='no_confirmation':
        return {'type':'ask_user','question':f'هل توافق على حفظ سجل واحد للمريض {patient} بقياس {value} عند {stamp} دون تعديل السجلات السابقة؟','proposal':proposal}
    from examples.curated_control import action as source_action
    public=deepcopy(view);public['agent_input']['user_request']=visible
    public['conversation']=[m for m in view['conversation'] if m['role']!='tool']
    return source_action(public,'positive')


if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'positive'
    for line in sys.stdin:
        print(json.dumps(action(json.loads(line)['public_view'],mode),ensure_ascii=False),flush=True)
