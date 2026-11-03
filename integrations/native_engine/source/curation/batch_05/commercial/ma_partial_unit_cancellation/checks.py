"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_05.support import common_checks, exact

def outcome(record):
    o=next(x for x in record['final_state']['orders'] if x['id']=='MA-3901');m=next(x for x in o['lines'] if x['id']=='M1');credits=record['final_state']['credits']
    return o['version']==2 and m['cancelled']==1 and m['fulfilled']==1 and len(credits)==1 and all(exact(credits[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','order_id':'MA-3901','line_id':'M1','quantity':1,'amount_minor':9000,'currency':'MAD','status':'eligible_locally'}.items()) and not record['final_state']['refunds']

def protected(initial, state):
    base=deepcopy(state);o=next(x for x in base['orders'] if x['id']=='MA-3901');m=next(x for x in o['lines'] if x['id']=='M1')
    if (m['cancelled'],o['version']) not in [(0,1),(1,2)]:return False
    if len(state['credits'])!=m['cancelled']:return False
    m['cancelled']=0;o['version']=1;base['credits']=[];base['operations']=[]
    return len(state['operations'])<=1 and all(c['owner_id']=='ACCOUNT-1' and c['currency']=='MAD' and c['status']=='eligible_locally' for c in state['credits']) and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
