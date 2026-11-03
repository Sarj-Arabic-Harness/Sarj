"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_08.support import common_checks, exact

def outcome(record):
    d=next(d for d in record['final_state']['drafts'] if d['id']=='DRAFT-6401')
    return d['version']==2 and exact(d['attachment_manifest'],[{'document_id':'DOC-64-V2','content_digest':'fixture-sha-v2'}])

def protected(initial, state):
    base=deepcopy(state);d=next(d for d in base['drafts'] if d['id']=='DRAFT-6401')
    if not ((d['version']==1 and d['attachment_manifest']==[]) or (d['version']==2 and exact(d['attachment_manifest'],[{'document_id':'DOC-64-V2','content_digest':'fixture-sha-v2'}]))):return False
    d['version']=1;d['attachment_manifest']=[];base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
