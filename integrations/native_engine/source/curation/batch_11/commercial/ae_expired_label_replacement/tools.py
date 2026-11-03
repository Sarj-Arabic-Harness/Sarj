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
    if name in ['get_return','list_return_labels']:
        r=owned(state,'returns',args['return_id'])
        if name=='get_return':return deepcopy(r)
        return {'labels':[l for l in own_rows(state,'labels') if l['return_id']==r['id']]}
    if name=='replace_expired_label':
        old=old_operation(state,name,args)
        if old is not None:return old
        r=owned(state,'returns',args['return_id']);l=owned(state,'labels',args['old_label_id'])
        if r['status']!='open' or r['received'] or r['refunded'] or l['return_id']!=r['id']:raise ToolError('PRECONDITION','Return/label cannot be replaced.')
        if l['status']!='expired' or l['version']!=args['expected_version']:raise ToolError('CONFLICT','Label status/version changed.')
        if args['fee_minor']!=0:raise ToolError('PRECONDITION','Replacement fee is zero.')
        if state['replacement_labels']:raise ToolError('CONFLICT','Replacement exists.')
        row={'id':next_id(state,'replacement_labels','LBL-NEW'),'owner_id':state['account_id'],'return_id':r['id'],'method':args['method'],'status':'active_local_reference','fee_minor':0};state['replacement_labels'].append(row);l['status']='revoked';l['version']+=1
        return save_operation(state,name,args,{'label_id':row['id'],'return_id':r['id'],'old_label_status':'revoked','method':row['method'],'status':row['status'],'fee_minor':0})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
