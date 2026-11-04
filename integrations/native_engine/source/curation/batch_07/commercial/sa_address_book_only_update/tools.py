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
    if name=='list_my_addresses':return {'addresses':own_rows(state,'addresses')}
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='update_saved_address':
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'addresses',args['address_id'])
        if a['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current address version.')
        a['city']=args['city'];a['line']=args['line'];a['version']+=1
        result={'address_id':a['id'],'city':a['city'],'line':a['line'],'version':a['version'],'existing_orders_changed':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
