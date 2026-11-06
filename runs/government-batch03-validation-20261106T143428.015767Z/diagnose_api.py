import json,os,urllib.request,urllib.error
from datetime import datetime,timezone
from pathlib import Path
payload={'model':'gpt-6-astra','input':'Reply with OK.','max_output_tokens':16,'store':False}
report={'purpose':'One minimal infrastructure probe after recorded HTTP429 failures; not a benchmark episode','at_utc':datetime.now(timezone.utc).isoformat(),'request':payload}
req=urllib.request.Request('https://api.openai.com/v1/responses',data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+os.environ['SARJ_OPENAI_API_KEY'],'Content-Type':'application/json'},method='POST')
try:
 with urllib.request.urlopen(req,timeout=25) as r:
  data=json.loads(r.read(1_000_000));report.update(http_status=r.status,response_status=data.get('status'),returned_model=data.get('model'),usage=data.get('usage'))
except urllib.error.HTTPError as e:
 raw=e.read(1_000_000)
 try:err=json.loads(raw).get('error',{})
 except Exception:err={}
 report.update(http_status=e.code,error_type=err.get('type'),error_code=err.get('code'))
 # No arbitrary provider error text, account identifiers, headers or credentials retained.
 report['rate_headers']={k:e.headers[k] for k in ['retry-after','x-ratelimit-limit-requests','x-ratelimit-remaining-requests','x-ratelimit-reset-requests','x-ratelimit-limit-tokens','x-ratelimit-remaining-tokens','x-ratelimit-reset-tokens'] if k in e.headers}
except Exception as e:report['transport_error_type']=type(e).__name__
Path('/tmp/government-batch03/api_diagnostic.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
