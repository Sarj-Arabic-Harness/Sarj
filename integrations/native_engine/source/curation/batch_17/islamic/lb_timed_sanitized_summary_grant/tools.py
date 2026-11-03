"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_17.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_clock':return deepcopy(state['clock'])
    if name=='list_delegates':return {'delegates':own_rows(state,'delegates')}
    if name=='get_share_preview':
        r=owned(state,'reports',args['report_id'])
        return {'report_id':r['id'],'month':r['month'],'currency':r['currency'],'paid_total_minor':r['paid_total_minor'],'view':'payments_summary_only','contains_child_data':False}
    if name=='get_grant':return deepcopy(owned(state,'grants',args['grant_id']))
    if name=='create_read_grant':
        old=old_operation(state,name,args)
        if old is not None:return old
        owned(state,'reports',args['report_id']);d=owned(state,'delegates',args['delegate_id'])
        if not d['can_receive_view']:raise ToolError('PRECONDITION','Delegate unavailable.')
        if any(r['report_id']==args['report_id'] and r['delegate_id']==d['id'] and r['status']=='active' for r in state['grants']):raise ToolError('CONFLICT','Active grant already exists.')
        now=datetime.fromisoformat(state['clock']['now_utc'].replace('Z','+00:00'))
        row={'id':next_id(state,'grants','GR'),'owner_id':state['account_id'],'report_id':args['report_id'],'delegate_id':d['id'],'view':args['view'],'permission':args['permission'],'created_at':state['clock']['now_utc'],'expires_at':(now+timedelta(minutes=args['duration_minutes'])).isoformat().replace('+00:00','Z'),'status':'active'}
        state['grants'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
