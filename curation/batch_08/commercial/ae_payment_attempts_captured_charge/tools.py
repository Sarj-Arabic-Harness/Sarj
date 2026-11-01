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
    if name in ['get_order','list_payment_attempts','list_captured_charges']:
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        if name=='list_payment_attempts':return {'attempts':[deepcopy(r) for r in state['payment_attempts'] if r['order_id']==o['id']]}
        return {'charges':[deepcopy(r) for r in state['charges'] if r['order_id']==o['id'] and r['status']=='captured']}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
