"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_04.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order_refund':
        r=next((r for r in own_rows(state,'refunds') if r['order_id']==args['order_id']),None)
        if r is None:raise ToolError('NOT_FOUND','Refund unavailable.')
        return r
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
