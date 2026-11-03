"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_02.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name == 'get_donation': return deepcopy(owned(state,'donations',args['donation_id']))
    if name == 'read_receipt': return deepcopy(owned(state,'receipts',args['receipt_id']))
    if name == 'list_reviews': return {'reviews':own_rows(state,'reviews')}
    if name == 'create_donation_review':
        old=old_operation(state,name,args)
        if old is not None: return old
        d=owned(state,'donations',args['donation_id']); r=owned(state,'receipts',args['receipt_id'])
        elapsed=(date.fromisoformat(state['today'])-date.fromisoformat(d['paid_on'])).days
        if not 0 <= elapsed <= 5 or d['category'] in ['furijat','tayssarat','qitaf','loyalty']:
            raise ToolError('PRECONDITION','Review window/category does not permit this fixture request.')
        if r['donation_id'] != d['id'] or not r['verified'] or args['requested_amount_minor'] > d['amount_minor']:
            raise ToolError('PRECONDITION','Receipt/amount mismatch.')
        if any(x['donation_id']==d['id'] for x in state['reviews']):
            raise ToolError('CONFLICT','A review already exists for this donation.')
        row={'id':next_id(state,'reviews','REV'),'owner_id':state['account_id'],'donation_id':d['id'],'requested_amount_minor':args['requested_amount_minor'],'reason':args['reason'],'receipt_id':r['id'],'status':'local_review_queued','refund_issued':False}
        state['reviews'].append(row)
        return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
