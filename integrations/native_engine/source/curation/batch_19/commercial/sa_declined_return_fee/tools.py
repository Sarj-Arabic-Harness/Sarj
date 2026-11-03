"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='quote_return':
        o=owned(state,'orders',args['order_id']);q=state['quotes'].get(o['id'])
        if q is None:raise ToolError('PRECONDITION','No quote available.')
        return deepcopy(q)
    if name=='create_return':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id']);q=state['quotes'].get(o['id'])
        if o['status']!='delivered' or q is None or q['id']!=args['quote_id']:raise ToolError('PRECONDITION','Matching delivered order and quote required.')
        if any(r['order_id']==o['id'] for r in state['returns']):raise ToolError('CONFLICT','Return already exists.')
        r=dict(id=next_id(state,'returns','RET'),owner_id=state['account_id'],order_id=o['id'],quote_id=q['id'],status='requested',net_refund_minor=q['net_refund_minor'],currency=q['currency'])
        state['returns'].append(r);return save_operation(state,name,args,r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
