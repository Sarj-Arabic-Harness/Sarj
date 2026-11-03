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
    if name=='get_subscription':return deepcopy(owned(state,'subscriptions',args['subscription_id']))
    if name in ['get_invoice','get_applied_credit']:
        i=owned(state,'invoices',args['invoice_id'])
        if name=='get_invoice':return deepcopy(i)
        return deepcopy(next(r for r in state['balance_entries'] if r['invoice_id']==i['id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
