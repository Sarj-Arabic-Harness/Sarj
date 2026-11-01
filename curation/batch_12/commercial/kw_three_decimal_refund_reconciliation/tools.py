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
    if name=='get_currency':return deepcopy(state['currency'])
    if name in ['get_payment','list_refunds']:
        p=owned(state,'payments',args['payment_id'])
        if name=='get_payment':return deepcopy(p)
        return {'refunds':[deepcopy(r) for r in state['refunds'] if r['payment_id']==p['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
