"""Resolve the supplied cases against the native pack and split exactly two trials per case."""
import argparse
from collections import Counter
from contextlib import closing
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BUNDLE = HERE / "bundle"
ROOT = BUNDLE / "benchmark"
sys.path.insert(0, str(ROOT))
from runtime.experiments import registry_for, select_tasks
from runtime.standalone import opening
from evaluation.check_functions import digest
from scripts.full500 import configure_environment

PLUGINS = {"sarj-full500-core-ar":"integrations.full500_core.pack:register",
           "sarj-curation190-ar":"integrations.pilot_curation.pack:register",
           "government-100-tools-ar":"integrations.full500_government:register"}
MODELS = {"fanar":"QCRI/Fanar-2-27B-Instruct", "qwen":"Qwen/Qwen3.8-27B"}
SIM = {"mode":"conversational","model":"openai/gpt-5.4-mini-2026-03-17","request_timeout":60,
       "max_output_tokens":2048,"max_attempts":2}

def read(p): return json.loads(p.read_bytes())
def write(path,obj): path.write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
def require(ok,msg):
    if not ok: raise ValueError(msg)

def receipt_map(task_ids):
    archive=HERE.parents[1]/"Sarj/runs"
    diag=archive/"review-ingestion-worktree/reports/full500/2026-11-24-local4/evidence/trial-diagnostics.jsonl.gz"
    times={k:{} for k in MODELS}
    with gzip.open(diag,"rt") as f:
        for line in f:
            r=json.loads(line)
            for key,model in MODELS.items():
                if r["task_id"] in task_ids and r["model"]=="vllm/"+model:
                    times[key][r["task_id"]]=(r["metrics"]["wall_seconds"],"november")
    for model in MODELS:
        original=archive/"standalone-domain250-native-20261203/outputs"/model
        updated=archive/"standalone-validation-20261204/live"
        for files,source in [(original.glob("*/*/*/trial-001/attempt-001/record.json"),"december"),
                             (updated.glob(model+"-*/*/*/trial-001/attempt-001/record.json"),"reconciled")]:
            for p in files:
                if p.parents[2].name not in task_ids: continue
                r=read(p)
                times[model][r["task_id"]]=(r["metrics"]["wall_seconds"],source)
        require(set(times[model])==task_ids,"Incomplete empirical timings: "+model)
    return times

class OfflineTransport:
    def __call__(self,*args,**kwargs): raise RuntimeError("Opening a session must not call any model")
    def close(self): pass

