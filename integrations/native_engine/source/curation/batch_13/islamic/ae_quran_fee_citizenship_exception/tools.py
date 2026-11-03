"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_13.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_learner','get_fee_quote']:
        l=owned(state,'learners',args['learner_id'])
        if name=='get_learner':return deepcopy(l)
        q=next((q for q in state['quotes'] if q['learner_id']==l['id']),None)
        if q is None:raise ToolError('NOT_FOUND','Quote unavailable.')
        return {k:deepcopy(q[k]) for k in ['id','amount_minor','currency','basis','paid']}
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
