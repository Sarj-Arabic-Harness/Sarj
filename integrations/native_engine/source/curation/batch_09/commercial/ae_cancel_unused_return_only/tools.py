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
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='get_return':return deepcopy(owned(state,'returns',args['return_id']))
    if name=='cancel_return':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'returns',args['return_id'])
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Version changed.')
        if r['status']!='open' or any(r[k] for k in ['inspection_done','refund_started','inbound_received']):raise ToolError('PRECONDITION','Return work already started.')
        r['status']='cancelled';r['version']+=1
        result={'return_id':r['id'],'status':'cancelled','version':r['version'],'order_unchanged':True,'refund_created':False};save_operation(state,name,args,result);return result
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
