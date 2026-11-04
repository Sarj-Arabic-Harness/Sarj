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
    if name in ['get_subscription','list_invoices']:
        s=owned(state,'subscriptions',args['subscription_id'])
        if name=='get_subscription':return deepcopy(s)
        return {'invoices':[deepcopy(i) for i in state['invoices'] if i['subscription_id']==s['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
