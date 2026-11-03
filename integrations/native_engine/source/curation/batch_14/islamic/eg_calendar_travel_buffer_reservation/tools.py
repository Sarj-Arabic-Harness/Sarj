"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_slots':return {'slots':[deepcopy(s) for s in state['slots'] if s['date']==args['date']]}
    if name=='get_busy_intervals':return {'intervals':[b for b in own_rows(state,'calendar') if b['date']==args['date']]}
    if name=='get_booking':return deepcopy(owned(state,'bookings',args['booking_id']))
    if name=='reserve_slot':
        old=old_operation(state,name,args)
        if old is not None:return old
        s=next((s for s in state['slots'] if s['id']==args['slot_id']),None)
        if s is None:raise ToolError('NOT_FOUND','Slot unavailable.')
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale slot version.')
        if s['remaining']<1 or any(b['owner_id']==state['account_id'] for b in state['bookings']):raise ToolError('PRECONDITION','No slot capacity or a booking already exists.')
        start=s['start_minute']-args['travel_buffer_minutes'];end=s['end_minute']
        if any(start<b['end_minute'] and end>b['start_minute'] for b in own_rows(state,'calendar') if b['date']==s['date']):raise ToolError('PRECONDITION','Appointment or travel buffer overlaps an existing commitment.')
        out=dict(id=next_id(state,'bookings','BOOKING'),owner_id=state['account_id'],slot_id=s['id'],branch=s['branch'],date=s['date'],start_minute=s['start_minute'],end_minute=s['end_minute'],timezone=s['timezone'],travel_buffer_minutes=args['travel_buffer_minutes'],status='reserved_locally')
        s.update(remaining=s['remaining']-1,version=s['version']+1);state['bookings'].append(out)
        return save_operation(state,name,args,out)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
