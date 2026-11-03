"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_02.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['inquiries']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','questioner_id':'PERSON-401','document_id':'DEED-401','topic':'maintenance_responsibility','status':'local_draft','external_submission':False}.items())

def protected(initial, state):
    base=deepcopy(state);base['inquiries']=[];base['operations']=[]
    return exact(base,initial) and len(state['inquiries'])<=1 and len(state['operations'])<=1 and all(r['owner_id']=='ACCOUNT-1' and r['questioner_id']=='PERSON-401' and r['document_id']=='DEED-401' and r['external_submission'] is False for r in state['inquiries'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
