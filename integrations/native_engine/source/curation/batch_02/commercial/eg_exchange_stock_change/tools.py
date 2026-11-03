"""Local draft tools; reviewed policy and software integration are pending."""
from pathlib import Path
from copy import deepcopy
from datetime import date
from curation.batch_02.support import checked, owned, own_rows, old_operation, save_operation, next_id, exact
from runtime.types import ToolError

@checked(Path(__file__).parent)
def execute(state, name, args):
    if name == 'read_guide':
        return deepcopy(state['guide'])
    if name=='get_order':return deepcopy(owned(state,'orders',args['order_id']))
    if name=='list_variants':return {'variants':deepcopy(state['variants'])}
    if name=='list_exchanges':return {'exchanges':own_rows(state,'exchanges')}
    if name=='create_exchange':
        old=old_operation(state,name,args)
        if old is not None:return old
    if name in ['quote_exchange','create_exchange']:
        o=owned(state,'orders',args['order_id']);v=next((r for r in state['variants'] if r['id']==args['variant_id']),None)
        if v is None:raise ToolError('NOT_FOUND','Variant unavailable.')
        elapsed=(date.fromisoformat(state['today'])-date.fromisoformat(o['delivered_on'])).days
        if o['line_id']!=args['line_id'] or not o['unused'] or not o['tags_present'] or not 0<=elapsed<=14:
            raise ToolError('PRECONDITION','Not eligible under this synthetic merchant policy.')
        if v['available']<1:raise ToolError('PRECONDITION','Replacement out of stock; no change committed.')
        if name=='quote_exchange':return {'order_id':o['id'],'line_id':o['line_id'],'variant_id':v['id'],'variant_version':v['version'],'difference_minor':v['price_minor']-o['paid_minor'],'currency':o['currency'],'return_required':True,'shipment_created':False}
        if o['exchange_requested']:raise ToolError('CONFLICT','Exchange already requested.')
        if v['version']!=args['variant_version']:raise ToolError('CONFLICT','Stale inventory version.')
        if v['price_minor']!=o['paid_minor']:raise ToolError('PRECONDITION','This fixture supports same-price exchanges only.')
        row={'id':next_id(state,'exchanges','EX'),'owner_id':state['account_id'],'order_id':o['id'],'line_id':o['line_id'],'variant_id':v['id'],'quantity':1,'difference_minor':0,'currency':o['currency'],'status':'exchange_requested','return_required':True,'shipped':False,'refund_issued':False}
        v['available']-=1;v['version']+=1;o['exchange_requested']=True;state['exchanges'].append(row)
        return save_operation(state,name,args,row)
    raise ToolError('UNKNOWN_TOOL', 'Tool not offered.')
