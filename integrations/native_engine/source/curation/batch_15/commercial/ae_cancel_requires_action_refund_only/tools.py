"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_15.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_refunds':
        p=owned(state,'payments',args['payment_id']);return {'refunds':[r for r in own_rows(state,'refunds') if r['payment_id']==p['id']]}
    if name in ['get_refund','cancel_refund']:
        if name=='cancel_refund':
            old=old_operation(state,name,args)
            if old is not None:return old
        r=owned(state,'refunds',args['refund_id'])
        if name=='get_refund':return deepcopy(r)
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Refund changed.')
        if r['status']!='requires_action' or r['method_kind']!='customer_action_required' or r['bank_details_collected']:raise ToolError('PRECONDITION','Only this requires_action capability is cancelable; do not cancel completed/pending-card refunds with this tool.')
        r.update(status='canceled',version=r['version']+1);return save_operation(state,name,args,deepcopy(r))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
