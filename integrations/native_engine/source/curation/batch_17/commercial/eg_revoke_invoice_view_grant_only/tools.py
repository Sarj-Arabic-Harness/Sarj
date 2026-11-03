"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_17.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_invoice','list_view_grants']:
        i=owned(state,'invoices',args['invoice_id'])
        if name=='get_invoice':return deepcopy(i)
        return {'grants':[r for r in own_rows(state,'view_grants') if r['invoice_id']==i['id']]}
    if name in ['get_view_grant','revoke_view_grant']:
        if name=='revoke_view_grant':
            old=old_operation(state,name,args)
            if old is not None:return old
        g=owned(state,'view_grants',args['grant_id'])
        if name=='get_view_grant':return deepcopy(g)
        if g['version']!=args['expected_version']:raise ToolError('CONFLICT','Grant changed.')
        if g['status']!='active':raise ToolError('PRECONDITION','Only active grants need revocation.')
        g.update(status='revoked',version=g['version']+1);return save_operation(state,name,args,deepcopy(g))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
