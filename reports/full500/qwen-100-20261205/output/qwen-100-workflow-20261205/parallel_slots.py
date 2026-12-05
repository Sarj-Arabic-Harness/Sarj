from concurrent.futures import ThreadPoolExecutor
import getpass,os,subprocess,sys
from pathlib import Path
import run
D=run.D
os.environ['OPENAI_API_KEY']=os.environ.get('OPENAI_API_KEY') or getpass.getpass('Simulator credential (hidden): ')
def lane(g):
    for i in run.cluster.read(D/'extra-slots.json')['lanes'][str(g)]:
        c=run.cluster.CASES[i]
        with (D/f"slot-{g}-{c['study_index']}.log").open('w') as out:
            r=subprocess.run([sys.executable,str(D/'run.py'),'one',i,str(g)],stdout=out,stderr=out)
        if r.returncode:print('Case worker issue',i,flush=True)
with ThreadPoolExecutor(8) as p:list(p.map(lane,range(8)))
