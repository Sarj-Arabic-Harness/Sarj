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
    if name in ['get_order','list_gates','save_access_note']:
        if name=='save_access_note':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id'])
        if name=='get_order':return deepcopy(o)
        if name=='list_gates':return {'gates':[deepcopy(g) for g in state['gates'] if g['address_id']==o['address_id']]}
        if o['version']!=args['expected_version']:raise ToolError('CONFLICT','Order changed.')
        gate=next((x for x in state['gates'] if x['id']==args['gate_id'] and x['address_id']==o['address_id']),None)
        try:
            lo=datetime.strptime(args['window_start'],'%H:%M');hi=datetime.strptime(args['window_end'],'%H:%M');slot=datetime.fromisoformat(o['scheduled_at']).time()
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Use HH:MM local times.')
        if gate is None or gate['height_cm']<o['vehicle_height_cm']+o['required_clearance_cm'] or not (lo.time()<=slot<=hi.time()):raise ToolError('PRECONDITION','Gate clearance or access window unsuitable.')
        o.update(access_note={'gate_id':gate['id'],'window_start':lo.strftime('%H:%M'),'window_end':hi.strftime('%H:%M')},version=o['version']+1)
        return save_operation(state,name,args,deepcopy(o))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
