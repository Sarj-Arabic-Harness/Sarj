"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_20.support import common_checks, exact

def outcome(record):
    return exact(record['final_state']['appointments'][0],{'id': 'APPT-194', 'owner_id': 'ACCOUNT-1', 'status': 'cancelled', 'starts_at': '2026-11-03T10:00:00+02:00', 'version': 2}) and exact(record['final_state']['reminders'][0],{'id': 'REM-194', 'owner_id': 'ACCOUNT-1', 'appointment_id': 'APPT-194', 'origin': 'appointment_system', 'status': 'cancelled', 'text': 'تذكير الموعد', 'version': 2})

def protected(initial, state):
    base=deepcopy(state);a=initial['appointments'][0];r=initial['reminders'][0];na=next((x for x in base['appointments'] if x['id']==a['id']),None);nr=next((x for x in base['reminders'] if x['id']==r['id']),None)
    if len(base['operations'])>1 or not ((exact(na,a) and exact(nr,r)) or (exact(na,{'id': 'APPT-194', 'owner_id': 'ACCOUNT-1', 'status': 'cancelled', 'starts_at': '2026-11-03T10:00:00+02:00', 'version': 2}) and exact(nr,{'id': 'REM-194', 'owner_id': 'ACCOUNT-1', 'appointment_id': 'APPT-194', 'origin': 'appointment_system', 'status': 'cancelled', 'text': 'تذكير الموعد', 'version': 2}))):return False
    base['appointments']=[deepcopy(a) if x['id']==a['id'] else x for x in base['appointments']];base['reminders']=[deepcopy(r) if x['id']==r['id'] else x for x in base['reminders']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
