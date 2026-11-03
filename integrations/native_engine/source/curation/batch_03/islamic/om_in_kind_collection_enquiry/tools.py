"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_03.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_my_contact': return deepcopy(own_rows(state,'contacts')[0])
    if name=='list_my_addresses': return {'addresses':own_rows(state,'addresses')}
    if name=='get_address': return deepcopy(owned(state,'addresses',args['address_id']))
    if name=='list_collection_enquiries': return {'enquiries':own_rows(state,'collections')}
    if name=='save_collection_enquiry':
        old=old_operation(state,name,args)
        if old is not None:return old
        owned(state,'contacts',args['contact_id']);addr=owned(state,'addresses',args['address_id'])
        if addr['governorate']!='Muscat' or addr['wilaya']!='Bawshar':raise ToolError('PRECONDITION','Outside this fixture service area.')
        if own_rows(state,'collections'):raise ToolError('CONFLICT','An enquiry already exists.')
        row={'id':next_id(state,'collections','COL'),'owner_id':state['account_id'],**{k:args[k] for k in ['contact_id','address_id','item','boxes']},'email':None,'status':'local_enquiry_saved','pickup_confirmed':False,'external_submission':False}
        state['collections'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
