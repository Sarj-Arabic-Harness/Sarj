"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_04.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_sponsorship':return deepcopy(owned(state,'sponsorships',args['sponsorship_id']))
    if name=='list_my_letters':return {'letters':own_rows(state,'letters')}
    if name=='queue_liaison_letter':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'sponsorships',args['sponsorship_id'])
        if r['status']!='active' or args['include_phone'] or args['external_send']:raise ToolError('PRECONDITION','Local liaison letter without phone or external send only.')
        if any(x['sponsorship_id']==r['id'] for x in own_rows(state,'letters')):raise ToolError('CONFLICT','A letter already exists; inspect it before creating another.')
        result={'id':next_id(state,'letters','LETTER'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'queued_locally'}
        state['letters'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
