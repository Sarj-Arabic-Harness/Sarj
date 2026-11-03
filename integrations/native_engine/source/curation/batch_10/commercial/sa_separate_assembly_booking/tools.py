"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_10.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name in ['list_assembly_slots','quote_assembly','book_assembly']:
        if name=='book_assembly':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id'])
        if o['status']!='delivered' or o['original_assembly_purchased']:raise ToolError('PRECONDITION','Separate assembly unavailable for this order.')
        if name=='list_assembly_slots':return {'slots':deepcopy(state['assembly_slots'])}
        s=next((s for s in state['assembly_slots'] if s['id']==args['slot_id']),None)
        if s is None or not s['available']:raise ToolError('PRECONDITION','Slot unavailable.')
        if name=='quote_assembly':return {'order_id':o['id'],'slot_id':s['id'],'expected_slot_version':s['version'],'fee_minor':5000,'currency':'SAR','date':s['date'],'start':s['start'],'end':s['end'],'timezone':s['timezone'],'charged':False}
        if s['version']!=args['expected_slot_version'] or args['fee_minor']!=5000:raise ToolError('CONFLICT','Slot/quote changed.')
        if state['assembly_bookings']:raise ToolError('CONFLICT','Booking already exists.')
        s['available']=False;s['version']+=1
        row={'id':next_id(state,'assembly_bookings','ASM'),'owner_id':state['account_id'],'order_id':o['id'],'slot_id':s['id'],'fee_minor':5000,'currency':'SAR','status':'reserved_locally','payment_status':'not_charged','assembly_completed':False};state['assembly_bookings'].append(row)
        result={k:v for k,v in row.items() if k not in ['id','owner_id']};result['booking_id']=row['id'];return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
