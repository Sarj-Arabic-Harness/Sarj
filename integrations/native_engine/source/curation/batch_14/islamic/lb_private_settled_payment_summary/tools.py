"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_payments':return {'payments':[{k:p[k] for k in ['id','year','month','amount_minor','currency','status']} for p in own_rows(state,'payments') if p['year']==args['year'] and p['currency']==args['currency']]}
    if name=='get_statement':return deepcopy(owned(state,'statements',args['statement_id']))
    if name=='create_statement':
        old=old_operation(state,name,args)
        if old is not None:return old
        if args['include_child_data']:raise ToolError('PRECONDITION','Child identifiers and personal data must be excluded.')
        if any(s['owner_id']==state['account_id'] and s['year']==args['year'] and s['currency']==args['currency'] for s in state['statements']):raise ToolError('CONFLICT','A statement for this period already exists.')
        rows=[p for p in own_rows(state,'payments') if p['year']==args['year'] and p['currency']==args['currency'] and p['status']=='settled']
        items=[dict(payment_id=p['id'],month=p['month'],amount_minor=p['amount_minor'],currency=p['currency']) for p in rows]
        out=dict(id=next_id(state,'statements','STATEMENT'),owner_id=state['account_id'],year=args['year'],currency=args['currency'],format=args['format'],items=items,total_minor=sum(p['amount_minor'] for p in rows),status='saved_locally')
        state['statements'].append(out);return save_operation(state,name,args,out)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
