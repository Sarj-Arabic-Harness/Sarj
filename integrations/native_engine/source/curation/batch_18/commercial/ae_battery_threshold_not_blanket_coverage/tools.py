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
    if name in ['get_device','get_device_plan','get_battery_report']:
        d=owned(state,'devices',args['device_id'])
        if name=='get_device':return deepcopy(d)
        coll,key=('plans','plan_id') if name=='get_device_plan' else ('reports','battery_report_id')
        return deepcopy(next(r for r in state[coll] if r['id']==d[key]))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
