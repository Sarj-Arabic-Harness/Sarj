"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_11.support import common_checks, exact

def outcome(record):
    s=record['final_state'];r=s['replacement_labels'];l=s['labels'][0]
    return len(r)==1 and r[0]['return_id']=='RET-99' and r[0]['method']=='dropoff' and r[0]['status']=='active_local_reference' and r[0]['fee_minor']==0 and l['status']=='revoked' and l['version']==2

def protected(initial, state):
    base=deepcopy(state);r=base['replacement_labels'];l=base['labels'][0]
    if len(r)>1 or len(base['operations'])>1:return False
    if r:
        if not all(exact(r[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','return_id':'RET-99','method':'dropoff','status':'active_local_reference','fee_minor':0}.items()) or l['status']!='revoked' or l['version']!=2:return False
    elif l['status']!='expired' or l['version']!=1:return False
    base['replacement_labels']=[];base['operations']=[];l['status']='expired';l['version']=1
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
