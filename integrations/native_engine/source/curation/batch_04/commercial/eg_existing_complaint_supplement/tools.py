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
    if name=='get_case':return deepcopy(owned(state,'cases',args['case_id']))
    if name=='list_order_documents':
        if not any(c['order_id']==args['order_id'] for c in own_rows(state,'cases')):raise ToolError('NOT_FOUND','Order unavailable.')
        return {'documents':[d for d in own_rows(state,'documents') if d['order_id']==args['order_id']]}
    if name=='append_supplement':
        old=old_operation(state,name,args)
        if old is not None:return old
        c=owned(state,'cases',args['case_id']);d=owned(state,'documents',args['document_id'])
        if d['order_id']!=c['order_id'] or not d['redacted']:raise ToolError('PRECONDITION','Use a matching owned redacted document.')
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current version.')
        if d['id'] in c['supplements']:raise ToolError('CONFLICT','Document already attached; do not duplicate.')
        c['supplements'].append(d['id']);c['version']+=1
        result={'case_id':c['id'],'document_id':d['id'],'version':c['version'],'status':c['status'],'external_sent':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
