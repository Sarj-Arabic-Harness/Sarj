"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_15.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_booking','list_move_offers','reschedule_booking']:
        if name=='reschedule_booking':
            old=old_operation(state,name,args)
            if old is not None:return old
        b=owned(state,'bookings',args['booking_id'])
        if name=='get_booking':return deepcopy(b)
        if name=='list_move_offers':return dict(now=state['clock'],offers=[deepcopy(o) for o in state['move_offers'] if o['booking_id']==b['id']])
        o=next((o for o in state['move_offers'] if o['id']==args['offer_id'] and o['booking_id']==b['id']),None)
        if o is None:raise ToolError('NOT_FOUND','Offer unavailable.')
        if b['version']!=args['expected_version']:raise ToolError('CONFLICT','Booking version changed.')
        if datetime.fromisoformat(o['expires_at'])<=datetime.fromisoformat(state['clock']) or o['fee_minor']!=0:raise ToolError('PRECONDITION','Offer expired or fee not zero; old booking preserved.')
        target=next(s for s in state['slots'] if s['id']==o['target_slot_id']);origin=next(s for s in state['slots'] if s['id']==b['slot_id'])
        if target['id']==origin['id'] or target['remaining']<1:raise ToolError('PRECONDITION','Target unavailable; old booking preserved.')
        target['remaining']-=1;origin['remaining']+=1;b.update(date=o['date'],start=o['start'],slot_id=target['id'],version=b['version']+1)
        return save_operation(state,name,args,deepcopy(b))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
