"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_18.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_meal_packs':return {'packs':own_rows(state,'packs')}
    if name=='get_meal_reservation':return deepcopy(owned(state,'reservations',args['reservation_id']))
    if name=='reserve_meal_boxes':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'packs',args['pack_id'])
        if args['boxes']>p['available_boxes']:raise ToolError('PRECONDITION','Insufficient whole boxes; no partial reservation.')
        r={'id':next_id(state,'reservations','MEAL'),'owner_id':state['account_id'],'pack_id':p['id'],'boxes':args['boxes'],'meals':args['boxes']*p['meals_per_box'],'status':'reserved_local','payment_created':False,'delivery_confirmed':False}
        p['available_boxes']-=args['boxes'];state['reservations'].append(r);return save_operation(state,name,args,r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
