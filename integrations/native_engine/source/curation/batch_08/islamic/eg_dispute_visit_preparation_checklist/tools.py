"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_08.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_appointment':return deepcopy(owned(state,'appointments',args['appointment_id']))
    if name=='save_checklist':
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'appointments',args['appointment_id'])
        if a['service']!='dispute_session' or set(args['requirement_codes'])!={'identity_proof','all_dispute_parties','related_dispute_papers'}:raise ToolError('PRECONDITION','Checklist must match the selected service.')
        if any(c['appointment_id']==a['id'] for c in state['checklists']):raise ToolError('CONFLICT','Checklist already exists.')
        result={'id':next_id(state,'checklists','CHECK'),'appointment_id':a['id'],'requirement_codes':sorted(args['requirement_codes']),'local_only':True}
        state['checklists'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
