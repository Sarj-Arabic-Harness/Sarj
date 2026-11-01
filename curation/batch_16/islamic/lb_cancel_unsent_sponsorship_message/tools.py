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
    if name=='list_messages':
        owned(state,'sponsorships',args['sponsorship_id'])
        return {'messages':[r for r in own_rows(state,'messages') if r['sponsorship_id']==args['sponsorship_id']]}
    if name in ['get_message','cancel_queued_message']:
        if name=='cancel_queued_message':
            old=old_operation(state,name,args)
            if old is not None:return old
        r=owned(state,'messages',args['message_id'])
        if name=='get_message':return deepcopy(r)
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Message version changed.')
        if r['status']!='queued' or r['sent_on'] is not None:raise ToolError('PRECONDITION','Only unsent queued messages can be canceled.')
        r.update(status='canceled',version=r['version']+1);return save_operation(state,name,args,deepcopy(r))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
