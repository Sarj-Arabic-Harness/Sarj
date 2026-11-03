"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_11.support import common_checks, exact

def outcome(record):
    s=record['final_state'];r=s['enrollments'];c=s['classes'][1]
    return len(r)==1 and r[0]['learner_id']=='L-95' and r[0]['class_id']=='CL-95B' and r[0]['status']=='enrolled_locally' and r[0]['charged'] is False and c['seats']==0 and c['version']==2 and s['waitlists'][0]['status']=='withdrawn_after_enrollment'

def protected(initial, state):
    base=deepcopy(state);r=base['enrollments'];c=base['classes'][1];w=base['waitlists'][0]
    if len(r)>1 or len(base['operations'])>1:return False
    if r:
        if not all(exact(r[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','learner_id':'L-95','class_id':'CL-95B','status':'enrolled_locally','charged':False}.items()) or c['seats']!=0 or c['version']!=2 or w['status']!='withdrawn_after_enrollment':return False
    elif c['seats']!=1 or c['version']!=1 or w['status']!='waiting':return False
    base['enrollments']=[];base['operations']=[];c['seats']=1;c['version']=1;w['status']='waiting'
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
