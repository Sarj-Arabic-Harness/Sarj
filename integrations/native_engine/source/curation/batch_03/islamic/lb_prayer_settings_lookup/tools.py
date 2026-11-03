"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_03.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='list_methods': return {'methods':[{'id':'MWL','name':'رابطة العالم الإسلامي'},{'id':'EGYPTIAN','name':'الهيئة المصرية العامة للمساحة'}]}
    if name=='get_test_times':
        row=next((r for r in state['timetables'] if all(r[k]==v for k,v in args.items())),None)
        if row is None: raise ToolError('NOT_FOUND','No frozen test timetable for those settings.')
        return deepcopy(row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
