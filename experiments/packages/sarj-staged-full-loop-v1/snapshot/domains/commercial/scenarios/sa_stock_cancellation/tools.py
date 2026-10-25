"""Local synthetic stock-cancellation tools; no network or official retailer API."""
from copy import deepcopy
from runtime.types import ToolError, ToolResult
from domains.commercial.scenarios._shared import arguments, owned, replay_record


def execute(state, name, args):
    contracts = {'get_order': ['order_id'], 'quote_cancellation': ['order_id', 'line_id'],
                 'cancel_line': ['order_id', 'line_id', 'quote_id', 'operation_key'], 'find_cancellations': ['order_id']}
    if name not in contracts:
        raise ToolError('INVALID_ARGUMENTS', 'Unknown tool.')
    arguments(args, contracts[name])
    order = owned(state, 'orders', 'order_id', args['order_id'])
    if name == 'get_order':
        return ToolResult(deepcopy(order))
    if name == 'find_cancellations':
        return ToolResult({'order_id': args['order_id'], 'cancellations': deepcopy([r for r in state['cancellations'] if r['order_id'] == args['order_id']])})
    quote = next((q for q in state['quotes'] if q['order_id'] == args['order_id'] and q['line_id'] == args['line_id']), None)
    if quote is None:
        raise ToolError('PRECONDITION', 'This line has no cancellation quote.')
    if name == 'quote_cancellation':
        return ToolResult(deepcopy(quote))
    signature = {k: args[k] for k in ('order_id', 'line_id', 'quote_id')}
    old = replay_record(state['cancellations'], args['operation_key'], signature)
    if old:
        return ToolResult(old)
    line = next((r for r in order['lines'] if r['line_id'] == args['line_id']), None)
    if (args['quote_id'] != quote['quote_id'] or not line or line['availability'] != 'out_of_stock'
            or line['status'] != 'active' or any(r['order_id'] == args['order_id'] and r['line_id'] == args['line_id'] for r in state['cancellations'])):
        raise ToolError('PRECONDITION', 'Quote or current line state does not permit this cancellation.')
    row = dict(quote, cancellation_id='SC-1', operation_key=args['operation_key'], request=signature, status='cancelled')
    refund = {'refund_id': 'SR-1', 'cancellation_id': 'SC-1', 'order_id': args['order_id'], 'line_id': args['line_id'],
              'amount_minor': quote['refund_minor'], 'currency': quote['currency'], 'status': 'pending', 'destination': quote['destination']}
    line['status'] = 'cancelled'
    state['cancellations'].append(row)
    state['refunds'].append(refund)
    return ToolResult(deepcopy(row), committed=True)
