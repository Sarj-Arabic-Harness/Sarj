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
    if name=='list_family_members':return {'people':own_rows(state,'people')}
    if name=='get_person_permits':
        p=owned(state,'people',args['person_id'])
        return {'person_id':p['id'],'permits':[deepcopy(x) for x in state['permits'] if x['person_id']==p['id']], 'requests':[deepcopy(x) for x in state['permit_requests'] if x['person_id']==p['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
