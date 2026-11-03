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
    if name=='search_books':return {'books':[deepcopy(b) for b in state['books'] if b['title']==args['title']]}
    if name=='get_reservation':return deepcopy(owned(state,'reservations',args['reservation_id']))
    if name=='reserve_set':
        old=old_operation(state,name,args)
        if old is not None:return old
        rows=[next((b for b in state['books'] if b['id']==bid),None) for bid in args['book_ids']]
        if any(b is None for b in rows):raise ToolError('NOT_FOUND','Unknown book.')
        if not args['all_or_nothing'] or {b['volume'] for b in rows}!={1,2} or len({b['title'] for b in rows})!=1 or any(b['edition']!=args['edition'] or b['available']<1 for b in rows):raise ToolError('PRECONDITION','Both volumes of one edition must be available; no partial reservation.')
        if any(r['owner_id']==state['account_id'] for r in state['reservations']):raise ToolError('CONFLICT','A set reservation already exists.')
        for b in rows:b['available']-=1
        out=dict(id=next_id(state,'reservations','SET'),owner_id=state['account_id'],book_ids=sorted(args['book_ids']),edition=args['edition'],status='reserved_locally')
        state['reservations'].append(out);return save_operation(state,name,args,out)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
