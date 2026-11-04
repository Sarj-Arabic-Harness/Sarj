"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_14.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_certificate':return deepcopy(owned(state,'certificates',args['certificate_id']))
    if name=='list_assistance':return {'as_of':state['clock_date'],'entries':own_rows(state,'assistance')}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
