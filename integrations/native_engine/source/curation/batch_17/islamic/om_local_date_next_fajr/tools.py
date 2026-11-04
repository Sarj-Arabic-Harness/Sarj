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
    if name=='get_clock':return deepcopy(state['clock'])
    if name=='get_city_settings':return deepcopy(state['settings'])
    if name=='get_calendar_day':
        row=next((r for r in state['calendar_days'] if r['city']==args['city'] and r['local_date']==args['local_date']),None)
        if row is None:raise ToolError('NOT_FOUND','No stored test day.')
        return deepcopy(row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
