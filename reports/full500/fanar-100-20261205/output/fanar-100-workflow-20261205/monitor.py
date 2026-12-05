from pathlib import Path
import time,subprocess,json,sys
D=Path(__file__).resolve().parent
ssh=['ssh','-o','LogLevel=ERROR','-F',str(D/'ssh-eight'),'sarj-fanar-eight']
first=D/'first-10.json'
previous=None
while True:
    count=len(list((D/'trials').glob('case-*/*/*/trial-*/attempt-*/complete.json')))
    try:
        if count!=previous or count>=10 and not first.exists():
            raw=subprocess.check_output(ssh+['cat ~/sarj-fanar-eight/utilization.csv'],timeout=20)
            if raw:
                temp=D/'util.tmp';temp.write_bytes(raw);temp.replace(D/'utilization.csv')
        if count>=10 and not first.exists():
            subprocess.run([sys.executable,str(D/'report.py'),'10'],check=True)
        if count>=100:
            subprocess.run([sys.executable,str(D/'report.py')],check=True);break
    except (ValueError,OSError,subprocess.SubprocessError) as exc:print(type(exc).__name__,flush=True)
    previous=count;time.sleep(3 if count < 11 else 8)
