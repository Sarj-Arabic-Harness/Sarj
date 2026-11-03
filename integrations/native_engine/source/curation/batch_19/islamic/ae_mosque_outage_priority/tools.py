"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_ticket':return deepcopy(owned(state,'tickets',args['ticket_id']))
    if name=='get_priority_rules':return deepcopy(state['priority_rules'])
    if name=='set_ticket_priority':
        old=old_operation(state,name,args)
        if old is not None:return old
        t=owned(state,'tickets',args['ticket_id'])
        if t['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale report.')
        if t['status']!='open' or state['priority_rules'].get(args['issue_code'])!=args['priority']:raise ToolError('PRECONDITION','Open report and matching classification required.')
        t.update(priority=args['priority'],version=t['version']+1)
        return save_operation(state,name,args,t)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
