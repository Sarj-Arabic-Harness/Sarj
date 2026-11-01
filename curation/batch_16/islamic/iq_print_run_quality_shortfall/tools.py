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
    if name in ['get_print_request','get_press_log','get_quality_report']:
        r=owned(state,'print_requests',args['request_id'])
        if name=='get_print_request':return deepcopy(r)
        collection='press_logs' if name=='get_press_log' else 'quality_reports'
        return deepcopy(next(x for x in state[collection] if x['request_id']==r['id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
