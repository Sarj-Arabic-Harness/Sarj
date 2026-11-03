"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_09.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_refund':return deepcopy(owned(state,'refunds',args['refund_id']))
    if name in ['quote_refund','create_refund_request']:
        if name=='create_refund_request':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id'])
        if args['line_id']!=o['return_line_id']:raise ToolError('PRECONDITION','Wrong accepted return line.')
        allocation=[{'payment_id':'PAY-C','amount_minor':4000},{'payment_id':'PAY-G','amount_minor':2000}]
        if name=='quote_refund':return {'order_id':o['id'],'line_id':args['line_id'],'quote_version':1,'currency':'KWD','total_minor':6000,'refund_allocations':allocation,'projected_status':'pending','arrival_date':None}
        if args['quote_version']!=1:raise ToolError('CONFLICT','Quote version mismatch.')
        if not exact(sorted(args['refund_allocations'],key=lambda a:a['payment_id']),allocation):raise ToolError('PRECONDITION','Allocation differs from quote.')
        if any(r['order_id']==o['id'] and r['line_id']==args['line_id'] for r in state['refunds']):raise ToolError('CONFLICT','Refund already exists for this line.')
        row={'id':next_id(state,'refunds','RF'),'owner_id':state['account_id'],'order_id':o['id'],'line_id':args['line_id'],'currency':'KWD','total_minor':6000,'status':'pending','legs':[{**a,'status':'pending'} for a in allocation],'arrival_date':None};state['refunds'].append(row);save_operation(state,name,args,row);return row
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
