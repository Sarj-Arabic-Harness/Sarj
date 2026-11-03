"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from curation.batch_07.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_invoice':return deepcopy(owned(state,'invoices',args['invoice_id']))
    if name=='get_credit_note':
        c=next((c for c in state['credit_notes'] if c['id']==args['credit_note_id']),None)
        if c is None:raise ToolError('NOT_FOUND','Credit note unavailable.')
        owned(state,'invoices',c['invoice_id']);return deepcopy(c)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