def prepare(jpath,cpath):
    configure_environment()
    rows=[json.loads(l) for l in jpath.read_text().splitlines() if l.strip()]
    with cpath.open(encoding="utf-8-sig",newline="") as f: csvrows=list(csv.DictReader(f))
    require(len(rows)==len(csvrows)==len({r["task_id"] for r in rows})==100,"Unexpected population")
    require(len({r["study_index"] for r in rows})==100,"Duplicate study index")
    source_ids=read(ROOT/"configs/benchmark/domain200/ar.json")["task_ids"]
    aliases={"healthcare-"+hashlib.sha256(b"sarj-release-task-v1\0"+i.encode()).hexdigest()[:20]:i
             for i in source_ids if i.startswith("SARJ-HC")}
    pairs={}
    for a,b in zip(rows,csvrows):
        require((a["task_id"],a["study_index"],a["runner_pack"],a["domain"])==
                (b["hf_task_id"],int(b["study_index"]),b["runner_pack"],b["domain"]),"Attachments disagree")
        rid=aliases.get(b["old_public_task_id"],b["old_public_task_id"])
        if a["task_id"]!=rid: require(b["old_public_task_id"] in aliases,"Unproven alias "+a["task_id"])
        require(rid not in pairs and a["runner_pack"] in PLUGINS,"Duplicate or unknown native member")
        pairs[rid]=(a,b)
    cfg={"packs":list(PLUGINS),"plugins":list(PLUGINS.values()),"task_ids":list(pairs),
         "assessment_mode":"agent_workflow","user_simulator":SIM,"agent":{"type":"standalone"}}
    registry=registry_for(cfg,ROOT)
    selected=select_tasks(cfg,registry)
    timings=receipt_map(set(pairs))
    cases=[]
    for pack,task in selected:
        rid=task["task_id"];a,b=pairs[rid]
        require(pack.id==a["runner_pack"] and a["language"]==task["language"]["input"]==task["language"]["output"],rid)
        if getattr(pack,"uses_user_simulator",True) and hasattr(pack,"bind_user_transport"):
            pack.bind_user_transport(OfflineTransport)
        with closing(pack.open_session(task)) as session:
            require(session.advance(),rid+" empty initial session")
            view=session.public_view()
            packet,aliases_out,actions=opening(view)
            public=packet["public"]
            expected={ "opening_request_ar":public["request"], "available_tools":sorted(t["name"] for t in view["tools"]),
                "allowed_actions":sorted(view["protocol"]["allowed_actions"]), "limits":view["protocol"]["limits"],
                "tool_description_language":task["language"]["tool_descriptions"], "domain":task["domain"],
                "task_types":sorted(task["task_types"]), "abilities":sorted(task["abilities"]),
                "user_interaction_mode":"scripted" if not getattr(pack,"uses_user_simulator",True) else "conversational",
                "source_split":task["split"],"track":task["track"]}
            checks=[v for v in task["evaluation"]["checks"] if v.get("required",True)]
            expected.update(required_check_methods=sorted({v["method"] for v in checks}),required_check_kinds=sorted({v["kind"] for v in checks}))
            for key,value in expected.items():
                given=a[key]
                if isinstance(value,list): given=sorted(given)
                require(value==given,f"{a['task_id']} mismatch in {key}: {str(value)[:180]} vs {str(given)[:180]}")
            require(len(public["tools"])==len(aliases_out)+len(actions) and bool(aliases_out),rid+" catalog")
            cases.append({"study_index":a["study_index"],"task_id":a["task_id"],"runner_id":rid,"pack":pack.id,
                "domain":a["domain"],"user_mode":a["user_interaction_mode"],"task_sha256":digest(task),
                "public_request_sha256":digest(public["request"]),"tools_sha256":digest(public["tools"]),
                "limits_sha256":digest(view["protocol"]["limits"]),"history_seconds":{m:round(timings[m][rid][0],4) for m in MODELS},
                "timing_source":{m:timings[m][rid][1] for m in MODELS}})
        if len(cases)%20==0: print("Verified native openings",len(cases),flush=True)
    require(len(cases)==100,"Missing native cases")
    cases.sort(key=lambda c:c["study_index"])
    workers=[]
    for model,gpus in [("fanar",[0,1]),("qwen",[2,3,4,5,6,7])]:
        local=[{"gpu":g,"model":model,"cases":[],"estimated_historical_seconds":0.0} for g in gpus]
        for case in sorted(cases,key=lambda c:(-c["history_seconds"][model],c["study_index"])):
            worker=min(local,key=lambda w:(w["estimated_historical_seconds"],w["gpu"]))
            worker["cases"].append(case["task_id"])
            worker["estimated_historical_seconds"]+=case["history_seconds"][model]
        workers.extend(local)
    for model in MODELS: require(Counter(i for w in workers if w["model"]==model for i in w["cases"])==Counter({r["task_id"]:1 for r in cases}),"Scheduling identity")
    manifest={"schema":"sarj-matched-100-cluster-v1","attachments_sha256":{
        p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (jpath,cpath)},
        "simulator":SIM,"models":MODELS,"cases":cases,"workers":workers}
    write(BUNDLE/"study.json",manifest)
    write(HERE/"preflight.json",{"cases":100,"validated_native_openings":len(cases),"model_trials_scheduled":200,
        "published_healthcare_ids_verified":sum(b["old_public_task_id"] in aliases for _,b in pairs.values()),
        "attachment_ids_different_from_native":sum(i["task_id"]!=i["runner_id"] for i in cases),"domains":dict(Counter(i["domain"] for i in cases)),
        "supplied_labels_only":{k:dict(Counter(x[k] for x in csvrows)) for k in ("fanar_2_27b","qwen3_8_27b")},
        "history_timing_coverage":{m:dict(Counter(c["timing_source"][m] for c in cases)) for m in MODELS}})
    print("200 distinct assignments; eight disjoint GPU queues",flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("jsonl",type=Path);p.add_argument("csv",type=Path)
    a=p.parse_args();prepare(a.jsonl,a.csv)
