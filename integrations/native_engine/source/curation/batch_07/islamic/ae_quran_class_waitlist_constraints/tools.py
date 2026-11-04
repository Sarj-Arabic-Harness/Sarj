"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_learner':return deepcopy(owned(state,'learners',args['learner_id']))
    if name=='list_classes':return {'classes':deepcopy(state['classes'])}
    if name=='list_my_waitlist':return {'waitlist':own_rows(state,'waitlist')}
    if name=='join_waitlist':
        old=old_operation(state,name,args)
        if old is not None:return old
        l=owned(state,'learners',args['learner_id']);c=next((c for c in state['classes'] if c['id']==args['class_id']),None)
        if c is None:raise ToolError('NOT_FOUND','Unknown class.')
        if c['seats']!=0 or c['level']!=l['level']:raise ToolError('PRECONDITION','Waitlist requires a full class at the learner level.')
        if any(w['learner_id']==l['id'] and w['class_id']==c['id'] for w in own_rows(state,'waitlist')):raise ToolError('CONFLICT','Already waiting.')
        result={'id':next_id(state,'waitlist','WAIT'),'owner_id':state['account_id'],'learner_id':l['id'],'class_id':c['id'],'status':'waiting','enrolled':False,'paid':False}
        state['waitlist'].append(result);return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
