"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_payment','get_refund']:
        p=owned(state,'payments',args['payment_id'])
        if name=='get_payment':return deepcopy(p)
        r=next((r for r in state['refunds'] if r['payment_id']==p['id']),None)
        if r is None:raise ToolError('NOT_FOUND','Refund unavailable.')
        return deepcopy(r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
