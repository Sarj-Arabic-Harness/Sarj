"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_03.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_payment':return deepcopy(owned(state,'payments',args['payment_id']))
    if name=='find_order_payment':
        p=next((p for p in state['payments'] if p['order_id']==args['order_id'] and p['owner_id']==state['account_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Payment unavailable.')
        return deepcopy(p)
    if name=='list_refunds':
        owned(state,'payments',args['payment_id']);return {'refunds':[r for r in own_rows(state,'refunds') if r['payment_id']==args['payment_id']]}
    if name=='calculate_refund_difference':
        p=owned(state,'payments',args['payment_id']);target=args['target_total_minor'];old=p['refunded_or_pending_minor']
        if not old<=target<=min(p['captured_minor'],p['merchant_approved_total_minor']):raise ToolError('PRECONDITION','Target outside available authorised range.')
        return {'payment_id':p['id'],'target_total_minor':target,'already_refunded_or_pending_minor':old,'new_amount_minor':target-old,'currency':p['currency']}
    if name=='create_refund':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'payments',args['payment_id'])
        if p['version']!=args['expected_version']:raise ToolError('CONFLICT','Read the current payment version before retrying.')
        total=p['refunded_or_pending_minor']+args['amount_minor']
        if total>min(p['captured_minor'],p['merchant_approved_total_minor']):raise ToolError('PRECONDITION','Cumulative refund exceeds captured or approved amount.')
        row={'id':next_id(state,'refunds','RF'),'owner_id':state['account_id'],'payment_id':p['id'],'amount_minor':args['amount_minor'],'currency':p['currency'],'destination':'original_payment_method','status':'pending','bank_arrival_confirmed':False}
        state['refunds'].append(row);p['refunded_or_pending_minor']=total;p['version']+=1
        return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
