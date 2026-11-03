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
    if name=='list_recurring_options':return deepcopy(state['options'])
    if name=='get_payment_method':return deepcopy(owned(state,'payment_methods',args['payment_method_id']))
    if name=='list_my_plans':return {'plans':own_rows(state,'plans')}
    if name=='create_recurring_plan':
        old=old_operation(state,name,args)
        if old is not None:return old
        p=owned(state,'payment_methods',args['payment_method_id'])
        try:start=date.fromisoformat(args['start_date'])
        except ValueError:raise ToolError('INVALID_ARGUMENTS','Use an ISO date.')
        if not p['usable'] or start<=date(2026,10,31):raise ToolError('PRECONDITION','Usable saved alias and future start required.')
        if args['frequency']=='monthly' and start.day!=1:raise ToolError('PRECONDITION','Monthly schedule starts on Gregorian day 1.')
        if args['frequency']=='weekly' and start.weekday()!=4:raise ToolError('PRECONDITION','Weekly schedule starts on Friday.')
        if any(r['frequency']==args['frequency'] and r['cause']==args['cause'] for r in own_rows(state,'plans')):raise ToolError('CONFLICT','Existing matching plan; inspect it.')
        result={'id':next_id(state,'plans','PLAN'),'owner_id':state['account_id'],**{k:v for k,v in args.items() if k!='operation_key'},'status':'active_in_simulation','verification_charged':False,'donation_charged':False}
        state['plans'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
