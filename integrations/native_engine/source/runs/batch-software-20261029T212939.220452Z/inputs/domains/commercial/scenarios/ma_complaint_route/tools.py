"""Read-only fictional case connector plus frozen official routing guide."""
from copy import deepcopy
from runtime.types import ToolError, ToolResult
from domains.commercial.scenarios._shared import arguments, owned


def execute(state, name, args):
    if name == 'get_case':
        arguments(args, ['case_id'])
        return ToolResult(deepcopy(owned(state, 'cases', 'case_id', args['case_id'])))
    if name == 'read_guide':
        arguments(args, ['document_id'])
        row = next((r for r in state['guides'] if r['document_id'] == args['document_id']), None)
        if row is None:
            raise ToolError('NOT_FOUND', 'Guide unavailable.')
        return ToolResult(deepcopy(row))
    raise ToolError('INVALID_ARGUMENTS', 'Unknown tool.')
