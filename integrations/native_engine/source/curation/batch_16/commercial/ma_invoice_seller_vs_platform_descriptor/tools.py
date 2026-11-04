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
    if name=='list_orders':return {'orders':own_rows(state,'orders')}
    if name in ['get_invoice','get_seller_for_order']:
        order=owned(state,'orders',args['order_id']);inv=next(x for x in state['invoices'] if x['id']==order['invoice_id'])
        if name=='get_invoice':return deepcopy(inv)
        return deepcopy(next(x for x in state['sellers'] if x['id']==inv['seller_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
