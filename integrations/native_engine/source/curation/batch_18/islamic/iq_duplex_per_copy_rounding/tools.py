"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_18.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_print_job','get_job_stock']:
        j=owned(state,'jobs',args['job_id'])
        if name=='get_print_job':return deepcopy(j)
        return deepcopy(next(r for r in state['stocks'] if r['id']==j['stock_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
