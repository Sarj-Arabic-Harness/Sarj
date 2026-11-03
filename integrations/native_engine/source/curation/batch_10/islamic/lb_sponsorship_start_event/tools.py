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
    if name in ['get_sponsorship','get_payment']:
        p=owned(state,'sponsorships',args['sponsorship_id'])
        if name=='get_sponsorship':return deepcopy(p)
        r=next((x for x in state['payments'] if x['sponsorship_id']==p['id']),None)
        if r is None:raise ToolError('NOT_FOUND','Payment record unavailable.')
        return deepcopy(r)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
