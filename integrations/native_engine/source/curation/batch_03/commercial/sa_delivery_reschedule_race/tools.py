"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_03.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order_delivery':
        d=next((d for d in state['deliveries'] if d['order_id']==args['order_id'] and d['owner_id']==state['account_id']),None)
        if d is None:raise ToolError('NOT_FOUND','Delivery unavailable.')
        return deepcopy(d)
    if name=='list_delivery_slots':return {'slots':deepcopy([s for s in state['slots'] if s['available']])}
    if name in ['quote_delivery_change','change_delivery_slot']:
        if name=='change_delivery_slot':
            old=old_operation(state,name,args)
            if old is not None:return old
        d=owned(state,'deliveries',args['delivery_id']);s=next((s for s in state['slots'] if s['id']==args['slot_id']),None)
        if s is None or not s['available']:raise ToolError('CONFLICT','Slot no longer available; read new availability.')
        from datetime import datetime
        hours=int((datetime.fromisoformat(d['scheduled_at'])-datetime.fromisoformat(state['clock']['now'])).total_seconds()/3600)
        fee=s['extra_fee_minor'] if hours<72 else 0
        if name=='quote_delivery_change':return {'delivery_id':d['id'],'slot_id':s['id'],'new_start':s['start'],'delivery_version':d['version'],'slot_version':s['version'],'notice_hours':hours,'extra_fee_minor':fee,'currency':d['currency'],'fee_paid':False}
        if d['version']!=args['delivery_version'] or s['version']!=args['slot_version']:raise ToolError('CONFLICT','Stale delivery or slot version.')
        if args['accepted_fee_minor']!=fee:raise ToolError('CONFLICT','Fee differs from current terms.')
        if d['version']!=1:raise ToolError('PRECONDITION','This fixture allows one reschedule; replay its operation key if needed.')
        d.update(slot_id=s['id'],scheduled_at=s['start'],version=d['version']+1,extra_fee_minor=fee)
        s['available']=False;s['version']+=1
        return save_operation(state,name,args,d)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
