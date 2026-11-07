from pathlib import Path
from datetime import datetime,timezone
from urllib.request import Request
from urllib.error import HTTPError
import os,json,re,sys
ROOT=Path('/workspace/Sarj');sys.path.insert(0,str(ROOT))
from runtime.government_bedrock import _read,endpoint,encode,ERROR_TYPES
D=Path('/tmp/sarj-single-call-recovery-path').read_text().strip();D=Path(D)/'probe'
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
# This diagnostic removes tool configuration entirely and uses the previously working profile.
payload={'messages':[{'role':'user','content':[{'text':'Reply with OK.'}]}],'inferenceConfig':{'maxTokens':64}}
save(D/'diagnostic.plan.json',{'purpose':'Distinguish profile/account access from new tool-choice setting; no benchmark execution','max_requests':1,'automatic_retries':0,'model':'us.anthropic.claude-sonnet-4-6','region':'us-east-1','started_at_utc':datetime.now(timezone.utc).isoformat()})
save(D/'diagnostic.request.json',payload)
key=os.environ['SARJ_BEDROCK_API_KEY']
request=Request(endpoint('us-east-1','us.anthropic.claude-sonnet-4-6'),data=encode(payload),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'},method='POST')
try:
 response=json.loads(_read(request,60));save(D/'diagnostic.response.json',{k:response[k] for k in ('output','stopReason','usage','metrics') if k in response})
 result={'http_status':200,'response_received':True}
except HTTPError as exc:
 code=exc.headers.get('x-amzn-errortype','').split(':')[0]
 body=exc.read(65536);exc.close()
 try:message=json.loads(body).get('message','')
 except Exception:message='Non-JSON error body withheld'
 for name in ('SARJ_BEDROCK_API_KEY','SARJ_OPENAI_API_KEY'):
  value=os.environ.get(name)
  if value:message=message.replace(value,'[credential redacted]')
 message=re.sub(r'arn:[^\s"<>]+','[AWS resource redacted]',message)
 message=re.sub(r'\b\d{12}\b','[account redacted]',message)
 result={'http_status':exc.code,'provider_code':code if code in ERROR_TYPES else None,'response_received':False,'sanitized_provider_message':message[:1500]}
save(D/'diagnostic.result.json',result);print(json.dumps(result))
