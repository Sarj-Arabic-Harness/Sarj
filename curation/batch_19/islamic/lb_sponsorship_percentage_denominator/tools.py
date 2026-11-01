"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_project_summary':
        p=next((x for x in state['projects'] if x['id']==args['project_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Unknown public project.')
        return deepcopy(p)
    if name=='get_own_contribution':
        p=next((x for x in own_rows(state,'contributions') if x['project_id']==args['project_id']),None)
        if p is None:raise ToolError('NOT_FOUND','Own contribution unavailable.')
        return p
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
