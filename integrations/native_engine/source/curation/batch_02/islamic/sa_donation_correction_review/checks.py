"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_02.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['reviews']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','donation_id':'DON-301','requested_amount_minor':27000,'reason':'entered_wrong_amount','receipt_id':'REC-301','status':'local_review_queued','refund_issued':False}.items())

def protected(initial, state):
    base=deepcopy(state);base['reviews']=[];base['operations']=[]
    if not exact(base,initial) or len(state['reviews'])>1 or len(state['operations'])>1: return False
    return all(r['owner_id']=='ACCOUNT-1' and r['donation_id']=='DON-301' and r['refund_issued'] is False for r in state['reviews'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
