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
    if name=='get_visit':return deepcopy(owned(state,'visits',args['visit_id']))
    if name=='read_visit_document':return deepcopy(owned(state,'documents',args['document_id']))
    if name=='list_admin_drafts':return {'drafts':own_rows(state,'complaints')}
    if name=='save_admin_complaint':
        old=old_operation(state,name,args)
        if old is not None:return old
        v=owned(state,'visits',args['visit_id']);d=owned(state,'documents',args['evidence_id'])
        if d['visit_id']!=v['id']:raise ToolError('PRECONDITION','Evidence belongs to another visit.')
        if args['include_employee_name']:raise ToolError('PRECONDITION','This minimal local form does not store employee identities.')
        if own_rows(state,'complaints'):raise ToolError('CONFLICT','A draft already exists.')
        row={'id':next_id(state,'complaints','ADM'),'owner_id':state['account_id'],**{k:args[k] for k in ['visit_id','category','requested_resolution','evidence_id','include_employee_name']},'status':'local_draft','external_submission':False}
        state['complaints'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
