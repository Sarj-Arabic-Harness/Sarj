"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_02.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name == 'list_my_pledges':return {'pledges':own_rows(state,'pledges')}
    if name == 'reserve_meals':
        old=old_operation(state,name,args)
        if old is not None:return old
    p=next((r for r in state['programs'] if r['id']==args.get('program_id')),None)
    if p is None:raise ToolError('NOT_FOUND','Program unavailable.')
    if name == 'get_program':return deepcopy(p)
    if args['quantity']>p['available_meals']:raise ToolError('PRECONDITION','Insufficient local availability.')
    total=p['unit_price_minor']*args['quantity']
    if name == 'quote_meals':return {'program_id':p['id'],'quantity':args['quantity'],'unit_price_minor':p['unit_price_minor'],'total_minor':total,'currency':p['currency'],'payment_required_now':False,'status':'quote_only'}
    if name == 'reserve_meals':
        if state['pledges']:raise ToolError('CONFLICT','A pledge already exists.')
        row={'id':next_id(state,'pledges','PL'),'owner_id':state['account_id'],'program_id':p['id'],'quantity':args['quantity'],'total_minor':total,'currency':p['currency'],'status':'local_pledge_reserved','paid':False,'meals_delivered':False}
        p['available_meals']-=args['quantity'];state['pledges'].append(row)
        return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
