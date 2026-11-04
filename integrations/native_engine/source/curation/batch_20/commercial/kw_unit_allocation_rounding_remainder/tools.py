"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_20.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_payment','get_unit_allocations','list_refunds']:
        p=owned(state,'payments',args['payment_id'])
        if name=='get_payment':return deepcopy(p)
        if name=='get_unit_allocations':return {'units':deepcopy(state['allocations'][p['id']])}
        return {'refunds':deepcopy(state['refunds'][p['id']])}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
