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
    if name=='get_seat_plan':return deepcopy(owned(state,'seat_plans',args['plan_id']))
    if name in ['get_subscription','list_members','preview_seat_change','schedule_seat_change']:
        if name=='schedule_seat_change':
            old=old_operation(state,name,args)
            if old is not None:return old
        s=owned(state,'subscriptions',args['subscription_id'])
        if name=='get_subscription':return deepcopy(s)
        rows=[r for r in state['members'] if r['subscription_id']==s['id']]
        if name=='list_members':return {'members':deepcopy(rows)}
        m=next((r for r in rows if r['id']==args['member_id']),None)
        if s['admin_id']!=state['account_id'] or s['status']!='active' or m is None or m['access']!='active' or s['quantity']<=1:raise ToolError('PRECONDITION','Active own subscription/member and admin required.')
        n=s['quantity']-1
        if name=='preview_seat_change':return {'subscription_id':s['id'],'member_id':m['id'],'current_quantity':s['quantity'],'new_quantity':n,'effective_date':s['renewal_date'],'new_monthly_minor':n*s['unit_amount_minor'],'currency':s['currency'],'current_access_preserved':True,'charge_now':False,'expected_version':s['version']}
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Reread subscription version.')
        if args['new_quantity']!=n or args['effective_date']!=s['renewal_date'] or any(p['subscription_id']==s['id'] for p in state['seat_plans']):raise ToolError('PRECONDITION','Exact next-renewal one-seat plan required; no overlapping plans.')
        p={'id':next_id(state,'seat_plans','SEATPLAN'),'owner_id':state['account_id'],'subscription_id':s['id'],'member_id':m['id'],'new_quantity':n,'effective_date':s['renewal_date'],'new_monthly_minor':n*s['unit_amount_minor'],'currency':s['currency'],'status':'scheduled_local','charge_now':False}
        state['seat_plans'].append(p);return save_operation(state,name,args,p)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
