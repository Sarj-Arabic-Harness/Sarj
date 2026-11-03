"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_17.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_print_request','list_versions','get_review']:
        r=owned(state,'print_requests',args['request_id'])
        if name=='get_print_request':return deepcopy(r)
        if name=='list_versions':return {'versions':deepcopy(state['versions'][r['id']])}
        return deepcopy(next(x for x in state['reviews'] if x['request_id']==r['id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
