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
    if name in ['get_case','list_uploads']:
        c=owned(state,'cases',args['case_id'])
        if name=='get_case':return deepcopy(c)
        return {'documents':[deepcopy(r) for r in state['documents'] if r['case_id']==c['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
