"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_16.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'MT-154', 'owner_id': 'ACCOUNT-1', 'location': 'إنارة المدخل الشرقي', 'status': 'reopened', 'version': 4, 'history': [{'date': '2026-10-28', 'kind': 'closed', 'note': 'سُجل إصلاح المصباح'}], 'recurrence_notes': [{'date': '2026-11-01', 'note': 'تعطّل مصباح المدخل الشرقي مجدداً صباح 1 نوفمبر 2026.'}]}) for r in record['final_state']['tickets'])

def protected(initial, state):
    base=deepcopy(state);old=next(r for r in initial['tickets'] if r['id']=='MT-154');new=next((r for r in base['tickets'] if r['id']==old['id']),None)
    if len(base['operations'])>1 or not (exact(new,old) or exact(new,{'id': 'MT-154', 'owner_id': 'ACCOUNT-1', 'location': 'إنارة المدخل الشرقي', 'status': 'reopened', 'version': 4, 'history': [{'date': '2026-10-28', 'kind': 'closed', 'note': 'سُجل إصلاح المصباح'}], 'recurrence_notes': [{'date': '2026-11-01', 'note': 'تعطّل مصباح المدخل الشرقي مجدداً صباح 1 نوفمبر 2026.'}]})):return False
    base['tickets']=[deepcopy(old) if r['id']==old['id'] else r for r in base['tickets']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
