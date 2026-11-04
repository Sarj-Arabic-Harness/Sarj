"""Local draft tools; reviewed policy and software integration are pending."""
import hashlib
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_case':return deepcopy(owned(state,'cases',args['case_id']))
    if name=='list_files':return {'files':[{k:f[k] for k in ['id','name','kind','sha256']} for f in own_rows(state,'files')]}
    if name=='attach_evidence':
        old=old_operation(state,name,args)
        if old is not None:return old
        c=owned(state,'cases',args['case_id'])
        if c['version']!=args['expected_version']:raise ToolError('CONFLICT','Stale evidence packet version.')
        selected=[owned(state,'files',f) for f in args['file_ids']]
        if any(f['kind'] not in ['invoice','damage_photo'] for f in selected):raise ToolError('PRECONDITION','Only invoice/damage photo evidence is permitted.')
        if any(hashlib.sha256(f['content'].encode()).hexdigest()!=f['sha256'] for f in selected):raise ToolError('PRECONDITION','Content fingerprint mismatch.')
        seen={a['sha256'] for a in c['attachments']};additions=[]
        for f in selected:
            if f['sha256'] not in seen:additions.append(dict(file_id=f['id'],sha256=f['sha256']));seen.add(f['sha256'])
        if not additions:raise ToolError('PRECONDITION','All selected content is already attached.')
        c['attachments'].extend(additions);c['version']+=1
        return save_operation(state,name,args,deepcopy(c))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
