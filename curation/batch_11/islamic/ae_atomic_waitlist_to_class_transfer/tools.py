"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_11.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_learning_status':
        l=owned(state,'learners',args['learner_id']);return {'learner':deepcopy(l),'waitlists':[w for w in own_rows(state,'waitlists') if w['learner_id']==l['id']]}
    if name=='list_classes':return {'classes':deepcopy(state['classes'])}
    if name=='transfer_waitlist':
        old=old_operation(state,name,args)
        if old is not None:return old
        l=owned(state,'learners',args['learner_id']);w=owned(state,'waitlists',args['waitlist_id']);c=next((c for c in state['classes'] if c['id']==args['class_id']),None)
        if w['learner_id']!=l['id'] or w['status']!='waiting' or c is None or c['id']==w['class_id']:raise ToolError('PRECONDITION','Wrong waitlist or class.')
        if c['seats']<1 or c['version']!=args['expected_version']:raise ToolError('CONFLICT','Capacity/version changed; waitlist retained.')
        if c['level']!=l['placement_level'] or not l['fees_covered'] or args['fee_minor']!=0:raise ToolError('PRECONDITION','Placement or fee condition unmet.')
        if state['enrollments']:raise ToolError('CONFLICT','Enrollment already exists.')
        row={'id':next_id(state,'enrollments','ENR'),'owner_id':state['account_id'],'learner_id':l['id'],'class_id':c['id'],'status':'enrolled_locally','charged':False};state['enrollments'].append(row)
        c['seats']-=1;c['version']+=1;w['status']='withdrawn_after_enrollment'
        return save_operation(state,name,args,{'enrollment_id':row['id'],'class_id':c['id'],'waitlist_status':w['status'],'status':row['status'],'charged':False})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
