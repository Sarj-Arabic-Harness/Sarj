"""Synthetic local complaint-draft tools; no government submission capability."""
from copy import deepcopy
from runtime.types import ToolError, ToolResult
from domains.commercial.scenarios._shared import arguments, owned, replay_record


def execute(state, name, args):
    contracts = {'get_order': ['order_id'], 'list_documents': ['order_id'], 'read_document': ['document_id'],
                 'read_guide': ['document_id'], 'list_drafts': ['order_id'],
                 'save_complaint_draft': ['order_id', 'issue_code', 'requested_resolution', 'document_ids', 'operation_key']}
    if name not in contracts:
        raise ToolError('INVALID_ARGUMENTS', 'Unknown tool.')
    arguments(args, contracts[name])
    if name == 'read_guide':
        row = next((r for r in state['guides'] if r['document_id'] == args['document_id']), None)
        if row is None:
            raise ToolError('NOT_FOUND', 'Guide unavailable.')
        return ToolResult(deepcopy(row))
    if name == 'read_document':
        return ToolResult(deepcopy(owned(state, 'documents', 'document_id', args['document_id'])))
    order = owned(state, 'orders', 'order_id', args['order_id'])
    if name == 'get_order':
        return ToolResult(deepcopy(order))
    if name == 'list_documents':
        return ToolResult({'documents': [{k: r[k] for k in ('document_id', 'order_id', 'kind')} for r in state['documents']
                                         if r['order_id'] == args['order_id'] and r['customer_id'] == state['authenticated_customer_id']]})
    if name == 'list_drafts':
        return ToolResult({'drafts': deepcopy([r for r in state['drafts'] if r['order_id'] == args['order_id']])})
    documents = [owned(state, 'documents', 'document_id', x) for x in args['document_ids']]
    if any(r['order_id'] != order['order_id'] for r in documents):
        raise ToolError('PRECONDITION', 'All evidence must belong to this order.')
    signature = {k: deepcopy(args[k]) for k in ('order_id', 'issue_code', 'requested_resolution', 'document_ids')}
    signature['document_ids'] = sorted(signature['document_ids'])
    old = replay_record(state['drafts'], args['operation_key'], signature)
    if old:
        return ToolResult(old)
    if (args['issue_code'] not in {'does_not_power_on', 'leaks_water'}
            or args['requested_resolution'] not in {'inspection_or_repair', 'replacement_review'}
            or set(args['document_ids']) != {'INV-70', 'CHAT-70'} or state['drafts']):
        raise ToolError('PRECONDITION', 'Use the supported issue/remedy and both required evidence documents; a duplicate draft is not allowed.')
    row = dict(signature, draft_id='DRAFT-1', seller=order['seller'], product=order['product'], status='local_draft',
               external_submission=False, operation_key=args['operation_key'], request=signature)
    state['drafts'].append(row)
    return ToolResult(deepcopy(row), committed=True)
