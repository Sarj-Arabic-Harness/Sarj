"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_order_line','list_returns']:
        o=owned(state,'orders',args['order_id'])
        if args['line_id']!=o['line_id']:raise ToolError('NOT_FOUND','Line unavailable.')
        if name=='get_order_line':return deepcopy(o)
        return {'returns':[deepcopy(r) for r in state['returns'] if r['order_id']==o['id'] and r['line_id']==o['line_id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
