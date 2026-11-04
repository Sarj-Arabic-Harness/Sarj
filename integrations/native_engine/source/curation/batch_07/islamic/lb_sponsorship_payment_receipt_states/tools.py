"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_pledge':return deepcopy(owned(state,'pledges',args['pledge_id']))
    if name in ['list_installments','list_receipts']:
        owned(state,'pledges',args['pledge_id']);payments=[p for p in state['installments'] if p['pledge_id']==args['pledge_id']]
        if name=='list_installments':return {'installments':deepcopy(payments)}
        return {'receipts':[deepcopy(r) for r in state['receipts'] if r['payment_id'] in {p['id'] for p in payments}]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
