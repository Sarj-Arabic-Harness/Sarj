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
    if name=='get_repair':return deepcopy(owned(state,'repairs',args['repair_id']))
    if name=='get_quote':return deepcopy(owned(state,'quotes',args['quote_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
