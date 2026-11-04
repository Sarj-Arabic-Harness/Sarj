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
    if name=='list_my_drafts':return {'drafts':own_rows(state,'drafts')}
    if name=='get_invoice':return deepcopy(owned(state,'invoices',args['invoice_id']))
    if name in ['preview_consolidation','save_consolidation']:
        if name=='save_consolidation':
            old=old_operation(state,name,args)
            if old is not None:return old
        if len(set(args['draft_ids']))!=2:raise ToolError('PRECONDITION','Two distinct drafts required.')
        ds=[owned(state,'drafts',i) for i in args['draft_ids']];inv=owned(state,'invoices',args['invoice_id'])
        if inv['order_id']!=args['order_id'] or any(d['order_id']!=args['order_id'] or d['invoice_id']!=inv['id'] for d in ds):raise ToolError('PRECONDITION','Only the same transaction can be consolidated.')
        if args['paid_minor']!=inv['paid_minor']:raise ToolError('PRECONDITION','Amount disagrees with invoice.')
        row={'order_id':args['order_id'],'draft_ids':sorted(args['draft_ids']),'invoice_id':inv['id'],'paid_minor':args['paid_minor'],'currency':inv['currency'],'issue_codes':sorted({i for d in ds for i in d['issue_codes']}),'status':'preview','submitted':False}
        if name=='preview_consolidation':return row
        if state['consolidations']:raise ToolError('CONFLICT','Consolidation already exists.')
        row.update(id=next_id(state,'consolidations','MERGE'),status='local_draft');state['consolidations'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
