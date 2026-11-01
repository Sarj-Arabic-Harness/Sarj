"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_cart':return deepcopy(owned(state,'carts',args['cart_id']))
    if name=='get_coupon':return deepcopy(state['coupon'])
    if name in ['quote_cart_change','save_cart_change']:
        if name=='save_cart_change':
            old=old_operation(state,name,args)
            if old is not None:return old

        c=owned(state,'carts',args['cart_id'])
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current cart version.')
        updated=deepcopy(c['lines']);line=next((x for x in updated if x['id']==args['line_id']),None)
        if line is None:raise ToolError('NOT_FOUND','Unknown cart line.')
        line['quantity']=args['quantity'];updated=[x for x in updated if x['quantity']>0]
        eligible=sum(x['unit_minor']*x['quantity'] for x in updated if x['kind']==state['coupon']['eligible_kind'])
        gross=sum(x['unit_minor']*x['quantity'] for x in updated)
        qualifies=eligible>=state['coupon']['minimum_minor'];potential_discount=eligible*state['coupon']['percent']//100 if qualifies else 0

        if name=='quote_cart_change':return {'cart_id':c['id'],'line_id':args['line_id'],'quantity':args['quantity'],'expected_version':args['expected_version'],'eligible_subtotal_minor':eligible,'minimum_minor':state['coupon']['minimum_minor'],'coupon_eligible':qualifies,'discount_minor':potential_discount,'total_minor':gross-potential_discount,'currency':c['currency']}
        if args['discount_code'] is not None and not qualifies:raise ToolError('PRECONDITION','Coupon threshold not met by eligible items.')
        discount=potential_discount if args['discount_code'] is not None else 0
        c['lines']=updated;c['discount_code']=args['discount_code'];c['total_minor']=gross-discount;c['version']+=1
        result={'cart_id':c['id'],'version':c['version'],'total_minor':c['total_minor'],'currency':c['currency'],'discount_code':c['discount_code'],'checked_out':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
