"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_10.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_repair','get_repair_timeline']:
        r=owned(state,'repairs',args['repair_id'])
        if name=='get_repair':return deepcopy(r)
        row=next((x for x in state['timelines'] if x['repair_id']==r['id']),None)
        if row is None:raise ToolError('NOT_FOUND','Timeline unavailable.')
        return deepcopy(row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
