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
    if name=='read_local_checklist':return deepcopy(state['checklist'])
    if name=='get_household':return deepcopy(owned(state,'households',args['household_id']))
    if name=='list_household_documents':
        owned(state,'households',args['household_id']);return {'documents':[d for d in own_rows(state,'documents') if d['household_id']==args['household_id']]}
    if name=='list_my_drafts':return {'applications':own_rows(state,'applications')}
    if name=='save_assistance_draft':
        old=old_operation(state,name,args)
        if old is not None:return old
        h=owned(state,'households',args['household_id'])
        for field,kind in [('income_document_id','income_summary'),('rent_document_id','rent_summary')]:
            d=owned(state,'documents',args[field])
            if d['household_id']!=h['id'] or d['kind']!=kind or d['period']!=state['checklist']['period'] or not d['redacted']:raise ToolError('PRECONDITION','Use matching current-period redacted documents from this household.')
        if args['include_sensitive_numbers']:raise ToolError('PRECONDITION','Local preparation excludes sensitive identity and account numbers.')
        if own_rows(state,'applications'):raise ToolError('CONFLICT','A draft exists; inspect before duplicating.')
        result={'id':next_id(state,'applications','HELP'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'local_draft','eligibility':None,'external_sent':False}
        state['applications'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
