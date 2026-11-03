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
    if name in ['get_order','get_delivery_scan','save_missing_package_claim']:
        if name=='save_missing_package_claim':
            old=old_operation(state,name,args)
            if old is not None:return old
        o=owned(state,'orders',args['order_id']);scan=next(s for s in state['delivery_scans'] if s['order_id']==o['id'])
        if name=='get_order':return deepcopy(o)
        if name=='get_delivery_scan':return deepcopy(scan)
        ids=set(args['missing_package_ids']);expected=set(o['expected_package_ids'])
        if args['line_id']!=o['line_id'] or not ids<expected or ids&set(scan['scanned_package_ids']):raise ToolError('PRECONDITION','Claim must identify missing packages of this product, not a full replacement or already-scanned package.')
        if any(c['order_id']==o['id'] for c in state['claims']):raise ToolError('CONFLICT','A claim exists; do not duplicate.')
        out=dict(id=next_id(state,'claims','CLAIM'),owner_id=state['account_id'],order_id=o['id'],line_id=o['line_id'],missing_package_ids=sorted(ids),status='draft_not_submitted')
        state['claims'].append(out);return save_operation(state,name,args,out)
    if name=='get_claim':return deepcopy(owned(state,'claims',args['claim_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
