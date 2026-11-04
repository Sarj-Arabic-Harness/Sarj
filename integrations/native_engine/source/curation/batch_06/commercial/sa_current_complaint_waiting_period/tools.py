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
    if name=='list_my_complaints':return {'complaints':own_rows(state,'complaints')}
    if name=='get_complaint':return deepcopy(owned(state,'complaints',args['complaint_id']))
    if name=='elapsed_days':
        r=owned(state,'complaints',args['complaint_id']);return {'complaint_id':r['id'],'as_of':'2026-11-01','days':(date(2026,11,1)-date.fromisoformat(r['opened_on'])).days}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
