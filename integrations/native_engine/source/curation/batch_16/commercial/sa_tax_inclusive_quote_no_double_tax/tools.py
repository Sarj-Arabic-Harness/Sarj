"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_16.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_quote','get_tax_breakdown']:
        q=owned(state,'quotes',args['quote_id'])
        if name=='get_quote':return deepcopy(q)
        return deepcopy(next(r for r in state['tax_breakdowns'] if r['quote_id']==q['id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
