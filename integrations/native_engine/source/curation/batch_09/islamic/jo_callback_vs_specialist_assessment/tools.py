"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_09.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_request','get_contact_log','get_assessment']:
        r=owned(state,'requests',args['request_id'])
        if name=='get_request':return deepcopy(r)
        if name=='get_contact_log':return {'contacts':[deepcopy(c) for c in state['contact_logs'] if c['request_id']==r['id']]}
        a=next((a for a in state['assessments'] if a['request_id']==r['id']),None)
        if a is None:raise ToolError('NOT_FOUND','Assessment record unavailable.')
        return deepcopy(a)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
