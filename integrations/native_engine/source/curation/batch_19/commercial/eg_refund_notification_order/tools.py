"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_19.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_refund','list_refund_notifications']:
        r=owned(state,'refunds',args['refund_id'])
        if name=='get_refund':return deepcopy(r)
        return {'notifications':deepcopy(state['notifications'][r['id']])}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
