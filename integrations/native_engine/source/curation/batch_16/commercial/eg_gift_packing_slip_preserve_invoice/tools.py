"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_16.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_order','get_invoice']:
        r=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(r)
        return deepcopy(next(x for x in state['invoices'] if x['id']==r['invoice_id']))
    if name in ['get_packing_slip','update_packing_slip']:
        if name=='update_packing_slip':
            old=old_operation(state,name,args)
            if old is not None:return old
        s=owned(state,'packing_slips',args['slip_id'])
        if name=='get_packing_slip':return deepcopy(s)
        order=owned(state,'orders',s['order_id'])
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Packing slip changed.')
        if order['status']!='not_shipped':raise ToolError('PRECONDITION','Cannot edit this local slip after shipment.')
        s.update(include_prices=args['include_prices'],gift_message=args['gift_message'],version=s['version']+1)
        return save_operation(state,name,args,deepcopy(s))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
