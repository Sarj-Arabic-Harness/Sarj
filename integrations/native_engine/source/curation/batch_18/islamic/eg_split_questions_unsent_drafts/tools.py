"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_18.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_note':return deepcopy(owned(state,'notes',args['note_id']))
    if name=='list_note_drafts':
        n=owned(state,'notes',args['note_id']);return {'drafts':[deepcopy(d) for d in own_rows(state,'drafts') if d['source_note_id']==n['id']]}
    if name=='create_question_drafts':
        old=old_operation(state,name,args)
        if old is not None:return old
        n=owned(state,'notes',args['note_id'])
        if n['status']!='local_note' or len(n['questions'])!=2 or set(args['question_ids'])!={q['id'] for q in n['questions']}:raise ToolError('PRECONDITION','Select both distinct stored questions; no rewriting.')
        if any(d['source_note_id']==n['id'] for d in state['drafts']):raise ToolError('PRECONDITION','Draft pair already exists for this note.')
        rows=[]
        for q in n['questions']:
            d={'id':next_id(state,'drafts','DRAFT'),'owner_id':state['account_id'],'questions':[deepcopy(q)],'status':'unsent_draft','source_note_id':n['id']}
            state['drafts'].append(d);rows.append(deepcopy(d))
        return save_operation(state,name,args,{'drafts':rows})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
