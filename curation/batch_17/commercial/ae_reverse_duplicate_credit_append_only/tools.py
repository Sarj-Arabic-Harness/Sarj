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
    if name in ['get_credit_balance','list_credit_entries','reverse_credit_entry']:
        if name=='reverse_credit_entry':
            old=old_operation(state,name,args)
            if old is not None:return old
        a=owned(state,'credit_accounts',args['account_id']);rows=[r for r in state['entries'] if r['account_id']==a['id']]
        if name=='get_credit_balance':
            total=sum(r['amount_minor'] for r in rows)
            return {'account_id':a['id'],'currency':a['currency'],'balance_minor':total,'available_credit_minor':max(0,-total)}
        if name=='list_credit_entries':return {'entries':deepcopy(rows)}
        row=next((r for r in rows if r['id']==args['transaction_id']),None)
        if row is None:raise ToolError('NOT_FOUND','Entry unavailable in own account.')
        if row['kind']!='adjustment' or row['reverse_of'] is not None or any(r['reverse_of']==row['id'] for r in rows):raise ToolError('PRECONDITION','Only an original unreversed adjustment can be reversed.')
        rev={'id':next_id(state,'entries','REV'),'account_id':a['id'],'kind':'adjustment','amount_minor':-row['amount_minor'],'reason':'reversal','reverse_of':row['id']}
        state['entries'].append(rev);return save_operation(state,name,args,rev)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
