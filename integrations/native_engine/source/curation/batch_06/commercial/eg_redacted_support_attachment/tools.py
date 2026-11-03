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
    if name=='inspect_document_fields':
        d=owned(state,'documents',args['document_id']);allowed=['invoice_id','invoice_date','merchant','product','total_minor','currency']
        return {'document_id':d['id'],'order_id':d['order_id'],'purchase_fields':{k:deepcopy(d['fields'][k]) for k in allowed},'private_field_names':['card_number','national_id']}
    if name=='get_case':return deepcopy(owned(state,'cases',args['case_id']))
    if name=='get_support_copy':return deepcopy(owned(state,'support_copies',args['copy_id']))
    if name=='attach_support_copy':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'documents',args['document_id']);c=owned(state,'cases',args['case_id']);allowed={'invoice_id','invoice_date','merchant','product','total_minor','currency'}
        if d['order_id']!=c['order_id'] or set(args['keep_fields'])!=allowed:raise ToolError('PRECONDITION','Matching order and exactly the six allowed purchase fields required.')
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current case version.')
        if any(x['source_document_id']==d['id'] and x['case_id']==c['id'] for x in own_rows(state,'support_copies')):raise ToolError('CONFLICT','Copy already attached.')
        copy={'id':next_id(state,'support_copies','COPY'),'owner_id':state['account_id'],'source_document_id':d['id'],'case_id':c['id'],'kind':'support_copy_not_original','fields':{k:deepcopy(d['fields'][k]) for k in args['keep_fields']}}
        state['support_copies'].append(copy);c['attachments'].append(copy['id']);c['version']+=1
        result={'copy_id':copy['id'],'case_id':c['id'],'version':c['version'],'retained_fields':args['keep_fields'],'external_sent':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
