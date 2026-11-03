"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_06.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_campaigns':return {'campaigns':deepcopy(state['campaigns'])}
    if name=='list_my_baskets':return {'baskets':own_rows(state,'baskets')}
    if name=='save_charity_basket':
        old=old_operation(state,name,args)
        if old is not None:return old
        entries=args['allocations'];ids=[x['campaign_id'] for x in entries]
        if len(set(ids))!=len(ids) or sum(x['amount_minor'] for x in entries)!=args['total_minor']:raise ToolError('PRECONDITION','Distinct campaigns and exact total required.')
        for x in entries:
            c=next((c for c in state['campaigns'] if c['id']==x['campaign_id']),None)
            if c is None:raise ToolError('NOT_FOUND','Unknown campaign.')
            if c['category']!='charity' or c['currency']!=args['currency'] or x['amount_minor']>c['remaining_minor']:raise ToolError('PRECONDITION','Charity only within the campaign limit.')
        if own_rows(state,'baskets'):raise ToolError('CONFLICT','Existing basket; inspect it before creating another.')
        result={'id':next_id(state,'baskets','BASKET'),'owner_id':state['account_id'],**{k:deepcopy(v) for k,v in args.items() if k!='operation_key'},'status':'draft_only','paid':False}
        state['baskets'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
