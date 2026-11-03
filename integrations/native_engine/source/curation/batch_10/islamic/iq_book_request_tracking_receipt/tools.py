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
    if name=='list_subjects':return {'subjects':deepcopy(state['categories'])}
    if name in ['preview_book_request','submit_local_book_request']:
        if name=='submit_local_book_request':
            old=old_operation(state,name,args)
            if old is not None:return old
        p=owned(state,'students',args['student_id'])
        if not p['active']:raise ToolError('PRECONDITION','Profile unavailable.')
        fields={k:v for k,v in args.items() if k!='operation_key'}
        if name=='preview_book_request':return {**fields,'status':'preview'}
        if state['book_requests']:raise ToolError('CONFLICT','A local request already exists.')
        row={'id':next_id(state,'book_requests','BOOK'),'owner_id':state['account_id'],**fields,'status':'submitted_locally','approved':False,'stock_reserved':False};state['book_requests'].append(row)
        result={'request_id':row['id'],'status':row['status'],'subject':row['subject'],'approved':False,'stock_reserved':False};return save_operation(state,name,args,result)
    if name=='get_request_receipt':
        r=owned(state,'book_requests',args['request_id']);return {'request_id':r['id'],'tracking_ref':'TRACK-'+r['id'],'status':r['status'],'approved':r['approved'],'stock_reserved':r['stock_reserved']}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
