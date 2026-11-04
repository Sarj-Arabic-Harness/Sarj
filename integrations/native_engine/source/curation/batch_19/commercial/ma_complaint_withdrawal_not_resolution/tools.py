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
    if name=='get_case':
        c=owned(state,'cases',args['case_id']);return {'case':deepcopy(c),'history':[deepcopy(h) for h in state['history'] if h['case_id']==c['id']]}
    if name=='get_closure_options':return deepcopy(state['closure_options'])
    if name=='close_case':
        old=old_operation(state,name,args)
        if old is not None:return old
        c=owned(state,'cases',args['case_id'])
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale case.')
        if c['status']!='open':raise ToolError('PRECONDITION','Case must be open.')
        c.update(status='closed',closure_reason=args['closure_reason'],issue_resolved=(args['closure_reason']=='resolved'),version=c['version']+1)
        h=dict(id=next_id(state,'history','H'),case_id=c['id'],action='closed',reason=args['closure_reason'])
        state['history'].append(h);return save_operation(state,name,args,{'case':c,'history_entry':h})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
