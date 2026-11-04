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
    if name in ['get_ticket','reopen_ticket']:
        if name=='reopen_ticket':
            old=old_operation(state,name,args)
            if old is not None:return old
        r=owned(state,'tickets',args['ticket_id'])
        if name=='get_ticket':return deepcopy(r)
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Ticket version changed.')
        try:d=date.fromisoformat(args['occurred_on'])
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Use an ISO date.')
        if r['status']!='closed' or d>date(2026,11,1) or d<date.fromisoformat(r['history'][-1]['date']):raise ToolError('PRECONDITION','Ticket must be closed and recurrence dated after closure, no later than the frozen date.')
        note='تعطّل مصباح المدخل الشرقي مجدداً صباح 1 نوفمبر 2026.' if d==date(2026,11,1) else 'تعطّل مصباح المدخل الشرقي مجدداً بتاريخ '+d.isoformat()+'.'
        r['recurrence_notes'].append({'date':d.isoformat(),'note':note});r.update(status='reopened',version=r['version']+1)
        return save_operation(state,name,args,deepcopy(r))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
