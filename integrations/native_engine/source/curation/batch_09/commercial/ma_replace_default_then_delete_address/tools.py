"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_09.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_my_addresses':return {'addresses':own_rows(state,'addresses')}
    if name=='get_profile':return deepcopy(own_rows(state,'profiles')[0])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name in ['set_default_address','delete_saved_address']:
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'addresses',args['address_id']);p=owned(state,'profiles','PROFILE-79')
        if p['version']!=args['expected_profile_version']:raise ToolError('CONFLICT','Profile version changed.')
        if name=='set_default_address':
            p['default_address_id']=a['id'];p['version']+=1
            result={'default_address_id':a['id'],'profile_version':p['version']}
        else:
            if p['default_address_id']==a['id']:raise ToolError('PRECONDITION','Choose another default before deletion.')
            state['addresses']=[r for r in state['addresses'] if r['id']!=a['id']];p['version']+=1
            result={'deleted_address_id':a['id'],'default_address_id':p['default_address_id'],'profile_version':p['version'],'orders_unchanged':True}
        save_operation(state,name,args,result);return result
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
