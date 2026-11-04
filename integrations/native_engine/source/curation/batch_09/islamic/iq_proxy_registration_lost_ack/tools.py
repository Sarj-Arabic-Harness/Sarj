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
    if name=='lookup_registration_operation':
        op=next((o for o in state['operations'] if o['key']==args['operation_key'] and o['tool']=='register_proxy_request'),None)
        if op is None:raise ToolError('NOT_FOUND','No recorded registration for this operation key.')
        return deepcopy(op['result'])
    if name=='register_proxy_request':
        old=old_operation(state,name,args)
        if old is not None:return old
        if len(args['full_name'].split())!=3:raise ToolError('PRECONDITION','Supply the three-part name.')
        row={'id':next_id(state,'registrations','ZIY'),'owner_id':state['account_id'],'full_name':args['full_name'],'email':args['email'],'status':'received','performance_confirmed':False}
        state['registrations'].append(row)
        result={'acknowledgement':'confirmed','registration_id':row['id'],'status':row['status'],'full_name':row['full_name'],'email':row['email'],'performance_confirmed':False}
        save_operation(state,name,args,result)
        return {'acknowledgement':'unknown','registration_id':None,'status':None,'full_name':None,'email':None,'performance_confirmed':False}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
