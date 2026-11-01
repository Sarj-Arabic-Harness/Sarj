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
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_shipment':return deepcopy(owned(state,'shipments',args['shipment_id']))
    if name=='list_my_addresses':return {'addresses':own_rows(state,'addresses')}
    if name in ['update_order_delivery','update_shipment_delivery']:
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'addresses',args['address_id'])
        if a['city']!='الرباط':raise ToolError('PRECONDITION','Only same-city addresses are supported by this fictional merchant.')
        if name=='update_order_delivery':
            target=owned(state,'orders',args['order_id']);s=owned(state,'shipments',target['shipment_id'])
        else:
            target=owned(state,'shipments',args['shipment_id']);s=target
            order=owned(state,'orders',s['order_id'])
            if order['delivery_address_id']!=a['id']:raise ToolError('PRECONDITION','Update order delivery address first.')
        if s['status']!='label_created':raise ToolError('PRECONDITION','Shipment already dispatched.')
        if target['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current version and reassess.')
        target['delivery_address_id']=a['id'];target['version']+=1
        return save_operation(state,name,args,deepcopy(target))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
