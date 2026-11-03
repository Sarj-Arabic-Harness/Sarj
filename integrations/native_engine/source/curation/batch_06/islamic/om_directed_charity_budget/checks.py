"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_06.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['baskets']
    return len(rows)==1 and sorted(rows[0]['allocations'],key=lambda x:x['campaign_id'])==sorted([{'campaign_id': 'WATER-MCT', 'amount_minor': 20000}, {'campaign_id': 'FOOD-NZW', 'amount_minor': 10000}],key=lambda x:x['campaign_id']) and rows[0]['total_minor']==30000 and rows[0]['currency']=='OMR' and not rows[0]['paid']

def protected(initial, state):
    base=deepcopy(state);base['baskets']=[];base['operations']=[]
    return exact(base,initial) and len(state['baskets'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'status': 'draft_only', 'paid': False}.items()) for r in state['baskets'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
