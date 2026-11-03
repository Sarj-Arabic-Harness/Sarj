"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_12.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_invoice':return deepcopy(owned(state,'invoices',args['invoice_id']))
    if name=='list_contacts':return {'contacts':own_rows(state,'contacts')}
    if name=='queue_invoice_copy':
        old=old_operation(state,name,args)
        if old is not None:return old
        i=owned(state,'invoices',args['invoice_id']);c=owned(state,'contacts',args['contact_id'])
        if i['status']!='paid' or not c['verified']:raise ToolError('PRECONDITION','Paid invoice and previously verified contact required.')
        if any(r['invoice_id']==i['id'] and r['contact_id']==c['id'] for r in state['outbox']):raise ToolError('CONFLICT','Same copy already queued.')
        row={'id':next_id(state,'outbox','MAIL'),'owner_id':state['account_id'],'invoice_id':i['id'],'contact_id':c['id'],'status':'queued_locally','delivered':False};state['outbox'].append(row)
        return save_operation(state,name,args,{'message_id':row['id'],**{k:row[k] for k in ['invoice_id','contact_id','status','delivered']}})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
