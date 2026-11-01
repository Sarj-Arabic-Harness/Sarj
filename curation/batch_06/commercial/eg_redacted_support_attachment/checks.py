"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_06.support import common_checks, exact

def outcome(record):
    copies=record['final_state']['support_copies'];c=next(c for c in record['final_state']['cases'] if c['id']=='CASE-5001')
    return len(copies)==1 and copies[0]['source_document_id']=='DOC-5001' and copies[0]['case_id']=='CASE-5001' and exact(copies[0]['fields'],{'invoice_id': 'INV-5001', 'invoice_date': '2026-10-20', 'merchant': 'متجر الاختبار', 'product': 'مروحة', 'total_minor': 90000, 'currency': 'EGP'}) and c['attachments']==[copies[0]['id']] and c['version']==2

def protected(initial, state):
    base=deepcopy(state);c=next(c for c in base['cases'] if c['id']=='CASE-5001');copies=state['support_copies']
    if (len(c['attachments']),c['version']) not in [(0,1),(1,2)] or len(copies)!=len(c['attachments']):return False
    if copies and (c['attachments']!=[copies[0]['id']] or copies[0]['owner_id']!='ACCOUNT-1' or copies[0]['kind']!='support_copy_not_original' or set(copies[0]['fields'])!={'invoice_id','invoice_date','merchant','product','total_minor','currency'}):return False
    c['attachments']=[];c['version']=1;base['support_copies']=[];base['operations']=[]
    return len(state['operations'])<=1 and exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
