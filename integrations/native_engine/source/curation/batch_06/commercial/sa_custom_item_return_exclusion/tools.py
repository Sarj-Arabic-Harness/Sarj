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
    if name=='list_my_items':
        rows=[r for r in own_rows(state,'items') if r['order_id']==args['order_id']]
        if not rows:raise ToolError('NOT_FOUND','No owned order items.')
        return {'items':rows}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
