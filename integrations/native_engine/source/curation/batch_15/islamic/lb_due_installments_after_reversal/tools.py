"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_15.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_plan','list_ledger']:
        p=owned(state,'plans',args['plan_id'])
        if name=='get_plan':return deepcopy(p)
        return {'entries':[deepcopy(x) for x in state['ledger'] if x['plan_id']==p['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
