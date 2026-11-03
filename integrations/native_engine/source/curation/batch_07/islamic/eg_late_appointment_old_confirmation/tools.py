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
    if name=='list_my_appointments':return {'appointments':own_rows(state,'appointments')}
    if name=='get_appointment_evidence':
        a=owned(state,'appointments',args['appointment_id']);return {'appointment':deepcopy(a),'notifications':[deepcopy(n) for n in state['notifications'] if n['appointment_id']==a['id']]}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
