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
    if name=='get_return':return deepcopy(owned(state,'returns',args['return_id']))
    if name=='get_inspection':return deepcopy(owned(state,'inspections',args['inspection_id']))
    if name=='list_my_refund_drafts':return {'drafts':own_rows(state,'refund_drafts')}
    if name=='save_refund_draft':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'returns',args['return_id']);i=owned(state,'inspections',r['inspection_id'])
        if i['version']!=args['inspection_version']:raise ToolError('CONFLICT','Inspection changed; read and reapprove.')
        if i['status']!='complete' or args['quantity']>i['accepted_quantity'] or args['amount_minor']!=args['quantity']*r['unit_paid_minor'] or args['currency']!=r['currency']:raise ToolError('PRECONDITION','Use only inspected accepted quantity and recorded net price.')
        if any(d['return_id']==r['id'] for d in own_rows(state,'refund_drafts')):raise ToolError('CONFLICT','Draft already exists.')
        result={'id':next_id(state,'refund_drafts','REFUNDDRAFT'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'draft_only','payment_issued':False}
        state['refund_drafts'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
