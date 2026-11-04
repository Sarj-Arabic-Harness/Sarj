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
    if name in ['get_invoice','get_product_warranty']:
        i=owned(state,'invoices',args['invoice_id'])
        if name=='get_invoice':return deepcopy(i)
        t=next((t for t in state['product_terms'] if t['product_id']==i['product_id']),None)
        if t is None:raise ToolError('NOT_FOUND','Warranty lookup unavailable.')
        return deepcopy(t)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
