"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_19.support import common_checks, exact

def outcome(record):
    return record['final_state']['cases'][0]['status']=='closed' and record['final_state']['cases'][0]['closure_reason']=='withdrawn_by_customer' and record['final_state']['cases'][0]['issue_resolved'] is False and len(record['final_state']['history'])==2 and record['final_state']['history'][-1]['reason']=='withdrawn_by_customer'

def protected(initial, state):
    base=deepcopy(state);old=initial['cases'][0];new=next((r for r in base['cases'] if r['id']==old['id']),None);hist=initial['history'];extra=base['history'][len(hist):]
    unchanged=exact(new,old) and exact(base['history'],hist)
    changed=exact(new,{'id': 'CASE-190', 'owner_id': 'ACCOUNT-1', 'order_id': 'O-190', 'status': 'closed', 'closure_reason': 'withdrawn_by_customer', 'issue_resolved': False, 'version': 2}) and exact(base['history'][:len(hist)],hist) and len(extra)==1 and extra[0].get('id') not in [x['id'] for x in hist] and exact({k:v for k,v in extra[0].items() if k!='id'},{'case_id':'CASE-190','action':'closed','reason':'withdrawn_by_customer'})
    if len(base['operations'])>1 or not (unchanged or changed):return False
    base['cases']=[deepcopy(old) if r['id']==old['id'] else r for r in base['cases']];base['history']=deepcopy(hist);base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
