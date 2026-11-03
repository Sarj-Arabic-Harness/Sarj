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
    if name=='get_pickup':
        o=owned(state,'orders',args['order_id']);return {'order':deepcopy(o),'authorizations':[r for r in own_rows(state,'authorizations') if r['order_id']==o['id']]}
    if name=='list_delegates':return {'delegates':own_rows(state,'delegates')}
    if name=='replace_delegate':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id']);a=owned(state,'authorizations',args['old_authorization_id']);d=owned(state,'delegates',args['new_delegate_id'])
        if o['status']!='ready_for_pickup' or o['collected'] or a['order_id']!=o['id'] or a['status']!='active' or a['scope']!='pickup_only' or d['id']==a['delegate_id'] or not d['eligible']:raise ToolError('PRECONDITION','Order, authorization or delegate ineligible.')
        if a['version']!=args['expected_version'] or a['expires_at']!=args['expires_at']:raise ToolError('CONFLICT','Authorization changed or expiry differs.')
        if any(r['order_id']==o['id'] and r['status']=='active' and r['id']!=a['id'] for r in state['authorizations']):raise ToolError('CONFLICT','Another active grant exists.')
        row={'id':next_id(state,'authorizations','AUTH'),'owner_id':state['account_id'],'order_id':o['id'],'delegate_id':d['id'],'scope':'pickup_only','expires_at':a['expires_at'],'status':'active','version':1};a['status']='revoked';a['version']+=1;state['authorizations'].append(row)
        return save_operation(state,name,args,{'authorization_id':row['id'],**{k:row[k] for k in ['order_id','delegate_id','scope','expires_at','status']},'old_status':a['status'],'collected':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
