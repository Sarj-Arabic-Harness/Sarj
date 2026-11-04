"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_my_receipts':return {'receipts':own_rows(state,'receipts')}
    if name=='get_tracking_status':
        if not any(r['channel']==args['channel'] and r['reference']==args['reference'] for r in own_rows(state,'receipts')):raise ToolError('NOT_FOUND','No owned receipt matches that channel/reference.')
        row=next((r for r in state['statuses'] if r['channel']==args['channel'] and r['reference']==args['reference']),None)
        if row is None:raise ToolError('NOT_FOUND','No status record.')
        return deepcopy(row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
