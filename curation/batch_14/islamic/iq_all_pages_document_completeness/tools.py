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
    if name in ['get_dossier','list_attachments']:
        d=owned(state,'dossiers',args['dossier_id'])
        if name=='get_dossier':return deepcopy(d)
        return deepcopy(state['attachment_pages'][args['cursor']])
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
