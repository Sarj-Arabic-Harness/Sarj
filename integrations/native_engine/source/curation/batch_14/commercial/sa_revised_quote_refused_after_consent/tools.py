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
    if name in ['get_quote','get_job','authorize_repair']:
        if name=='authorize_repair':
            old=old_operation(state,name,args)
            if old is not None:return old
        j=owned(state,'jobs',args['job_id'])
        if name=='get_job':return deepcopy(j)
        q=next((q for q in state['quotes'] if q['job_id']==j['id']),None)
        if q is None:raise ToolError('NOT_FOUND','Quote unavailable.')
        if name=='get_quote':return deepcopy(q)
        if q['version']!=args['expected_quote_version'] or q['amount_minor']!=args['amount_minor']:raise ToolError('CONFLICT','Quote version/amount changed; no authorization committed.')
        if j['authorized']:raise ToolError('PRECONDITION','Job already authorized.')
        j.update(status='authorized_locally',authorized=True,authorized_amount_minor=args['amount_minor'])
        return save_operation(state,name,args,deepcopy(j))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
