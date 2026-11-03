"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_16.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_file':return deepcopy(owned(state,'files',args['file_id']))
    if name=='get_draft':return deepcopy(owned(state,'drafts',args['draft_id']))
    if name=='attach_safe_copy':
        old=old_operation(state,name,args)
        if old is not None:return old
        d=owned(state,'drafts',args['draft_id']);f=owned(state,'files',args['source_file_id'])
        if d['version']!=args['expected_version']:raise ToolError('CONFLICT','Draft changed.')
        if d['status']!='unsent' or not args['strip_metadata'] or f['format'] not in ['jpeg','jpg','bmp','gif','png'] or f['size_bytes']>2000000:raise ToolError('PRECONDITION','Need unsent draft, supported size/format and metadata stripping.')
        if any(x['source_file_id']==f['id'] and x['id'] in d['attachment_ids'] for x in state['files']):raise ToolError('CONFLICT','A copy of this source is already attached.')
        safe=deepcopy(f);safe.update(id=next_id(state,'files','SAFE'),metadata=[],source_file_id=f['id'])
        state['files'].append(safe);d['attachment_ids'].append(safe['id']);d['version']+=1
        return save_operation(state,name,args,{'file':deepcopy(safe),'draft':deepcopy(d)})
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
