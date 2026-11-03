"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_12.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_learner','get_qualification_status']:
        l=owned(state,'learners',args['learner_id'])
        if name=='get_learner':return deepcopy(l)
        e=next((e for e in state['exams'] if e['id']==l['exam_id'] and e['learner_id']==l['id']),None)
        if e is None:raise ToolError('NOT_FOUND','Linked qualification record unavailable.')
        return deepcopy(e)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
