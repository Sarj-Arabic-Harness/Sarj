"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_08.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_my_dues':return {'dues':own_rows(state,'dues')}
    if name=='get_fx_quote':return deepcopy(state['fx_quotes'][0])
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
