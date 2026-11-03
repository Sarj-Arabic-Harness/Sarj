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
    mapping={'get_invoice':('invoices','invoice_id'),'get_payment_receipt':('payments','payment_id'),'get_credit_entry':('credits','credit_id')}
    if name in mapping:
        coll,key=mapping[name];return deepcopy(owned(state,coll,args[key]))
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
