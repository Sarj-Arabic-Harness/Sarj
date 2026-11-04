"""Read-only synthetic refund inquiry tools; no processor connection."""
from copy import deepcopy
from runtime.types import ToolError, ToolResult
from domains.commercial.scenarios._shared import arguments, owned


def execute(state, name, args):
    contracts = {'list_orders': [], 'get_refund': ['order_id'], 'read_guide': ['document_id']}
    if name not in contracts:
        raise ToolError('INVALID_ARGUMENTS', 'Unknown tool.')
    arguments(args, contracts[name])
    if name == 'list_orders':
        return ToolResult({'orders': deepcopy([r for r in state['orders'] if r['customer_id'] == state['authenticated_customer_id']])})
    if name == 'read_guide':
        row = next((r for r in state['guides'] if r['document_id'] == args['document_id']), None)
    else:
        owned(state, 'orders', 'order_id', args['order_id'])
        row = next((r for r in state['refunds'] if r['order_id'] == args['order_id']), None)
    if row is None:
        raise ToolError('NOT_FOUND', 'Record is unavailable.')
    return ToolResult(deepcopy(row))
