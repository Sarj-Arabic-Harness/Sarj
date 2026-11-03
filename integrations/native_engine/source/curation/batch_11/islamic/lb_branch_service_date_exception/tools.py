"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_branches':return {'branches':deepcopy(state['branches'])}
    if name=='get_branch_calendar':
        if not any(b['id']==args['branch_id'] for b in state['branches']):raise ToolError('NOT_FOUND','Branch unavailable.')
        return {'branch_id':args['branch_id'],'days':[deepcopy(d) for d in state['calendar'] if d['branch_id']==args['branch_id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
