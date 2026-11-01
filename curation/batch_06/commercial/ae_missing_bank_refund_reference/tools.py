"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_06.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_refund':return deepcopy(owned(state,'refunds',args['refund_id']))
    if name=='get_bank_reference':
        owned(state,'refunds',args['refund_id'])
        r=next((r for r in state['bank_references'] if r['refund_id']==args['refund_id']),None)
        if r is None:raise ToolError('NOT_FOUND','No stored bank-reference entry.')
        return deepcopy(r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
