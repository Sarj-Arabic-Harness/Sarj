from pathlib import Path
from urllib.request import Request
from urllib.error import HTTPError
from datetime import datetime,timezone
import json,os,re,sys
ROOT=Path('/workspace/Sarj');sys.path.insert(0,str(ROOT))
from runtime.government_bedrock import _read,endpoint,encode,ERROR_TYPES
D=Path(Path('/tmp/sarj-single-call-recovery-path').read_text().strip())/'probe'
name=sys.argv[1];request_file=Path(sys.argv[2]);out=D/name
if out.exists():raise SystemExit('No overwrite')
out.mkdir()
payload=json.loads(request_file.read_text())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
save(out/'request.json',payload)
save(out/'plan.json',{'purpose':'Bounded API compatibility diagnosis, not a benchmark trial','max_requests':1,'timeout_seconds':60,'automatic_retries':0,'tools_executed':0,'requested_model':'us.anthropic.claude-sonnet-4-6','started_at_utc':datetime.now(timezone.utc).isoformat()})
request=Request(endpoint('us-east-1','us.anthropic.claude-sonnet-4-6'),data=encode(payload),headers={'Authorization':'Bearer '+os.environ['SARJ_BEDROCK_API_KEY'],'Content-Type':'application/json'},method='POST')
try:
 raw=json.loads(_read(request,60));response={k:raw[k] for k in ('output','stopReason','usage','metrics') if k in raw};save(out/'response.json',response)
 calls=[b['toolUse'] for b in response['output']['message']['content'] if 'toolUse' in b]
 result={'http_status':200,'model_response_received':True,'proposed_calls':len(calls),'tool_names':[c['name'] for c in calls],'stop_reason':response['stopReason'],'usage':response.get('usage'),'tools_executed':0}
except HTTPError as exc:
 code=exc.headers.get('x-amzn-errortype','').split(':')[0]
 try:body=json.loads(exc.read(65536))
 except Exception:body={}
 exc.close();message=body.get('message',body.get('Message',''))
 for var in ('SARJ_BEDROCK_API_KEY','SARJ_OPENAI_API_KEY'):
  if os.environ.get(var):message=message.replace(os.environ[var],'[credential redacted]')
 message=re.sub(r'arn:[^\s"<>]+','[AWS resource redacted]',message);message=re.sub(r'\b\d{12}\b','[account redacted]',message)
 result={'http_status':exc.code,'provider_code':code if code in ERROR_TYPES else None,'sanitized_provider_message':message[:1500],'model_response_received':False,'tools_executed':0}
save(out/'result.json',result);print(json.dumps(result))
