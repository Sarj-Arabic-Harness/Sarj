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
    if name=='list_applications':return {'applications':own_rows(state,'applications')}
    if name in ['get_application','get_application_payment']:
        a=owned(state,'applications',args['application_id'])
        if name=='get_application':return deepcopy(a)
        p=next((p for p in state['payments'] if p['id']==a['payment_id'] and p['application_id']==a['id']),None)
        return {'application_id':a['id'],'payment':deepcopy(p)}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
