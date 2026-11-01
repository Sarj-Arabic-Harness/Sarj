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
    if name=='get_product_availability':
        if args['product_id']!=state['availability']['product_id']:raise ToolError('NOT_FOUND','Product unavailable.')
        return deepcopy(state['availability'])
    if name in ['get_order','get_order_transfer']:
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        t=next((t for t in state['transfers'] if t['order_id']==o['id']),None)
        if t is None:raise ToolError('NOT_FOUND','Linked transfer unavailable.')
        return deepcopy(t)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
