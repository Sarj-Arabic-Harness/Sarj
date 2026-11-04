"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_08.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_draft':return deepcopy(owned(state,'drafts',args['draft_id']))
    if name=='list_my_documents':return {'documents':own_rows(state,'documents')}
    if name=='attach_document':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'drafts',args['draft_id']);f=owned(state,'documents',args['document_id'])
        if d['version']!=args['expected_version'] or f['content_digest']!=args['expected_digest']:raise ToolError('CONFLICT','Version or content digest changed; inspect again.')
        candidates=[r for r in own_rows(state,'documents') if r['property_ref']==d['property_ref'] and r['kind']=='cover' and r['signed']]
        if d['status']!='local_draft' or not candidates or f['id']!=max(candidates,key=lambda r:r['revision'])['id']:raise ToolError('PRECONDITION','Use latest signed cover for this property.')
        if d['attachment_manifest']:raise ToolError('CONFLICT','Draft already has an attachment.')
        d['attachment_manifest']=[{'document_id':f['id'],'content_digest':f['content_digest']}];d['version']+=1
        return save_operation(state,name,args,{'draft_id':d['id'],'document_id':f['id'],'content_digest':f['content_digest'],'version':d['version'],'submitted':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
