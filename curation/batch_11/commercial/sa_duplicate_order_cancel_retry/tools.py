"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_orders':return {'orders':own_rows(state,'orders')}
    if name in ['get_order','preview_cancellation','cancel_unpaid_order']:
        if name=='cancel_unpaid_order':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        if o['status']!='open' or o['payment_method']!='cash_on_delivery' or o['payment_status']!='unpaid' or o['fulfilled'] or o['reserved_stock'] or o['active_return']:raise ToolError('PRECONDITION','Order is not eligible for this unpaid-order cancellation.')
        if name=='preview_cancellation':return {'order_id':o['id'],'expected_version':o['version'],'fee_minor':0,'refund_created':False}
        if args['expected_version']!=o['version'] or args['fee_minor']!=0:raise ToolError('CONFLICT','Version or fee changed.')
        o['status']='cancelled_locally';o['version']+=1
        return save_operation(state,name,args,{'order_id':o['id'],'status':o['status'],'payment_status':'unpaid','refund_created':False,'fee_minor':0,'version':o['version']})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
