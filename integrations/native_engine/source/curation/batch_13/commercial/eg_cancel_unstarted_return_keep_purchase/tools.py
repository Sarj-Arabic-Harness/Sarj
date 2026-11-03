"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_13.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_return':return deepcopy(owned(state,'returns',args['return_id']))
    if name=='cancel_unstarted_return':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'returns',args['return_id']);o=owned(state,'orders',r['order_id'])
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale return version.')
        if r['status']!='open' or any(r[k] for k in ['carrier_handover','inspection_started','refund_issued']) or r['label_status']!='unused_active':raise ToolError('PRECONDITION','Return has begun processing or its label is not unused.')
        if o['status']!='fulfilled' or o['payment_status']!='paid':raise ToolError('PRECONDITION','Original purchase status conflicts.')
        r.update(status='cancelled_locally',label_status='revoked',version=r['version']+1)
        return save_operation(state,name,args,deepcopy(r))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
