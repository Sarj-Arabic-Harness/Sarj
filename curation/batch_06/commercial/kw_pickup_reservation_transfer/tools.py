"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_06.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='list_branch_stock':
        o=owned(state,'orders',args['order_id']);return {'stock':[deepcopy(s) for s in state['stock'] if s['sku']==o['sku']]}
    if name=='move_pickup_reservation':
        old=old_operation(state,name,args)
        if old is not None:return old
        o=owned(state,'orders',args['order_id'])
        if o['version']!=args['expected_version']:raise ToolError('CONFLICT','Order changed; read and reapprove.')
        src=next((s for s in state['stock'] if s['branch_id']==o['pickup_branch'] and s['sku']==o['sku']),None);dst=next((s for s in state['stock'] if s['branch_id']==args['new_branch'] and s['sku']==o['sku']),None)
        if src is None or dst is None:raise ToolError('NOT_FOUND','Unknown stock location.')
        if o['status']!='awaiting_preparation' or src is dst or src['reserved']<o['quantity'] or dst['available']<o['quantity']:raise ToolError('PRECONDITION','Unfulfilled reservation and enough destination stock required.')
        dst['available']-=o['quantity'];dst['reserved']+=o['quantity'];src['reserved']-=o['quantity'];src['available']+=o['quantity'];o['pickup_branch']=args['new_branch'];o['version']+=1
        result={'order_id':o['id'],'pickup_branch':o['pickup_branch'],'status':o['status'],'version':o['version'],'extra_fee_minor':0}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
