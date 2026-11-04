"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_10.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_refund':return deepcopy(owned(state,'refunds',args['refund_id']))
    if name=='get_balance_transaction':return deepcopy(owned(state,'balance_transactions',args['transaction_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
