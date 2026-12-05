"""One pinned model replica per allocated GPU. The native benchmark executes all case turns and grades."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.request import urlopen, Request

HERE=Path(__file__).resolve().parent
ROOT=HERE/"benchmark"
OUT=HERE.parent/"cluster-results"
PORT0=18600
STUDY=json.loads((HERE/"study.json").read_bytes())
DEPLOY=json.loads((HERE/"deployments.json").read_bytes())
CASES={c["task_id"]:c for c in STUDY["cases"]}
PLUGINS={"sarj-full500-core-ar":"integrations.full500_core.pack:register",
         "sarj-curation190-ar":"integrations.pilot_curation.pack:register",
         "government-100-tools-ar":"integrations.full500_government:register"}
SIM=STUDY["simulator"]
sys.path.insert(0,str(ROOT))
from evaluation.check_functions import digest

def read(p): return json.loads(p.read_bytes())
def write(p,o):
    tmp=p.with_name(p.name+".new"); tmp.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n");tmp.replace(p)
def check(ok,message):
    if not ok: raise ValueError(message)
def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def request_json(url,body=None,timeout=10):
    headers={"Content-Type":"application/json"} if body is not None else {}
    with urlopen(Request(url,data=json.dumps(body).encode() if body is not None else None,headers=headers),timeout=timeout) as r:
        return json.load(r)

def executable():
    exe=os.environ.get("SARJ_HARNESS") or shutil.which("sarj-harness")
    if not exe or not Path(exe).is_file(): raise ValueError("Missing pinned standalone harness")
    return str(Path(exe).absolute())

def config(w,pack,control=False):
    cases=[CASES[c] for c in w["cases"] if CASES[c]["pack"]==pack]
    gov=pack=="government-100-tools-ar"; model=w["model"];port=PORT0+w["gpu"]
    agent={"type":"reference"} if control else {"type":"standalone","request_timeout":600,"command":[executable(),
        "--model",DEPLOY[model]["model"],"--endpoint",f"http://127.0.0.1:{port}/v1/responses",
        "--controller-language","en","--response-language","ar","--temperature","0.001",
        "--request-timeout","600","--max-output-tokens","4096" if model=="fanar" else "8192",
        "--provider","responses","--allow-unauthenticated-loopback","--reply-grounding","baseline"]}
    return {"schema_version":"sarj-run-v1","execution_purpose":"engineering_control" if control else "model_evaluation",
        "assessment_mode":"agent_workflow","agent":agent,"user_simulator":{"mode":"scripted"} if gov or control else SIM,
        "packs":[pack],"plugins":[PLUGINS[pack]],"task_ids":[c["runner_id"] for c in cases],"trials_per_task":1,
        "infrastructure_retries":0,"telemetry":{"enabled":True,"service_name":"sarj-runner"}}

def verify_sources():
    manifest=read(HERE/"source-checksums.json")
    for name,expected in manifest["files"].items():
        if sha(ROOT/name)!=expected: raise ValueError("Benchmark source changed: "+name)
    wheel=next(HERE.glob("sarj_agent_harness-*.whl"))
    check(sha(wheel)==manifest["harness_wheel_sha256"],"Wheel changed")
    check(sha(HERE/"templates/fanar-native-history.jinja")==DEPLOY["fanar"]["template_sha256"],"Fanar template changed")
    expected=Counter((m,c) for m in DEPLOY for c in CASES)
    work=Counter((w["model"],i) for w in STUDY["workers"] for i in w["cases"])
    check(expected==work and len(work)==200 and len(set(w["gpu"] for w in STUDY["workers"]))==8,"Invalid assignments")

def worker(n,control=False,phase="all"):
    from runtime.experiments import run_experiment,resolve_config,registry_for,select_tasks
    from scripts.full500 import configure_environment
    configure_environment()
    w=STUDY["workers"][n]
    if not control: check(w["gpu"]==n,"Worker GPU mismatch")
    packs=list(dict.fromkeys(CASES[c]["pack"] for c in w["cases"]))
    if phase!="all":
        packs=[pack for pack in packs if (pack=="government-100-tools-ar")== (phase=="scripted")]
    if control:
        w=dict(w,cases=[next(c for c in w["cases"] if CASES[c]["pack"]==pack) for pack in packs])
    for pack in packs:
        cfg=resolve_config(config(w,pack,control),ROOT)
        registry=registry_for(cfg,ROOT)
        tasks=select_tasks(cfg,registry)
        native={CASES[c]["runner_id"]:CASES[c] for c in w["cases"]}
        for _,task in tasks: check(digest(task)==native[task["task_id"]]["task_sha256"],"Native task identity changed")
        dest=(HERE.parent/"engineering-controls" if control else OUT)/f"gpu-{n}"/pack
        dest.parent.mkdir(parents=True,exist_ok=True)
        def live_endpoint(record, result):
            if control:
                return None
            port=PORT0+w["gpu"]
            try:
                observed={r["id"] for r in request_json(f"http://127.0.0.1:{port}/v1/models",timeout=15)["data"]}
            except (OSError,ValueError,KeyError):
                return "GPU endpoint lost after a recorded trial"
            return None if observed=={DEPLOY[w["model"]]["model"]} else "GPU deployment changed"
        r=run_experiment(cfg,dest,root=ROOT,registry=registry,resume=dest.exists(),trial_observer=live_endpoint)
        check(r["trials"]==len(tasks),f"Incomplete worker {n} {pack}")
        print(n,pack,r["trials"],"completed",flush=True)

def collect(folder):
    expected={(w["gpu"],CASES[i]["pack"],CASES[i]["runner_id"]):(w["model"],CASES[i]) for w in STUDY["workers"] for i in w["cases"]}
    results={};counts={m:Counter() for m in DEPLOY}
    for marker in sorted(folder.glob("gpu-*/*/*/*/trial-*/attempt-*/complete.json")):
        attempt=marker.parent; trial=attempt.parent; native=trial.parent.name; pack=trial.parents[1].name
        gpu_name=trial.parents[3].name
        if trial.parent.parent.parent.name!=pack: raise ValueError("Pack directory mismatch")
        key=(int(gpu_name.split("-")[1]),pack,native)
        check(key in expected and key not in results and trial.name=="trial-001" and attempt.name=="attempt-001","Unexpected or duplicate receipt")
        model,case=expected[key];record=read(attempt/"record.json");grade=read(attempt/"evaluation.json");hashes=read(marker)
        check(digest(record)==hashes["record_sha256"] and digest(grade)==hashes["evaluation_sha256"],"Receipt hash mismatch")
        check(record["task_id"]==grade["task_id"]==native and grade["run_id"]==record["run_id"],"Identity mismatch")
        calls=record.get("agent",{}).get("inference_calls",[]); observed={c["returned_model"] for c in calls if c.get("returned_model")}
        if observed: check(observed=={DEPLOY[model]["model"]},"Unexpected model in receipts")
        status=grade["status"]
        if status=="scored":
            check(type(grade["task_success"]) is bool,"Invalid scored outcome")
            outcome="passed" if grade["task_success"] else "failed"
        else:
            check(status in ("unscored","pending_review"),"Unknown evaluation status")
            outcome=status
        if outcome in {"passed","pending_review"}: check(bool(observed),"Missing model evidence")
        counts[model][outcome]+=1
        results[key]={"model":model,"task_id":case["task_id"],"domain":case["domain"],"study_index":case["study_index"],
            "result":outcome,"termination":record["termination"],"model_calls":len(calls),"receipt_sha256":hashes,
            "failed_checks":[k for k,v in grade.get("checks",{}).items() if isinstance(v,dict) and v.get("status")=="fail"]}
    summary={"planned":200,"completed":len(results),"by_model":{m:dict(v) for m,v in counts.items()},
             "complete":len(results)==200,"results":sorted(results.values(),key=lambda x:(x["study_index"],x["model"]))}
    return summary

def run_tunneled(phase):
    verify_sources()
    OUT.mkdir(exist_ok=True)
    if phase!="scripted": check(os.environ.get("OPENAI_API_KEY"),"Missing conversational simulator credential")
    check(Path(executable()).is_file(),"Missing harness")
    qualification=read(OUT/"deployment-qualification.json")
    check(len(qualification["devices"])==8 and len(qualification["probes"])==8,"Missing GPU evidence")
    for w in STUDY["workers"]:
        g=w["gpu"];model=w["model"];port=PORT0+g
        ids={d["id"] for d in request_json(f"http://127.0.0.1:{port}/v1/models")["data"]}
        probe=qualification["probes"][g]
        check(ids=={DEPLOY[model]["model"]} and probe["gpu"]==g and probe["model"] in ids
              and probe["revision"]==DEPLOY[model]["revision"] and probe["native_call"],"Tunnel/model mismatch")
    condition={"study":sha(HERE/"study.json"),"deployment":sha(HERE/"deployments.json"),
               "source":sha(HERE/"source-checksums.json"),"replicas":sha(HERE/"replicas.py")}
    frozen=OUT/"condition.json"
    if frozen.exists(): check(read(frozen)==condition,"Cannot resume a changed study")
    else: write(frozen,condition)
    def execute_worker(w):
        with (OUT/f"gpu-{w['gpu']}.log").open("ab",buffering=0) as log:
            subprocess.run([sys.executable,"-u",__file__,"worker",str(w["gpu"]),"--phase",phase],stdout=log,stderr=log,check=True)
    with ThreadPoolExecutor(8) as pool: list(pool.map(execute_worker,STUDY["workers"]))
    summary=collect(OUT);write(OUT/"results.json",summary)
    wanted={(m,i) for m in STUDY["models"] for i,c in CASES.items() if phase=="all" or c["user_mode"]==phase}
    received={(r["model"],r["task_id"]) for r in summary["results"]}
    check(wanted<=received,"Missing trials from the requested phase")
    print(phase, len(wanted), "verified receipts", flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("action",choices=["check","control","run","worker","report"]);p.add_argument("value",nargs="?")
    p.add_argument("--phase",choices=["all","scripted","conversational"],default="all")
    args=p.parse_args()
    if args.action in {"run", "worker"} and (HERE.parent / "connection/user-stop.json").is_file():
        p.error("This study was stopped. Start a new population with fanar-fix/run_corrected.py.")
    if args.action=="check": verify_sources();print("Source checksums and all 200 assignments verified")
    elif args.action in ("control","worker"):worker(int(args.value),args.action=="control",args.phase)
    elif args.action=="report":
        summary=collect(OUT);print(json.dumps({k:v for k,v in summary.items() if k!="results"}))
        if OUT.exists():write(OUT/"results.json",summary)
    else:
        with (HERE.parent/".cluster.lock").open("a") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            if args.phase=="scripted" and (HERE.parent/"connection/full-dispatch-reserved").exists():
                print("The funded full dispatcher owns both phases",flush=True)
            else:run_tunneled(args.phase)
