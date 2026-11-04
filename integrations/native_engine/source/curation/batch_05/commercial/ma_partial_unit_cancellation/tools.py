"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_05.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name in ['quote_partial_cancel','cancel_unfulfilled_units']:
        if name=='cancel_unfulfilled_units':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id']);line=next((x for x in o['lines'] if x['id']==args['line_id']),None)
        if line is None:raise ToolError('NOT_FOUND','Line not in owned order.')
        remaining=line['ordered']-line['fulfilled']-line['cancelled'];q=args['quantity']
        if q>remaining:raise ToolError('PRECONDITION','Cannot cancel fulfilled or already cancelled units.')
        amount=q*line['unit_paid_minor']
        if name=='quote_partial_cancel':return {'order_id':o['id'],'line_id':line['id'],'quantity':q,'credit_minor':amount,'currency':o['currency'],'expected_version':o['version']}
        if o['version']!=args['expected_version']:raise ToolError('CONFLICT','Quote changed; read and obtain fresh approval.')
        line['cancelled']+=q;o['version']+=1
        state['credits'].append({'id':next_id(state,'credits','CREDIT'),'owner_id':state['account_id'],'order_id':o['id'],'line_id':line['id'],'quantity':q,'amount_minor':amount,'currency':o['currency'],'status':'eligible_locally'})
        result={'order_id':o['id'],'line_id':line['id'],'cancelled_quantity':q,'remaining_unfulfilled':remaining-q,'credit_minor':amount,'currency':o['currency'],'version':o['version'],'refund_issued':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
