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
    if name=='get_pledge':return deepcopy(owned(state,'pledges',args['pledge_id']))
    if name=='quote_increase':
        p=owned(state,'pledges',args['pledge_id'])
        if args['proposed_minor']!=4500 or args['effective_period']!='2026-12':raise ToolError('PRECONDITION','Only this local December preview is offered.')
        return {'pledge_id':p['id'],'current_minor':p['monthly_minor'],'proposed_minor':4500,'currency':p['currency'],'effective_period':'2026-12','current_version':p['version']}
    if name=='update_pledge':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'pledges',args['pledge_id'])
        if p['version']!=args['expected_version']:raise ToolError('CONFLICT','Version changed.')
        if p['status']!='active' or p['currency']!='USD' or args['effective_period']!='2026-12':raise ToolError('PRECONDITION','Only the local December active-pledge change is offered.')
        p['monthly_minor']=args['monthly_minor'];p['effective_period']=args['effective_period'];p['version']+=1
        return save_operation(state,name,args,{'pledge_id':p['id'],'monthly_minor':p['monthly_minor'],'currency':p['currency'],'effective_period':p['effective_period'],'version':p['version']})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
