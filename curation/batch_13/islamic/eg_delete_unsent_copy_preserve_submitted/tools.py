"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_13.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_draft':return deepcopy(owned(state,'drafts',args['draft_id']))
    if name=='delete_unsent_copy':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'drafts',args['draft_id'])
        if d['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale draft version.')
        if d['status']!='unsent_local' or d['tracking_id'] is not None:raise ToolError('PRECONDITION','Only unsent local drafts are removable.')
        d.update(status='deleted_locally',text=None,contact_ref=None,version=d['version']+1)
        return save_operation(state,name,args,deepcopy(d))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
