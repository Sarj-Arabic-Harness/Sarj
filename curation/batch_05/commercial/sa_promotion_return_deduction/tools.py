"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_05.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='quote_return_amount':
        r=owned(state,'orders',args['order_id']);deduction=0 if args['promotion_returned_original'] else r['promotion_value_minor']
        return {'order_id':r['id'],'refund_minor':r['item_paid_minor']-deduction,'currency':r['currency'],'promotion_deduction_minor':deduction}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
