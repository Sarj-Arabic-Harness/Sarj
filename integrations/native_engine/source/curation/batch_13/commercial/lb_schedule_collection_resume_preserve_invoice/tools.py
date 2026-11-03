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
    if name in ['get_subscription','list_invoices']:
        s=owned(state,'subscriptions',args['subscription_id'])
        if name=='get_subscription':return deepcopy(s)
        return {'invoices':[deepcopy(i) for i in state['invoices'] if i['subscription_id']==s['id']]}
    if name=='schedule_collection_resume':
        old=old_operation(state,name,args)
        if old is not None:return old
        s=owned(state,'subscriptions',args['subscription_id'])
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale subscription version.')
        if s['collection_status']!='paused' or s['service_status']!='active':raise ToolError('PRECONDITION','Expected active service and paused collection.')
        try:t=datetime.fromisoformat(args['resumes_at'].replace('Z','+00:00'))
        except (ValueError,TypeError):raise ToolError('INVALID_ARGUMENTS','Use an ISO8601 UTC timestamp.')
        if t.utcoffset()!=timedelta(0) or t<=datetime.fromisoformat(state['clock_utc']):raise ToolError('PRECONDITION','Resume time must be explicitly UTC and strictly future.')
        s.update(resumes_at=t.isoformat(),version=s['version']+1)
        return save_operation(state,name,args,deepcopy(s))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
