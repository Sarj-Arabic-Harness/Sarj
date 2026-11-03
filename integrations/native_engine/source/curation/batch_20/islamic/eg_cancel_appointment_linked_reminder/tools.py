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
    if name=='get_appointment':return deepcopy(owned(state,'appointments',args['appointment_id']))
    if name=='list_reminders':return {'reminders':own_rows(state,'reminders')}
    if name=='cancel_appointment_and_reminder':
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'appointments',args['appointment_id']);r=owned(state,'reminders',args['reminder_id'])
        if a['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale appointment.')
        if a['status']!='reserved' or r['status']!='scheduled' or r['origin']!='appointment_system' or r['appointment_id']!=a['id']:raise ToolError('PRECONDITION','Reserved appointment and exact system-linked reminder required.')
        a.update(status='cancelled',version=a['version']+1);r.update(status='cancelled',version=r['version']+1)
        return save_operation(state,name,args,{'appointment':a,'reminder':r})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
