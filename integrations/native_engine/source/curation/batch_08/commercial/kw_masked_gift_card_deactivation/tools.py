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
    if name=='list_my_gift_cards':return {'cards':own_rows(state,'gift_cards')}
    if name=='get_gift_card':return deepcopy(owned(state,'gift_cards',args['gift_card_id']))
    if name=='deactivate_gift_card':
        old=old_operation(state,name,args)
        if old is not None:return old
        c=owned(state,'gift_cards',args['gift_card_id'])
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Version changed.')
        if c['status']!='active':raise ToolError('PRECONDITION','Card already disabled.')
        c['status']='disabled';c['version']+=1
        return save_operation(state,name,args,{'gift_card_id':c['id'],'status':c['status'],'balance_minor':c['balance_minor'],'currency':c['currency'],'reactivatable':False,'version':c['version']})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
