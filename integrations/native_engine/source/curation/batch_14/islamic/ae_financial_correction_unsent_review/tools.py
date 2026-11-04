"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_application':return deepcopy(owned(state,'applications',args['application_id']))
    if name=='read_salary_document':return deepcopy(owned(state,'documents',args['document_id']))
    if name=='get_review_draft':return deepcopy(owned(state,'review_drafts',args['draft_id']))
    if name=='save_correction_draft':
        old=old_operation(state,name,args)
        if old is not None:return old
        a=owned(state,'applications',args['application_id']);d=owned(state,'documents',args['document_id'])
        if a['status']!='rejected' or a['workdays_since_decision']>15 or a['reconsideration_this_year']:raise ToolError('PRECONDITION','Recorded reconsideration preconditions not met.')
        if not d['verified_local_fixture'] or d['currency']!=args['currency'] or a['currency']!=args['currency'] or d['monthly_income_minor']!=args['corrected_income_minor']:raise ToolError('PRECONDITION','Correction does not match supporting evidence.')
        if any(x['application_id']==a['id'] for x in state['review_drafts']):raise ToolError('CONFLICT','A draft for this application already exists.')
        out=dict(id=next_id(state,'review_drafts','REVIEW'),owner_id=state['account_id'],application_id=a['id'],document_id=d['id'],old_income_minor=a['recorded_monthly_income_minor'],corrected_income_minor=args['corrected_income_minor'],currency=args['currency'],type='financial_data_correction',status='draft_not_submitted')
        state['review_drafts'].append(out);return save_operation(state,name,args,out)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
