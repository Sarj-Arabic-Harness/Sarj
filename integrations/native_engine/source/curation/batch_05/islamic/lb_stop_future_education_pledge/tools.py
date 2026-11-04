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
    if name=='get_plan':
        p=owned(state,'plans',args['plan_id']);return {'plan':deepcopy(p),'installments':[deepcopy(i) for i in state['installments'] if i['plan_id']==p['id']]}
    if name=='stop_future_plan':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'plans',args['plan_id'])
        if p['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current plan version.')
        if p['status']!='active' or not args['cancel_future'] or args['refund_past']:raise ToolError('PRECONDITION','Only stop future installments without past refunds.')
        cancelled=[]
        for i in state['installments']:
            if i['plan_id']==p['id'] and i['status']=='scheduled' and i['date']>'2026-10-31':i['status']='cancelled';cancelled.append(i['id'])
        p['status']='stopped';p['version']+=1
        result={'plan_id':p['id'],'status':p['status'],'version':p['version'],'cancelled_installments':cancelled,'refund_created':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
