"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_20.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='list_variants':return {'variants':deepcopy(state['variants'])}
    if name=='quote_swap':
        o=owned(state,'orders',args['order_id']);q=state['quotes'].get(args['to_sku'])
        if q is None or q['order_id']!=o['id']:raise ToolError('PRECONDITION','No matching quote.')
        return deepcopy(q)
    if name=='apply_swap':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id']);q=state['quotes'].get(args['to_sku'])
        if o['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale order.')
        if q is None or q['quote_id']!=args['quote_id'] or q['order_id']!=o['id'] or q['order_version']!=o['version'] or q['from_sku']!=o['sku'] or o['status']!='unfulfilled' or o['quantity']!=1:raise ToolError('PRECONDITION','Matching current unfulfilled single-unit quote required.')
        oldv=next(v for v in state['variants'] if v['id']==o['sku']);newv=next(v for v in state['variants'] if v['id']==args['to_sku'])
        if newv['available']<1 or newv['price_minor']!=o['unit_price_minor'] or q['balance_due_minor']!=0:raise ToolError('PRECONDITION','Available equal-price item required.')
        oldv['available']+=1;newv['available']-=1;o.update(sku=newv['id'],version=o['version']+1)
        return save_operation(state,name,args,o)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
