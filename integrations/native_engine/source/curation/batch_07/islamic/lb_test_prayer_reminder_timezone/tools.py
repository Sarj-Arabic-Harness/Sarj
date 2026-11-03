"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_test_timetables':return {'timetables':deepcopy(state['timetables'])}
    if name=='get_calendar':return deepcopy(owned(state,'calendars',args['calendar_id']))
    if name=='list_my_reminders':return {'reminders':own_rows(state,'reminders')}
    if name in ['preview_reminder','create_reminder']:
        if name=='create_reminder':
            old=old_operation(state,name,args)
            if old is not None:return old

        t=next((t for t in state['timetables'] if t['id']==args['timetable_id']),None)
        if t is None:raise ToolError('NOT_FOUND','Unknown test timetable.')
        c=owned(state,'calendars',args['calendar_id'])
        utc=datetime.fromisoformat(t['date']+'T'+t['local_time'])-timedelta(minutes=t['utc_offset_minutes']+args['lead_minutes'])
        display=utc+timedelta(minutes=c['utc_offset_minutes'])
        preview={'timetable_id':t['id'],'calendar_id':c['id'],'lead_minutes':args['lead_minutes'],'fire_at_utc':utc.strftime('%Y-%m-%dT%H:%M:%SZ'),'display_local':display.isoformat(timespec='seconds'),'display_zone':c['display_zone'],'synthetic':True}

        if name=='preview_reminder':return preview
        try:
            supplied=datetime.fromisoformat(args['fire_at_utc'].replace('Z','+00:00'));expected=datetime.fromisoformat(preview['fire_at_utc'].replace('Z','+00:00'))
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Provide an ISO UTC timestamp.')
        if supplied.utcoffset()!=timedelta(0) or supplied!=expected:raise ToolError('PRECONDITION','UTC instant does not match the selected fixture and lead.')
        if own_rows(state,'reminders'):raise ToolError('CONFLICT','Reminder already exists.')
        result={'id':next_id(state,'reminders','REM'),'owner_id':state['account_id'],**preview}
        state['reminders'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
