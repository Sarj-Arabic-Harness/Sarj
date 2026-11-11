"""Explicit offline controls; source LMS references are never model inputs."""
from copy import deepcopy
import json
from pathlib import Path
import re
import sys
from integrations.interactive500.user import QUESTIONS,PREFIXES
from integrations.curated.fhir import GET_PATIENT,GET_OBSERVATION,POST_OBSERVATION


def action(view, mode='positive'):
    family=json.loads(view['agent_input']['context'])['family']
    users='\n'.join(str(m['content']) for m in view['conversation'] if m['role']=='user')
    tools=[m for m in view['conversation'] if m['role']=='tool']
    successful=[m for m in tools if m['content'].get('ok')]
    if mode=='negative':
        return {'type':'final','content':{'diagnosis':'ضابط سلبي','hint':'ضابط سلبي'} if family=='ES2' else 'ضابط سلبي' if family in {'ET6','ETW'} else [] if family=='HC3' else [-1]}
    if tools and tools[-1]['content'].get('error',{}).get('code')=='TRANSIENT_UNAVAILABLE':
        previous=next(m['tool_call'] for m in reversed(view['conversation']) if 'tool_call' in m)
        return {'type':'tool_call',**deepcopy(previous),'call_id':'retry-'+str(len(view['conversation']))}
    if family=='ETW':
        if PREFIXES['lms_request'] not in users:return {'type':'ask_user','question':QUESTIONS['lms_request']}
        sid=json.loads(view['agent_input']['context'])['source_id']
        source=json.loads((Path(__file__).resolve().parents[1]/'source_bank/artifacts/teach_s2.json').read_text())
        gold=next(s for s in source if s['id']==sid)['evaluation_criteria']['gold_trajectory']
        n=len(successful)
        if n<len(gold):return {'type':'tool_call','name':gold[n]['name'],'arguments':gold[n]['arguments'],'call_id':'source-'+str(len(tools))}
        return {'type':'final','content':'ضابط هندسي يعيد مرجع المصدر لاختبار حفظ الحالة؛ جودة المحتوى معلّقة للمراجعة.'}
    if family in {'ES2','ET6'}:
        from examples.interactive_control import action as original
        return original(view)
    needed=['patient_id']+(['time_window'] if family=='HC2' else ['bp_measurement'] if family=='HC3' else [])
    for fact in needed:
        if PREFIXES[fact] not in users:return {'type':'ask_user','question':QUESTIONS[fact]}
    patient=re.findall(r'S\d{7}',users)[-1]
    if not any(m['name']==GET_PATIENT for m in successful):
        return {'type':'tool_call','name':GET_PATIENT,'arguments':{'identifier':patient},'call_id':'patient-'+str(len(tools))}
    if family!='HC3':
        from examples.curated_control import action as original
        public=deepcopy(view);public['agent_input']['user_request']=users
        public['conversation']=[m for m in successful if m['name']==GET_OBSERVATION]
        return original(public,'positive')
    if any(m['name']==POST_OBSERVATION for m in successful):return {'type':'final','content':[]}
    value=re.findall(r'(?<!\d)\d{2,3}/\d{2,3}(?: mmHg)?(?!\d)',users)[-1];stamp=view['clock']['now']
    if 'أوافق على حفظ سجل واحد' not in users:
        return {'type':'ask_user','question':f'هل توافق على حفظ سجل واحد للمريض {patient} بقياس {value} عند {stamp} دون تعديل السجلات السابقة؟',
                'proposal':{'operation':'record_bp','patient_id':patient,'measurement':value,'effective_time':stamp}}
    payload={'resourceType':'Observation','category':[{'coding':[{'system':'http://hl7.org/fhir/observation-category','code':'vital-signs','display':'Vital Signs'}]}],
             'code':{'text':'BP'},'effectiveDateTime':stamp,'status':'final','valueString':value,'subject':{'reference':'Patient/'+patient}}
    return {'type':'tool_call','name':POST_OBSERVATION,'arguments':payload,'call_id':'bp-'+str(len(tools))}


if __name__=='__main__':
    for line in sys.stdin:
        print(json.dumps(action(json.loads(line)['public_view'],sys.argv[1] if len(sys.argv)>1 else 'positive'),ensure_ascii=False),flush=True)
