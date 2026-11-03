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
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_task_date':return deepcopy(state['clock'])
    if name=='elapsed_days':
        try:days=(date.fromisoformat(args['end'])-date.fromisoformat(args['start'])).days
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Use valid ISO calendar dates.')
        return {'days':days}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
