"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_17.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_booking':return deepcopy(owned(state,'bookings',args['booking_id']))
    if name=='list_access_options':return {'options':deepcopy(state['options'])}
    if name=='get_access_request':return deepcopy(owned(state,'access_requests',args['request_id']))
    if name=='request_access_option':
        old=old_operation(state,name,args)
        if old is not None:return old
        b=owned(state,'bookings',args['booking_id']);o=next((x for x in state['options'] if x['code']==args['option_code']),None)
        if b['status']!='confirmed' or o is None:raise ToolError('PRECONDITION','Need current booking and supported option.')
        if any(x['booking_id']==b['id'] and x['option_code']==o['code'] for x in state['access_requests']):raise ToolError('CONFLICT','Request already recorded.')
        r={'id':next_id(state,'access_requests','ACC'),'owner_id':state['account_id'],'booking_id':b['id'],'option_code':o['code'],'status':'requested','seat_number':None,'fee_minor':o['fee_minor'],'currency':o['currency']}
        state['access_requests'].append(r);return save_operation(state,name,args,r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
