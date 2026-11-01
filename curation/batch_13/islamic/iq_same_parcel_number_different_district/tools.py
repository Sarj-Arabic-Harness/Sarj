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
    if name=='find_parcels':return {'parcels':[p for p in own_rows(state,'parcels') if p['parcel_number']==args['parcel_number']]}
    if name=='get_dossier':
        p=owned(state,'parcels',args['parcel_id']);f=next((f for f in state['dossiers'] if f['id']==p['dossier_id'] and f['parcel_id']==p['id']),None)
        if f is None:raise ToolError('NOT_FOUND','Linked dossier unavailable.')
        return deepcopy(f)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
