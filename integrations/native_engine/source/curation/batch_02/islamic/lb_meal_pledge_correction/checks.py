"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_02.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['pledges']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'program_id':'MEAL-501','quantity':6,'total_minor':3000,'currency':'USD','status':'local_pledge_reserved','paid':False,'meals_delivered':False}.items()) and record['final_state']['programs'][0]['available_meals']==14

def protected(initial, state):
    base=deepcopy(state);base['pledges']=[];base['operations']=[];base['programs'][0]['available_meals']=initial['programs'][0]['available_meals']
    if not exact(base,initial) or len(state['pledges'])>1 or len(state['operations'])>1:return False
    return all(r['owner_id']=='ACCOUNT-1' and r['program_id']=='MEAL-501' and r['paid'] is False and r['meals_delivered'] is False for r in state['pledges']) and state['programs'][0]['available_meals']==20-sum(r['quantity'] for r in state['pledges'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
