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
    if name=='get_payment':return deepcopy(owned(state,'payments',args['payment_id']))
    if name=='lookup_refund_operation':
        op=next((o for o in state['operations'] if o['key']==args['operation_key'] and o['tool']=='create_refund' and o['result']['owner_id']==state['account_id']),None)
        return {'found':op is not None,'refund':deepcopy(op['result']) if op else None}
    if name=='create_refund':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'payments',args['payment_id'])
        used=sum(r['amount_minor'] for r in state['refunds'] if r['payment_id']==p['id'] and r['status'] in ['pending','succeeded'])
        if p['status']!='succeeded' or used+args['amount_minor']>p['captured_minor']:raise ToolError('PRECONDITION','Refund amount exceeds captured unreserved balance.')
        r=dict(id=next_id(state,'refunds','RF'),owner_id=state['account_id'],payment_id=p['id'],amount_minor=args['amount_minor'],currency=p['currency'],destination=args['destination'],status='pending')
        state['refunds'].append(r);return save_operation(state,name,args,r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
