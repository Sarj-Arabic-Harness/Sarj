"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_06.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='search_mosques':return {'mosques':[deepcopy(m) for m in state['mosques'] if m['name']==args['name']]}
    if name=='list_my_reports':
        if not any(m['id']==args['mosque_id'] for m in state['mosques']):raise ToolError('NOT_FOUND','Unknown mosque.')
        return {'reports':[r for r in own_rows(state,'reports') if r['mosque_id']==args['mosque_id']]}
    if name=='get_report':return deepcopy(owned(state,'reports',args['report_id']))
    if name=='append_followup':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'reports',args['report_id'])
        if r['version']!=args['expected_version']:raise ToolError('CONFLICT','Read the latest report.')
        if r['status']!='open':raise ToolError('PRECONDITION','Only open reports accept follow-up.')
        note='التسرب قرب موضع الوضوء ما زال مستمراً.'
        if note in r['updates']:raise ToolError('CONFLICT','Note already recorded.')
        r['updates'].append(note);r['version']+=1
        result={'report_id':r['id'],'version':r['version'],'status':r['status'],'update_count':len(r['updates']),'external_sent':False}
        return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
