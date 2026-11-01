"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_17.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_order','get_tracking','get_delivery_proof']:
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        rows=state['tracking'] if name=='get_tracking' else state['proofs']
        return deepcopy(next(r for r in rows if r['shipment_id']==o['shipment_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
