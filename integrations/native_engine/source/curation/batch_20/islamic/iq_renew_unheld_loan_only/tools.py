"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_20.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_loan':return deepcopy(owned(state,'loans',args['loan_id']))
    if name=='get_renewal_rules':return deepcopy(state['renewal_rules'])
    if name=='renew_loan':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'loans',args['loan_id']);p=state['renewal_rules']
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale loan.')
        expected=(date.fromisoformat(r['due_on'])+timedelta(days=p['extension_days'])).isoformat()
        if r['status']!='active' or r['other_reader_hold'] or r['renewals_used']>=p['maximum_renewals'] or args['new_due_on']!=expected:raise ToolError('PRECONDITION','Loan ineligible or wrong extension date.')
        r.update(due_on=expected,renewals_used=r['renewals_used']+1,version=r['version']+1)
        return save_operation(state,name,args,r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
