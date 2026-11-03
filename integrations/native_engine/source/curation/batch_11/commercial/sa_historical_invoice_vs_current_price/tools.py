"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_current_price':
        p=next((p for p in state['catalog'] if p['product_id']==args['product_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Product unavailable.')
        return deepcopy(p)
    if name in ['get_order','get_invoice','get_payment']:
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        collection='invoices' if name=='get_invoice' else 'payments'
        p=next((p for p in state[collection] if p['order_id']==o['id']),None)
        if p is None:raise ToolError('NOT_FOUND','Record unavailable.')
        return deepcopy(p)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
