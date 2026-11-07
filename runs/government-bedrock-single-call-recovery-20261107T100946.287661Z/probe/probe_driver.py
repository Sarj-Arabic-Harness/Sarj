from pathlib import Path
from datetime import datetime,timezone
import json,sys,hashlib
ROOT=Path('/workspace/Sarj');sys.path.insert(0,str(ROOT))
from runtime.government_bedrock import BedrockTransport,BedrockError,ConverseSession
D=ROOT/'runs'/('government-bedrock-single-call-recovery-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ'))
(D/'probe').mkdir(parents=True);Path('/tmp/sarj-single-call-recovery-path').write_text(str(D)+'\n')
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
model='us.anthropic.claude-sonnet-4-6'
session=ConverseSession('', '', 'Please call alpha and beta to read their status. Do not invent their results.', [
 {'name':n,'description':'Read the status of '+n,'parameters':{'type':'object','properties':{},'additionalProperties':False}} for n in ('alpha','beta')])
payload=session.request(128)
payload['additionalModelRequestFields']={'tool_choice':{'type':'auto','disable_parallel_tool_use':True}}
save(D/'probe/plan.json',{'purpose':'One bounded provider compatibility probe; no benchmark task or government facts','model':model,'region':'us-east-1','max_requests':1,'max_output_tokens':128,'timeout_seconds':60,'automatic_retries':0,'tools_execute':False,'created_at_utc':datetime.now(timezone.utc).isoformat()})
save(D/'probe/request.json',payload)
try:
 raw=BedrockTransport('SARJ_BEDROCK_API_KEY','us-east-1',model)(payload,60)
 retained={k:raw[k] for k in ('output','stopReason','usage','metrics','additionalModelResponseFields') if k in raw};save(D/'probe/response.json',retained)
 calls=[b['toolUse'] for b in retained['output']['message']['content'] if 'toolUse' in b]
 result={'request_accepted':True,'proposed_calls':len(calls),'tool_names':[c['name'] for c in calls],'stop_reason':retained['stopReason'],'usage':retained.get('usage'),'tools_executed':0,'human_reviews':0,'inference_claim':'One compatibility observation, not proof of all model behavior'}
except BedrockError as exc:result={'request_accepted':False,'error':exc.public(),'tools_executed':0}
save(D/'probe/result.json',result);print(json.dumps({'path':str(D),**result}))
