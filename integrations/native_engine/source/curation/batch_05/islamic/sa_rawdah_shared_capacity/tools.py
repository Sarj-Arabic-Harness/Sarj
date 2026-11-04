"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_05.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_group':return deepcopy(owned(state,'groups',args['group_id']))
    if name=='list_slots':return {'slots':deepcopy(state['slots'])}
    if name=='list_my_reservations':return {'reservations':own_rows(state,'reservations')}
    if name=='reserve_group':
        old=old_operation(state,name,args)
        if old is not None:return old
        g=owned(state,'groups',args['group_id']);s=next((s for s in state['slots'] if s['id']==args['slot_id']),None)
        if s is None:raise ToolError('NOT_FOUND','Unknown slot.')
        if not all(g['membership_approved']) or args['quantity']!=len(g['visitor_ids']) or s['service']!=g['service'] or s['available_places']<args['quantity']:raise ToolError('PRECONDITION','All approved group members must fit in the same slot.')
        if any(r['group_id']==g['id'] for r in own_rows(state,'reservations')):raise ToolError('CONFLICT','Existing group reservation.')
        s['available_places']-=args['quantity']
        result={'id':next_id(state,'reservations','GROUPBOOK'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'visitor_ids':deepcopy(g['visitor_ids']),'status':'reserved_locally'}
        state['reservations'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
