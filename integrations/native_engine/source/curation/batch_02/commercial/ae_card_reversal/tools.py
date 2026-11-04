"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_02.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_payment_for_order':
        p=next((r for r in state['payments'] if r['order_id']==args['order_id'] and r['owner_id']==state['account_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Payment unavailable.')
        return deepcopy(p)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
