"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_12.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_sponsorships':return {'sponsorships':own_rows(state,'sponsorships')}
    if name=='get_receipt':
        p=owned(state,'payments',args['payment_id']);used=sum(x['amount_minor'] for x in state['allocations'] if x['payment_id']==p['id'])
        return {'payment':deepcopy(p),'remaining_minor':p['amount_minor']-used}
    if name=='get_due':
        s=owned(state,'sponsorships',args['sponsorship_id']);d=next((d for d in state['dues'] if d['sponsorship_id']==s['id'] and d['month']==args['month']),None)
        if d is None:raise ToolError('NOT_FOUND','Monthly due unavailable.')
        return deepcopy(d)
    if name=='allocate_receipt':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'payments',args['payment_id']);s=owned(state,'sponsorships',args['sponsorship_id']);d=next((d for d in state['dues'] if d['sponsorship_id']==s['id'] and d['month']==args['month']),None)
        used=sum(x['amount_minor'] for x in state['allocations'] if x['payment_id']==p['id'])
        if p['status']!='received' or p['currency']!=s['currency'] or d is None or args['amount_minor']!=d['amount_minor'] or used+args['amount_minor']>p['amount_minor']:raise ToolError('PRECONDITION','Due, currency or available receipt amount does not match.')
        if any(x['sponsorship_id']==s['id'] and x['month']==args['month'] for x in state['allocations']):raise ToolError('CONFLICT','Month already allocated.')
        row={'id':next_id(state,'allocations','ALLOC'),'owner_id':state['account_id'],'payment_id':p['id'],'sponsorship_id':s['id'],'month':args['month'],'amount_minor':args['amount_minor']};state['allocations'].append(row)
        return save_operation(state,name,args,{'allocation_id':row['id'],**{k:row[k] for k in ['payment_id','sponsorship_id','month','amount_minor']},'remaining_minor':p['amount_minor']-used-args['amount_minor'],'new_charge':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
