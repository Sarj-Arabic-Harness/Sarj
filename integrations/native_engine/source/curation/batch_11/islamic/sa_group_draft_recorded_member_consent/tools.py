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
    if name=='list_visitors':return {'visitors':own_rows(state,'visitors')}
    if name in ['preview_group','save_group_draft']:
        if name=='save_group_draft':
            old=old_operation(state,name,args)
            if old is not None:return old
        people=[owned(state,'visitors',i) for i in args['visitor_ids']]
        if any(p['invitation_status']!='accepted' for p in people):raise ToolError('PRECONDITION','Each included visitor must have accepted.')
        ids=sorted(p['id'] for p in people)
        if name=='preview_group':return {'visitor_ids':ids,'status':'preview'}
        if state['groups']:raise ToolError('CONFLICT','A draft group already exists.')
        row={'id':next_id(state,'groups','GROUP'),'owner_id':state['account_id'],'visitor_ids':ids,'status':'local_draft','permits_issued':False};state['groups'].append(row)
        return save_operation(state,name,args,{'group_id':row['id'],'visitor_ids':ids,'status':'local_draft','permits_issued':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
