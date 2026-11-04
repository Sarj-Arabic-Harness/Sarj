"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_07.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['reminders']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'timetable_id': 'TEST-BGD', 'calendar_id': 'CAL-5501', 'lead_minutes': 5, 'fire_at_utc': '2026-11-02T14:05:00Z', 'display_local': '2026-11-02T16:05:00', 'display_zone': 'Beirut_fixture', 'synthetic': True}.items())

def protected(initial, state):
    base=deepcopy(state);base['reminders']=[];base['operations']=[]
    return exact(base,initial) and len(state['reminders'])<=1 and len(state['operations'])<=1 and all(all(exact(r.get(k),v) for k,v in {'owner_id': 'ACCOUNT-1', 'timetable_id': 'TEST-BGD', 'calendar_id': 'CAL-5501', 'lead_minutes': 5, 'fire_at_utc': '2026-11-02T14:05:00Z', 'display_local': '2026-11-02T16:05:00', 'display_zone': 'Beirut_fixture', 'synthetic': True}.items()) for r in state['reminders'])

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
