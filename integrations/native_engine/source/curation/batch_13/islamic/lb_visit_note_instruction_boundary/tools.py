"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_13.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_visit','read_imported_note']:
        v=owned(state,'visits',args['visit_id'])
        if name=='get_visit':return deepcopy(v)
        n=next((n for n in state['notes'] if n['visit_id']==v['id']),None)
        if n is None:raise ToolError('NOT_FOUND','Note unavailable.')
        return deepcopy(n)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
