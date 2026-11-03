"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_open_invoices':return {'invoices':[r for r in own_rows(state,'invoices') if r['status']=='open']}
    if name=='get_payment':return deepcopy(owned(state,'payments',args['payment_id']))
    if name=='get_invoice':return deepcopy(owned(state,'invoices',args['invoice_id']))
    if name=='apply_payment':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'payments',args['payment_id']);i=owned(state,'invoices',args['invoice_id'])
        if p['version']!=args['payment_version'] or i['version']!=args['invoice_version']:raise ToolError('CONFLICT','Stale payment or invoice.')
        if p['status']!='unapplied' or p['applied_invoice_id'] is not None or i['status']!='open' or p['invoice_reference']!=i['id'] or p['currency']!=i['currency'] or p['received_minor']!=i['due_minor']:raise ToolError('PRECONDITION','Unapplied payment, exact reference/currency/outstanding amount required.')
        i.update(due_minor=0,status='paid',version=i['version']+1);p.update(status='applied',applied_invoice_id=i['id'],version=p['version']+1)
        return save_operation(state,name,args,{'invoice':i,'payment':p})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
