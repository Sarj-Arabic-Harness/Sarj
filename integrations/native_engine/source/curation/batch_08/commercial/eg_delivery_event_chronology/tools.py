"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_08.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_parcel','list_tracking_events']:
        p=owned(state,'parcels',args['parcel_id'])
        if name=='get_parcel':return deepcopy(p)
        return {'events':[deepcopy(e) for e in state['tracking_events'] if e['parcel_id']==p['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
