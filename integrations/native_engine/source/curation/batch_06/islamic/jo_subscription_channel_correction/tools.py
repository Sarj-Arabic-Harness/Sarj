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
    if name=='list_channels':return {'channels':['whatsapp','telegram']}
    if name=='get_alias':return deepcopy(owned(state,'aliases',args['alias_id']))
    if name=='list_my_preferences':return {'preferences':own_rows(state,'preferences')}
    if name=='save_notification_preference':
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'aliases',args['alias_id'])
        if a['channel']!=args['channel'] or args['share_phone']:raise ToolError('PRECONDITION','Use the matching stored channel alias without phone sharing.')
        if own_rows(state,'preferences'):raise ToolError('CONFLICT','Preference already saved.')
        result={'id':next_id(state,'preferences','PREF'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'saved_locally','external_joined':False}
        state['preferences'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
