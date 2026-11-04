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
    if name=='get_sponsorship':return deepcopy(owned(state,'sponsorships',args['sponsorship_id']))
    if name=='list_routes':return {'routes':deepcopy(state['routes'])}
    if name=='save_message_draft':
        old=old_operation(state,name,args)
        if old is not None:return old
        s=owned(state,'sponsorships',args['sponsorship_id']);r=next((r for r in state['routes'] if r['id']==args['route_id']),None)
        if s['status']!='active' or r is None or not r['enabled'] or r['id']!=s['department_id'] or r['purpose']!='sponsorship_correspondence':raise ToolError('PRECONDITION','Wrong route or inactive sponsorship.')
        if state['messages']:raise ToolError('CONFLICT','Draft already exists.')
        row={'id':next_id(state,'messages','MSG'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'local_draft','sent':False};state['messages'].append(row)
        return save_operation(state,name,args,{'draft_id':row['id'],'route_id':r['id'],'status':'local_draft','sent':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
