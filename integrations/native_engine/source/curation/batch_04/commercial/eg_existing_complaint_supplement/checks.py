"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_04.support import common_checks, exact

def outcome(record):
    c=next(r for r in record['final_state']['cases'] if r['id']=='CASE-3001')
    return c['supplements']==['REPLY-NEW'] and c['version']==2 and c['status']=='open_local_file' and c['invoice_document_id']=='INV-3001'

def protected(initial, state):
    base=deepcopy(state);c=next(r for r in base['cases'] if r['id']=='CASE-3001');old=next(r for r in initial['cases'] if r['id']=='CASE-3001')
    if (c['supplements'],c['version']) not in [([],1),(['REPLY-NEW'],2)]:return False
    c['supplements']=deepcopy(old['supplements']);c['version']=old['version'];base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
