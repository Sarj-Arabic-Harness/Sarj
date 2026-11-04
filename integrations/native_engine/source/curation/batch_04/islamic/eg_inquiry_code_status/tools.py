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
    if name=='list_my_inquiries':return {'inquiries':[{k:r[k] for k in ['id','topic']} for r in own_rows(state,'inquiries')]}
    if name=='get_inquiry':return deepcopy(owned(state,'inquiries',args['inquiry_id']))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
