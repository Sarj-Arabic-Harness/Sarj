"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_09.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_contact':return deepcopy(owned(state,'contacts',args['contact_id']))
    if name in ['preview_consultation','save_consultation']:
        if name=='save_consultation':
            old=old_operation(state,name,args)
            if old is not None:return old
        c=owned(state,'contacts',args['contact_id'])
        if not c['verified']:raise ToolError('PRECONDITION','Saved contact is not verified.')
        fields={k:deepcopy(v) for k,v in args.items() if k!='operation_key'}
        if name=='preview_consultation':return {**fields,'status':'preview'}
        if state['consultations']:raise ToolError('CONFLICT','Local draft already exists.')
        result={'id':next_id(state,'consultations','CONSULT'),**fields,'status':'local_draft','submitted':False}
        state['consultations'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
