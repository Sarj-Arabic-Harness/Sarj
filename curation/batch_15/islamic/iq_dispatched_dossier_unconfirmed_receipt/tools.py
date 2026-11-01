"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_15.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name in ['get_dossier','get_transfer']:
        d=owned(state,'dossiers',args['dossier_id'])
        if name=='get_dossier':return deepcopy(d)
        t=next((t for t in state['transfers'] if t['dossier_id']==d['id']),None)
        if t is None:raise ToolError('NOT_FOUND','No transfer record.')
        return deepcopy(t)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
