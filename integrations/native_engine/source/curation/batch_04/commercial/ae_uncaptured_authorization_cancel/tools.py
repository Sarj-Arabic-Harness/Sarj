"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_04.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_payment':return deepcopy(owned(state,'payments',args['payment_id']))
    if name=='cancel_uncaptured_order':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id']);p=owned(state,'payments',args['payment_id'])
        if o['payment_id']!=p['id'] or p['order_id']!=o['id']:raise ToolError('PRECONDITION','Payment does not belong to order.')
        if o['version']!=args['expected_order_version'] or p['version']!=args['expected_payment_version']:raise ToolError('CONFLICT','Read current versions.')
        if o['shipped'] or o['status']!='awaiting_capture' or p['status']!='requires_capture' or p['captured_minor']!=0:raise ToolError('PRECONDITION','Only unshipped, uncaptured orders can use this cancellation.')
        o.update(status='cancelled',version=o['version']+1);p.update(status='cancelled',version=p['version']+1)
        result={'order_id':o['id'],'order_status':o['status'],'payment_id':p['id'],'payment_status':p['status'],'captured_minor':0,'refund_created':False,'bank_release_confirmed':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
