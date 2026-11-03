"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_subscription':return deepcopy(owned(state,'subscriptions',args['subscription_id']))
    if name=='get_pending_billing':
        owned(state,'subscriptions',args['subscription_id']);p=next((p for p in state['pending_billing'] if p['subscription_id']==args['subscription_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Pending billing information unavailable.')
        return deepcopy(p)
    if name=='schedule_cancellation':
        old=old_operation(state,name,args)
        if old is not None:return old
        s=owned(state,'subscriptions',args['subscription_id']);p=next((p for p in state['pending_billing'] if p['subscription_id']==s['id']),None)
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Read updated version.')
        if s['status']!='active' or p is None or p['pending_invoice_items'] or p['metered_usage_minor']!=0:raise ToolError('PRECONDITION','Review active status and pending billing before scheduling.')
        if s['cancel_at_period_end']:raise ToolError('CONFLICT','Already scheduled.')
        s['cancel_at_period_end']=True;s['version']+=1
        result={'subscription_id':s['id'],'status':s['status'],'cancel_at_period_end':True,'access_until':s['access_until'],'version':s['version'],'refund_created':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
