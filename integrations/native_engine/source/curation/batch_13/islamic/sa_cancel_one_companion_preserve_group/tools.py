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
    if name=='get_group':
        g=owned(state,'groups',args['group_id'])
        return {'group':deepcopy(g),'reservations':[r for r in own_rows(state,'reservations') if r['group_id']==g['id']]}
    if name=='get_reservation':return deepcopy(owned(state,'reservations',args['reservation_id']))
    if name=='cancel_companion':
        old=old_operation(state,name,args)
        if old is not None:return old
        g=owned(state,'groups',args['group_id']);r=owned(state,'reservations',args['reservation_id'])
        if g['organizer_id']!=state['account_id'] or r['group_id']!=g['id'] or r['visitor_id'] not in g['visitor_ids'] or r['visitor_id']=='V-124O':raise ToolError('PRECONDITION','Only a companion in this organiser group can be cancelled.')
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale reservation version.')
        if r['status']!='confirmed_locally':raise ToolError('PRECONDITION','Reservation is not active.')
        r.update(status='cancelled_locally',version=r['version']+1)
        return save_operation(state,name,args,deepcopy(r))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
