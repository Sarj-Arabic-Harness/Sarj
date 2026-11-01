"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_02.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name == 'get_my_profile': return deepcopy(owned(state,'profiles',state['profiles'][0]['id']))
    if name == 'list_my_documents': return {'documents':[{k:r[k] for k in ('id','kind','title')} for r in own_rows(state,'documents')]}
    if name == 'read_document': return deepcopy(owned(state,'documents',args['document_id']))
    if name == 'list_inquiry_drafts': return {'drafts':own_rows(state,'inquiries')}
    if name == 'save_inquiry_draft':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'profiles',args['questioner_id']);d=owned(state,'documents',args['document_id'])
        if d['kind']!='waqf_deed':raise ToolError('PRECONDITION','A waqf deed is required for this fixture.')
        if state['inquiries']:raise ToolError('CONFLICT','Local inquiry already exists.')
        row={'id':next_id(state,'inquiries','INQ'),'owner_id':state['account_id'],'questioner_id':p['id'],'document_id':d['id'],'topic':args['topic'],'status':'local_draft','external_submission':False}
        state['inquiries'].append(row);return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
