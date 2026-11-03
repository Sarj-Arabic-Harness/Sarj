"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_15.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_payment_methods':return {'payment_methods':own_rows(state,'payment_methods')}
    if name in ['get_subscription','set_subscription_method']:
        if name=='set_subscription_method':
            old=old_operation(state,name,args)
            if old is not None:return old
        s=owned(state,'subscriptions',args['subscription_id'])
        if name=='get_subscription':return deepcopy(s)
        p=owned(state,'payment_methods',args['payment_method_id'])
        if s['version']!=args['expected_version']:raise ToolError('CONFLICT','Subscription changed.')
        if not p['usable'] or s['managed_payments'] or s['status']!='active':raise ToolError('PRECONDITION','Subscription or saved method not eligible for this narrow update.')
        s.update(default_payment_method=p['id'],version=s['version']+1);return save_operation(state,name,args,deepcopy(s))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
