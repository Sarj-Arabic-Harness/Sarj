"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_05.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_my_donations':return {'donations':own_rows(state,'donations')}
    if name=='calculate_net':
        rows=[owned(state,'donations',x) for x in args['donation_ids']]
        if len({r['currency'] for r in rows})!=1 or any(r['status']!='paid' for r in rows):raise ToolError('PRECONDITION','Use paid rows in one currency.')
        return {'currency':rows[0]['currency'],'net_minor':sum(r['paid_minor']-r['refunded_minor'] for r in rows)}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
