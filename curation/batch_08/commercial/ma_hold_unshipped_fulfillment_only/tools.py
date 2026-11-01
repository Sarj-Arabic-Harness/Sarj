"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_08.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='list_fulfillments':
        o=owned(state,'orders',args['order_id']);return {'fulfillments':[deepcopy(f) for f in state['fulfillments'] if f['order_id']==o['id']]}
    if name=='hold_fulfillment':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id']);f=next((f for f in state['fulfillments'] if f['id']==args['fulfillment_id'] and f['order_id']==o['id']),None)
        if f is None:raise ToolError('NOT_FOUND','Group not available for this owned order.')
        if f['version']!=args['expected_version']:raise ToolError('CONFLICT','Version changed.')
        if f['status']!='open':raise ToolError('PRECONDITION','Only an unshipped open group can be held.')
        f['status']='on_hold';f['version']+=1
        return save_operation(state,name,args,{'fulfillment_id':f['id'],'status':f['status'],'version':f['version'],'cancelled':False,'refund_created':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
