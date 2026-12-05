"""Remote vLLM service on eight exclusive GPUs. No benchmark state or simulator credential is required."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import fcntl
import hashlib
import json
from pathlib import Path
import signal
import socket
import subprocess
import sys
import time
from urllib.request import Request, urlopen

HERE=Path(__file__).resolve().parent
OUT=HERE/"logs"
PORT0=18600
DEPLOY=json.loads((HERE/"deployments.json").read_bytes())
def check(ok,msg):
    if not ok: raise ValueError(msg)
def capture(cmd): return subprocess.check_output(cmd,text=True,timeout=120).strip()
def request_json(url,body=None,timeout=10):
    data=None if body is None else json.dumps(body).encode()
    req=Request(url,data=data,headers={"Content-Type":"application/json"} if body is not None else {})
    with urlopen(req,timeout=timeout) as response: return json.load(response)
def gpu_inventory():
    rows=capture(["nvidia-smi","--query-gpu=index,uuid,name,memory.total","--format=csv,noheader,nounits"]).splitlines()
    info=[line.split(", ") for line in rows]
    check(len(info)==8 and sorted(int(row[0]) for row in info)==list(range(8)),"Expected eight allocated GPUs numbered 0–7")
    check(all(int(r[3])>=79000 for r in info),"Insufficient memory for pinned BF16 deployments")
    occupied=capture(["nvidia-smi","--query-compute-apps=pid","--format=csv,noheader"])
    check(not occupied,"GPU already in use")
    return info

def docker_args(w,cache,gpu_uuid):
    model=w["model"];d=DEPLOY[model];g=w["gpu"]
    args=["docker","run","-d","--name",f"sarj-matched100-g{g}","--label","sarj.study=matched100-20261205",
          "--gpus","device="+gpu_uuid,"--ipc=host","-p",f"127.0.0.1:{PORT0+g}:8000",
          "-v",str(cache)+":/models-cache:ro","-e","HF_HUB_CACHE=/models-cache","-e","HF_HUB_OFFLINE=1",
          "-e","TRANSFORMERS_OFFLINE=1"]
    if model=="fanar": args+=["-v",str(HERE/"templates")+":/serving-template:ro"]
    return args+["--entrypoint","vllm",d["image"],*d["serve_args"]]

def cleanup(cid,g):
    # Use only container IDs created by this invocation.
    if subprocess.run(["docker","inspect",cid],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode: return
    with (OUT/f"serving-{g}.log").open("ab") as f:
        subprocess.run(["docker","logs",cid],stdout=f,stderr=f)
    subprocess.run(["docker","rm","-f",cid],stdout=subprocess.DEVNULL,timeout=90)

def await_server(w,cid):
    start=time.monotonic();g=w["gpu"]; model=DEPLOY[w["model"]]["model"];url=f"http://127.0.0.1:{PORT0+g}/v1"
    while time.monotonic()-start<1500:
        check(capture(["docker","inspect","-f","{{.State.Running}}",cid])=="true",f"Replica {g} exited")
        try: ids={r["id"] for r in request_json(url+"/models")["data"]}
        except (OSError,ValueError): time.sleep(4);continue
        check(ids=={model},f"Wrong serving model on replica {g}")
        # Qualify native tool calls with a forced call and correlated visible tool receipt.
        tool={"type":"function","name":"read_receipt","description":"قراءة مرجع حالة اختبار","parameters":{
            "type":"object","properties":{"id":{"type":"string"}},"required":["id"],"additionalProperties":False}}
        body={"model":model,"input":[{"role":"user","content":"استعمل الأداة لقراءة المرجع ID7."}],
              "tools":[tool],"tool_choice":{"type":"function","name":"read_receipt"},"temperature":0.001,
              "parallel_tool_calls":False,"max_output_tokens":1024,"store":False}
        res=request_json(url+"/responses",body,timeout=180)
        calls=[i for i in res["output"] if i.get("type")=="function_call"]
        check(len(calls)==1 and calls[0]["name"]=="read_receipt" and calls[0].get("call_id")
              and isinstance(json.loads(calls[0]["arguments"]).get("id"),str),f"Replica {g} lacks native dispatch")
        args = json.loads(capture(["docker","inspect","--format","{{json .Args}}",cid]))
        check(args == DEPLOY[w["model"]]["serve_args"],"Container serving arguments differ")
        args_sha = hashlib.sha256(json.dumps(args,separators=(",",":")).encode()).hexdigest()
        return {"gpu":g,"model":model,"revision":DEPLOY[w["model"]]["revision"],"native_call":True,"serve_args_sha256":args_sha,
                "startup_seconds":round(time.monotonic()-start,2)}
    raise TimeoutError(f"Replica {g} did not become healthy")


def serve(cache):
    OUT.mkdir(exist_ok=True)
    gpus=gpu_inventory()
    allocations=[{"gpu":g,"model":"fanar" if g<2 else "qwen"} for g in range(8)]
    for spec in DEPLOY.values():
        snapshot=cache/("models--"+spec["model"].replace("/","--"))/"snapshots"/spec["revision"]
        check((snapshot/"config.json").is_file(),"Missing cached model revision")
        idx=json.loads((snapshot/"model.safetensors.index.json").read_bytes())
        check(all((snapshot/name).is_file() for name in set(idx["weight_map"].values())),"Incomplete weights")
        subprocess.run(["docker","image","inspect","--format","{{.Id}}",spec["image"]],check=True)
    check(hashlib.sha256((HERE/"templates/fanar-native-history.jinja").read_bytes()).hexdigest()==DEPLOY["fanar"]["template_sha256"],"Fanar template mismatch")
    with ExitStack() as stack:
        slots=[]
        for w in allocations:
            g=w["gpu"]
            with socket.socket() as sock: sock.bind(("127.0.0.1",PORT0+g))
            cid=capture(docker_args(w,cache,gpus[g][1].strip()))
            stack.callback(cleanup,cid,g)
            slots.append((w,cid))
        with ThreadPoolExecutor(8) as pool:
            probes=list(pool.map(lambda pair:await_server(*pair),slots))
        target=OUT/"qualified.json";temp=target.with_suffix(".new")
        temp.write_text(json.dumps({"devices":gpus,"probes":probes},indent=2)+"\n")
        temp.replace(target)
        print("Eight qualified GPU replicas are ready",flush=True)
        while not (HERE/"STOP").exists():
            for _,cid in slots:check(capture(["docker","inspect","-f","{{.State.Running}}",cid])=="true","A GPU server exited")
            time.sleep(10)

if __name__=="__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: replicas.py HF_CACHE_DIR")
    def stop(sig,frame): raise SystemExit(128+sig)
    signal.signal(signal.SIGTERM,stop)
    with (HERE/".serve.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        serve(Path(sys.argv[1]).resolve())
