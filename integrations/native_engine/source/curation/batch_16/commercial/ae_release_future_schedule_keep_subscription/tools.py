"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_16.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_subscription':return deepcopy(owned(state,'subscriptions',args['subscription_id']))
    if name in ['get_schedule','release_schedule']:
        if name=='release_schedule':
            old=old_operation(state,name,args)
            if old is not None:return old
        h=owned(state,'schedules',args['schedule_id'])
        if name=='get_schedule':return deepcopy(h)
        if h['version']!=args['expected_version']:raise ToolError('CONFLICT','Schedule changed.')
        if h['status'] not in ['active','not_started'] or h['subscription_id'] is None:raise ToolError('PRECONDITION','Schedule not releasable in this local fixture.')
        s=owned(state,'subscriptions',h['subscription_id'])
        if s['status']!='active' or s['schedule_id']!=h['id']:raise ToolError('PRECONDITION','Subscription association not active or mismatched.')
        h.update(status='released',released_subscription_id=s['id'],subscription_id=None,version=h['version']+1);s['schedule_id']=None
        return save_operation(state,name,args,{'schedule':deepcopy(h),'subscription':deepcopy(s)})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
