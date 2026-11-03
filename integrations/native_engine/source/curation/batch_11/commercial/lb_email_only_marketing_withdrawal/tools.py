"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_preferences':return deepcopy(owned(state,'preferences',args['preferences_id']))
    if name=='update_marketing_consent':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'preferences',args['preferences_id'])
        if p['version']!=args['expected_version']:raise ToolError('CONFLICT','Preference version changed.')
        if args['channel']=='email' and not p['email_present']:raise ToolError('PRECONDITION','Email not present.')
        p[args['channel']+'_marketing']=args['new_state'];p['version']+=1
        return save_operation(state,name,args,{'preferences_id':p['id'],'channel':args['channel'],'marketing_state':args['new_state'],'version':p['version']})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
