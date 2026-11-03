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
    if name=='get_weight_rule':return deepcopy(state['weight_rule'])
    if name in ['get_shipment','list_parcels']:
        s=owned(state,'shipments',args['shipment_id'])
        if name=='get_shipment':return deepcopy(s)
        return {'parcels':deepcopy(state['parcels'][s['id']])}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
