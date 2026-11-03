"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_12.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_appointment':return deepcopy(owned(state,'appointments',args['appointment_id']))
    if name in ['preview_reminder','save_private_reminder']:
        if name=='save_private_reminder':
            old=old_operation(state,name,args)
            if old is not None:return old
        a=owned(state,'appointments',args['appointment_id']);start=datetime.fromisoformat(a['start_utc']);fire=start-timedelta(minutes=args['minutes_before']);rh=state['clock_rules']['riyadh_utc_offset_hours']
        if name=='preview_reminder':return {'appointment_id':a['id'],'version':a['version'],'start_utc':a['start_utc'],'cairo_time':a['cairo_time'],'riyadh_appointment_time':(start+timedelta(hours=rh)).strftime('%Y-%m-%d %H:%M'),'minutes_before':args['minutes_before'],'fire_at_utc':fire.isoformat(),'riyadh_reminder_time':(fire+timedelta(hours=rh)).strftime('%Y-%m-%d %H:%M')}
        try:given=datetime.fromisoformat(args['fire_at_utc'].replace('Z','+00:00'))
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Invalid UTC timestamp.')
        if a['status']!='confirmed_locally' or a['version']!=args['expected_version']:raise ToolError('CONFLICT','Appointment changed; refresh preview.')
        if given.utcoffset()!=timedelta(0) or given!=fire or args['title']!='موعد خاص':raise ToolError('PRECONDITION','Incorrect time or privacy title.')
        if state['reminders']:raise ToolError('CONFLICT','Reminder already exists.')
        row={'id':next_id(state,'reminders','REM'),'owner_id':state['account_id'],'appointment_id':a['id'],'appointment_version':a['version'],'fire_at_utc':fire.isoformat(),'title':args['title'],'private':True,'status':'scheduled_locally'};state['reminders'].append(row)
        return save_operation(state,name,args,{'reminder_id':row['id'],**{k:row[k] for k in ['fire_at_utc','title','private','status']}})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
