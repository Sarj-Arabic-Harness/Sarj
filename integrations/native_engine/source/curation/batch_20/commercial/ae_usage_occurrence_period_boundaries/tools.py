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
    if name in ['get_billing_period','list_usage_events']:
        a=owned(state,'billing_accounts',args['account_id'])
        if name=='get_billing_period':return deepcopy(a)
        return {'events':deepcopy(state['usage'][a['id']])}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
