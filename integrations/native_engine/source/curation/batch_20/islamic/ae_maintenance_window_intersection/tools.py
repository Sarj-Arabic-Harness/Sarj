"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_20.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_ticket':return deepcopy(owned(state,'tickets',args['ticket_id']))
    if name=='get_visit_windows':
        owned(state,'tickets',args['ticket_id']);return deepcopy(state['windows'])
    if name=='reserve_visit':
        old=old_operation(state,name,args)
        if old is not None:return old
        t=owned(state,'tickets',args['ticket_id']);w=state['windows']
        def mins(v):
            try:
                h,m=v.split(':');hi,mi=int(h),int(m)
                if len(h)!=2 or len(m)!=2 or not (0<=hi<24 and 0<=mi<60):raise ValueError()
                return hi*60+mi
            except (ValueError,AttributeError):raise ToolError('INVALID_ARGUMENTS','UseHH:MM24hour time.')
        start,end=mins(args['start']),mins(args['end'])
        if args['date']!=w['date'] or args['timezone']!=w['timezone'] or t['status']!='open' or end-start!=w['duration_minutes']:raise ToolError('PRECONDITION','Wrong date,zone,status or duration.')
        if start<max(mins(w['site_open_start']),mins(w['technician_start'])) or end>min(mins(w['site_open_end']),mins(w['technician_end'])) or (start<mins(w['blocked_end']) and end>mins(w['blocked_start'])):raise ToolError('PRECONDITION','Unavailable interval.')
        if any(v['ticket_id']==t['id'] and v['status']=='reserved_local' for v in state['visits']):raise ToolError('CONFLICT','Report already has a visit.')
        v=dict(id=next_id(state,'visits','VISIT'),owner_id=state['account_id'],ticket_id=t['id'],date=args['date'],start=args['start'],end=args['end'],timezone=args['timezone'],status='reserved_local')
        state['visits'].append(v);return save_operation(state,name,args,v)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
