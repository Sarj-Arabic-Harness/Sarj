"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_draft':return deepcopy(owned(state,'drafts',args['draft_id']))
    if name=='list_verified_contacts':return {'contacts':[r for r in own_rows(state,'contacts') if r['verified']]}
    if name=='set_draft_contact':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'drafts',args['draft_id']);c=owned(state,'contacts',args['contact_id'])
        if d['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale draft.')
        if d['status']!='unsent_draft' or not c['verified']:raise ToolError('PRECONDITION','Unsent draft and verified contact required.')
        d.update(email=c['email'],email_confirmation=c['email'],version=d['version']+1)
        return save_operation(state,name,args,d)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
