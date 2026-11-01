"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_18.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_enrollment','list_media_permissions']:
        e=owned(state,'enrollments',args['enrollment_id'])
        if name=='get_enrollment':return deepcopy(e)
        return {'permissions':[r for r in own_rows(state,'media_permissions') if r['enrollment_id']==e['id']]}
    if name=='withdraw_media_permission':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'media_permissions',args['permission_id']);e=owned(state,'enrollments',p['enrollment_id'])
        if e['guardian_id']!=state['account_id']:raise ToolError('PRECONDITION','Recorded guardian authority required.')
        if p['version']!=args['expected_version']:raise ToolError('CONFLICT','Reread current permission.')
        if not p['future_use_allowed']:raise ToolError('PRECONDITION','Already withdrawn.')
        p.update(future_use_allowed=False,version=p['version']+1);return save_operation(state,name,args,p)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
