"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_12.support import common_checks, exact

def outcome(record):
    rows=record['final_state']['reminders']
    return len(rows)==1 and all(exact(rows[0].get(k),v) for k,v in {'appointment_id': 'APT-114', 'appointment_version': 2, 'fire_at_utc': '2026-11-03T11:30:00+00:00', 'title': 'موعد خاص', 'private': True, 'status': 'scheduled_locally'}.items())

def protected(initial, state):
    base=deepcopy(state);a=base['appointments'][0];old=initial['appointments'][0];new={**old,'start_utc':'2026-11-03T12:00:00+00:00','cairo_time':'2026-11-03 14:00','version':2}
    if not (exact(a,old) or exact(a,new)):return False
    rows=base['reminders']
    if len(rows)>1 or len(base['operations'])>1:return False
    if rows and (not exact(a,new) or not all(exact(rows[0].get(k),v) for k,v in {'owner_id':'ACCOUNT-1','appointment_id':'APT-114','appointment_version':2,'fire_at_utc':'2026-11-03T11:30:00+00:00','title':'موعد خاص','private':True,'status':'scheduled_locally'}.items())):return False
    base['appointments'][0]=deepcopy(old);base['reminders']=[];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
