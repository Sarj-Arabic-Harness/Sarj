"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_12.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_reports':return {'reports':own_rows(state,'reports')}
    if name=='withdraw_duplicate':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'reports',args['duplicate_id']);m=owned(state,'reports',args['master_id'])
        if d['id']==m['id'] or d['asset']!=m['asset'] or d['issue']!=m['issue'] or d['status']!='open' or m['status']!='open':raise ToolError('PRECONDITION','Reports are not an open duplicate pair.')
        if d['version']!=args['expected_version']:raise ToolError('CONFLICT','Report changed.')
        d.update(status='withdrawn_duplicate',master_id=m['id'],version=d['version']+1)
        return save_operation(state,name,args,{'report_id':d['id'],'status':d['status'],'master_id':m['id'],'master_status':m['status'],'version':d['version']})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
