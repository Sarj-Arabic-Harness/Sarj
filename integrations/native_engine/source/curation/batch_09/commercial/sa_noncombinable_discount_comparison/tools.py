"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_09.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_cart':return deepcopy(owned(state,'carts',args['cart_id']))
    if name=='list_discounts':return {'discounts':deepcopy(state['discounts'])}
    if name=='quote_discount':
        c=owned(state,'carts',args['cart_id']);d=next(d for d in state['discounts'] if d['code']==args['code']);p=c['products_minor'];s=c['shipping_minor']
        if d['class_name']=='order':p=max(0,p-d['reduction_minor'])
        else:s=max(0,s-d['reduction_minor'])
        return {'cart_id':c['id'],'code':d['code'],'products_minor':p,'shipping_minor':s,'tax_minor':c['tax_minor'],'total_minor':p+s+c['tax_minor'],'currency':c['currency'],'applied':False}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
