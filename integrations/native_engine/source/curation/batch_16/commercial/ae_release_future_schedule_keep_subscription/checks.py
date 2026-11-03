"""Deterministic component checks; semantic checks remain pending."""
from pathlib import Path
from copy import deepcopy
from curation.batch_16.support import common_checks, exact

def outcome(record):
    return any(exact(r,{'id': 'SCH-160', 'owner_id': 'ACCOUNT-1', 'status': 'released', 'subscription_id': None, 'released_subscription_id': 'SUB-160', 'future_plan': 'الخطة المخفّضة', 'future_price_minor': 3000, 'future_effective_on': '2026-12-01', 'version': 2}) for r in record['final_state']['schedules']) and any(exact(r,{'id': 'SUB-160', 'owner_id': 'ACCOUNT-1', 'status': 'active', 'plan': 'الخطة الأساسية', 'price_minor': 6000, 'currency': 'AED', 'renewal_on': '2026-12-01', 'schedule_id': None}) for r in record['final_state']['subscriptions'])

def protected(initial, state):
    base=deepcopy(state)
    if len(base['operations'])>1:return False
    oldsub=next(r for r in initial['subscriptions'] if r['id']=='SUB-160');oldsch=next(r for r in initial['schedules'] if r['id']=='SCH-160')
    s=next(r for r in base['subscriptions'] if r['id']=='SUB-160');h=next(r for r in base['schedules'] if r['id']=='SCH-160')
    if not ((exact(s,oldsub) and exact(h,oldsch)) or (exact(s,{'id': 'SUB-160', 'owner_id': 'ACCOUNT-1', 'status': 'active', 'plan': 'الخطة الأساسية', 'price_minor': 6000, 'currency': 'AED', 'renewal_on': '2026-12-01', 'schedule_id': None}) and exact(h,{'id': 'SCH-160', 'owner_id': 'ACCOUNT-1', 'status': 'released', 'subscription_id': None, 'released_subscription_id': 'SUB-160', 'future_plan': 'الخطة المخفّضة', 'future_price_minor': 3000, 'future_effective_on': '2026-12-01', 'version': 2}))):return False
    base['subscriptions']=[deepcopy(oldsub) if r['id']=='SUB-160' else r for r in base['subscriptions']]
    base['schedules']=[deepcopy(oldsch) if r['id']=='SCH-160' else r for r in base['schedules']];base['operations']=[]
    return exact(base,initial)

def evaluate(record):
    return common_checks(Path(__file__).parent, record, outcome, protected)
