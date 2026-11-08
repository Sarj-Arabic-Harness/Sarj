"""Use the declared cooperative stop hook only after all20 initials have started."""
from pathlib import Path
import json,time
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent
while not (OUT/'execution_summary.json').exists():
    started=list(OUT.glob('initial/task-*/*/api_calls/001.request.json'))
    if len(started)==20:
        (OUT/'STOP_AFTER_CURRENT').write_text('Finish all already-started episodes; replace planned repeats under radio_interface_amendment.json.\n')
        (OUT/'checkpoint_activation.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'initial_episodes_started':20,'inflight_cancelled':False},indent=2)+'\n')
        print('Cooperative stop requested after all20 initial episodes started.',flush=True)
        break
    time.sleep(1)
