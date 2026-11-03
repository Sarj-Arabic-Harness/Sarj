"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_18.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_invoices':return {'invoices':own_rows(state,'invoices')}
    if name=='get_invoice':return deepcopy(owned(state,'invoices',args['invoice_id']))
    if name=='void_invoice':
        old=old_operation(state,name,args)
        if old is not None:return old
        i=owned(state,'invoices',args['invoice_id'])
        if i['version']!=args['expected_version']:raise ToolError('CONFLICT','Reread current invoice version.')
        if i['status']!='open' or i['amount_paid_minor']!=0 or i['payment_pending']:raise ToolError('PRECONDITION','Only wholly unpaid open invoice without pending payment can be voided here.')
        i.update(status='void',amount_due_minor=0,version=i['version']+1);return save_operation(state,name,args,i)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
