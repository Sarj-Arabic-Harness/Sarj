"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_10.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_case':return deepcopy(owned(state,'cases',args['case_id']))
    if name=='list_case_files':
        owned(state,'cases',args['case_id']);return {'files':[f for f in own_rows(state,'files') if f['case_id']==args['case_id']]}
    if name=='attach_local_file':
        old=old_operation(state,name,args)
        if old is not None:return old
        c=owned(state,'cases',args['case_id']);f=owned(state,'files',args['file_id'])
        if c['status']!='local_draft' or c['version']!=args['case_version']:raise ToolError('CONFLICT','Draft status/version changed.')
        if f['case_id']!=c['id'] or f['format'] not in ['jpeg','jpg','bmp','gif','png'] or f['size_bytes']>2000000:raise ToolError('PRECONDITION','File case, format or size is unsuitable.')
        if f['digest']!=args['expected_digest']:raise ToolError('CONFLICT','File content reference changed.')
        if state['attachment_links']:raise ToolError('CONFLICT','Draft already has an attachment.')
        row={'id':next_id(state,'attachment_links','ATT'),'owner_id':state['account_id'],'case_id':c['id'],'file_id':f['id'],'digest':f['digest'],'submitted':False};state['attachment_links'].append(row)
        result={'link_id':row['id'],'case_id':c['id'],'file_id':f['id'],'digest':f['digest'],'submitted':False};return save_operation(state,name,args,result)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
