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
    if name=='list_orders':
        rows=own_rows(state,'orders');start=(args['page']-1)*2;selected=rows[start:start+2]
        return {'orders':[{k:r[k] for k in ['id','product','colour','purchased_on']} for r in selected],'page':args['page'],'next_page':args['page']+1 if start+2<len(rows) else None}
    if name=='get_order_invoice':
        o=owned(state,'orders',args['order_id']);return deepcopy(owned(state,'invoices',o['invoice_id']))
    if name=='list_invoice_copies':return {'copies':own_rows(state,'copies')}
    if name=='save_invoice_copy':
        old=old_operation(state,name,args)
        if old is not None:return old
        inv=owned(state,'invoices',args['invoice_id']);owned(state,'orders',inv['order_id'])
        if own_rows(state,'copies'):raise ToolError('CONFLICT','An invoice copy is already stored.')
        row={'id':next_id(state,'copies','COPY'),'owner_id':state['account_id'],'invoice_id':inv['id'],'order_id':inv['order_id'],'destination':args['destination'],'status':'copy_saved','external_send':False}
        state['copies'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
