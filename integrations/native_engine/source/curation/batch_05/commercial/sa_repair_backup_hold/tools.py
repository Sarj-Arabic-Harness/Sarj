"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_05.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_repair':return deepcopy(owned(state,'repairs',args['repair_id']))
    if name=='record_repair_hold':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'repairs',args['repair_id'])
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Read current repair version.')
        if args['authorize_reset'] or r['status']!='awaiting_customer_decision':raise ToolError('PRECONDITION','Only a protective hold is supported.')
        r['status']='on_hold';r['hold_reason']='awaiting_customer_backup';r['version']+=1
        result={k:r[k] for k in ['status','hold_reason','reset_authorized','version']};result['repair_id']=r['id']
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
