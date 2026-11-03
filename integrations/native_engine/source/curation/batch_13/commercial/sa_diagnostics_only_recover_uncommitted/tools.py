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
    if name=='get_job':return deepcopy(owned(state,'jobs',args['job_id']))
    if name=='authorize_diagnostics':
        old=old_operation(state,name,args)
        if old is not None:return old
        j=owned(state,'jobs',args['job_id'])
        if j['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale job version.')
        if j['status']!='awaiting_authorization' or j['diagnostics_authorized']:raise ToolError('PRECONDITION','Job is not awaiting authorization.')
        if any(args[k] for k in ['repair_authorized','parts_authorized','data_wipe_authorized']) or args['diagnostic_cap_minor']!=j['diagnostic_fee_minor']:raise ToolError('PRECONDITION','Only diagnostic quote scope and cap are permitted.')
        j.update(status='diagnostics_authorized_locally',diagnostics_authorized=True,diagnostic_cap_minor=args['diagnostic_cap_minor'],version=j['version']+1)
        return save_operation(state,name,args,deepcopy(j))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
