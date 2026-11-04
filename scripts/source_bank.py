#!/usr/bin/env python3
"""Pinned source imports, transparent readiness, and a locked translation handoff.

Downloaded code/criteria are retained as data and never executed. Existing Arabic
benchmark cases are not rewritten. Only explicitly self-contained text QA rows
are eligible for the separate English evaluation pack.
"""
from __future__ import annotations
import argparse
from collections import Counter
from copy import deepcopy
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "source_bank"
VERSION = "sarj-source-bank-v1"
MATH = "b06c020a0a1f57a87577fec33e657b63e7eb476e"
TUTOR = "2fbfd33b5aae7ea2cfc8e46832fea78911bc4b7b"
TEACH = "d9a673dc7c32d45df6c08a05e70d276da9e8a164"
MED = "99260117137b09f04837a8c18d18a1107efa55ae"
CEKURA = "5742acf4ebb1ece1d235847932ff43a86b268b23"
SUPPORT_SHA256 = {
    "mathdial_README.md": "50430d327d94453c02a9c21d831fac2bfb73aa8a261d4c669cf2b335651ec227",
    "tutorbench_README.md": "6237cc33a2925a2f35300d7c0711dc214819892f94b5586a714b2da794939bad",
    "teach_README.md": "ded3472e7ad2fb0dd245c435ccc866dd092965c808d2e9a9d71770b8285aa30a",
    "teach_LICENSE": "2ae9b0ea3bcbdcb25873358bddf31c25929f804c93286e43217277ffeaa7ba75",
    "teach_environment_db.json": "02ba121c5037f8a7403417d656062aa65b7da95ff7f13df4658034bec88eba0e",
    "teach_policy.md": "e3f9cfd44c53af8ab107d4724a1d6b35000318ea1b3da7bd1695de0404379797",
    "teach_policy_situated_tutoring.md": "e8d9d49dbeb5208524aa7fa6bb5db6dd878334aef95f1632bce582048ddea816",
    "medagent_README.md": "3757decc73bb5d5165cb5bd9f36753c1f1c9b871027d7be291a64f521e41177f",
    "medagent_LICENSE": "a5dd06db7e5e4d6f790b24d2c54a027e1b5ad7519786bd31a7ff6508cd354828",
    "cekura_system-prompt.txt": "0c4490853f6688f439609157c3ef01be94e0f76a7aeedf574ae18a7b74f7d479",
    "cekura_first-message.txt": "c27f8bc110a72ba9bda8c1e840f10bb0cccd7decee015afae1cd53e4ee6f8484",
    "cekura_tool-definitions.json": "50e493b7b641c26d58049cc42fa18ef7d2414831ec1238fb4a72f0f4d2b142cd",
    "cekura_mock-tools.json": "95b88c4dfa4bc461e087358a8c53d738b46c7ad6b34a7efc31ac64511b937e2e",
    "cekura_README.md": "46b8f948a888a93e79540728ca0ca960d16759bd712d41a5db5712b915f2f9fc",
    "cekura_tool_call_accuracy.py": "df5853f20abcae68a9ad360899791f529cc574ad5a469faf050badf4239651b2"
}
PAPERS = {
    "mathdial": "https://aclanthology.org/2023.findings-emnlp.372/",
    "tutorbench": "https://arxiv.org/abs/2510.02663",
    "teacharena": "https://arxiv.org/abs/2605.14322",
    "medagentbench": "https://arxiv.org/abs/2501.14654",
    "cekura": "https://huggingface.co/datasets/cekura/s2s-agent-bench",
}
ATTRIBUTION = {
    "mathdial": "Macina et al. (2023), MathDial, Findings of EMNLP, 5602–5621; GSM8K problem ancestry, MIT notice retained in benchmark/sources/evidence/GSM8K_LICENSE.txt.",
    "tutorbench": "Srinivasa et al. (2025), TutorBench, arXiv:2510.02663; public 30-case sample.",
    "teacharena": "TeachArena dataset contributors; arXiv:2605.14322; retain the pinned dataset's own attribution and license.",
    "medagentbench": "Jiang et al. (2025), MedAgentBench, NEJM AI, AIdbp2500144.",
    "cekura": "Cekura (2026), s2s-agent-bench appointment scenarios, CC BY 4.0; vendor benchmark, not established here as peer reviewed.",
}
LICENSES = {"mathdial": "CC-BY-SA-4.0 (pinned GitHub declaration; discrepancy retained)",
            "tutorbench": "CC-BY-NC-4.0", "teacharena": "CC-BY-4.0",
            "medagentbench": "MIT (repository tasks; external EHR dependencies separate)", "cekura": "CC-BY-4.0 (scenario data)"}


def sha(data): return hashlib.sha256(data).hexdigest()
def canonical(value): return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)+"\n", encoding="utf-8")
def jsonl(rows): return b"".join(canonical(x)+b"\n" for x in rows)
def load(path): return json.loads(path.read_text(encoding="utf-8"))


def catalog_bytes(rows):
    from io import StringIO
    out=StringIO(newline="")
    fields=["case_id","family","requester_role","source","source_record_id","source_revision","source_language","target_language","translation_status","readiness","source_group_id"]
    writer=csv.DictWriter(out,fieldnames=fields,extrasaction="ignore");writer.writeheader();writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def specs():
    result = []
    def add(source, key, revision, url, expected=None):
        result.append(dict(source=source, key=key, revision=revision, url=url, expected_sha256=expected or SUPPORT_SHA256.get(key)))
    gh = lambda repo, rev, path: f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"
    hf = lambda repo, rev, path: f"https://huggingface.co/datasets/{repo}/resolve/{rev}/{path}"
    add("mathdial","mathdial.jsonl",MATH,gh("eth-nlped/mathdial",MATH,"data/train.jsonl"),"d6135869c02dccf8d14756fa2f0367c5352922bb263ec22dc0eeace4da815d43")
    add("mathdial","mathdial_README.md",MATH,gh("eth-nlped/mathdial",MATH,"README.md"))
    add("tutorbench","tutorbench.parquet",TUTOR,hf("tutorbench/tutorbench",TUTOR,"sample.parquet"),"3f814789b2a0f65d799fb01c9fab410dbdf04c405c3785bedabebb617d62e31f")
    add("tutorbench","tutorbench_README.md",TUTOR,hf("tutorbench/tutorbench",TUTOR,"README.md"))
    for stage, expected in [(0,"9ec9cefa357cd11754173b2cda15d5b9f264fd7d5149169025201d81a54473ef"),
                            (1,"201987274c26e4f19e24ed5d17026f5c3f230e3aee3ca9657336da32763e1909"),
                            (2,"93fdf6abeb8326a1aefbf29c502e616774267b7ed939eaa23770ec8920b18582")]:
        name = ["situated_tutoring","pedagogical_judgment","teaching_workflows"][stage]
        add("teacharena",f"teach_s{stage}.json",TEACH,hf("CinderD/TeachArena",TEACH,f"tasks/stage{stage}_{name}.json"),expected)
    for name in ["README.md","LICENSE","environment_db.json","policy.md","policy_situated_tutoring.md"]:
        add("teacharena","teach_"+name,TEACH,hf("CinderD/TeachArena",TEACH,name))
    add("medagentbench","medagent.json",MED,gh("stanfordmlgroup/MedAgentBench",MED,"data/medagentbench/test_data_v2.json"),"b6e89b2ef82f1bef27c5778a644a8a66c7b25738bbd6a48d03ab3e5182df6ca8")
    for name in ["README.md","LICENSE"]:
        add("medagentbench","medagent_"+name,MED,gh("stanfordmlgroup/MedAgentBench",MED,name))
    add("cekura","cekura.jsonl",CEKURA,hf("cekura/s2s-agent-bench",CEKURA,"scenarios/appointments.jsonl"),"a7ac13a1d55ce720c334a4e5dae682a1fa1844e2d098f643928c5a9679bb6ee1")
    for name in ["system-prompt.txt","first-message.txt","tool-definitions.json","mock-tools.json"]:
        add("cekura","cekura_"+name,CEKURA,hf("cekura/s2s-agent-bench",CEKURA,"agent-definitions/appointments/"+name))
    add("cekura","cekura_README.md",CEKURA,hf("cekura/s2s-agent-bench",CEKURA,"README.md"))
    add("cekura","cekura_tool_call_accuracy.py",CEKURA,hf("cekura/s2s-agent-bench",CEKURA,"scoring/tool_call_accuracy.py"))
    return result


def obtain(bank, *, download=False):
    artifacts=[]
    for spec in specs():
        path=bank/"artifacts"/spec["key"]
        if not path.exists():
            if not download: raise ValueError("Missing pinned artifact; use import --download: "+spec["key"])
            with urllib.request.urlopen(spec["url"],timeout=45) as response: raw=response.read(25_000_001)
            if len(raw)>25_000_000: raise ValueError("Source artifact exceeds bounded download")
            if spec["expected_sha256"] and sha(raw)!=spec["expected_sha256"]: raise ValueError("Pinned source hash mismatch: "+spec["key"])
            path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw)
        raw=path.read_bytes()
        if spec["expected_sha256"] and sha(raw)!=spec["expected_sha256"]: raise ValueError("Source artifact changed: "+spec["key"])
        artifacts.append({**spec,"path":"source_bank/artifacts/"+spec["key"],"sha256":sha(raw),"bytes":len(raw)})
    return artifacts


TEACH_PREFIX = {
    "CE":"ET1","GR":"ET1","RD":"ET1",
    "AD":"ET2","CS-EXAM-REV":"ET2","EXAM-REV":"ET2","MATH-EXAM-REV":"ET2","DOC":"ET2",
    "AT":"ET3","CD":"ET3","CR":"ET3","DF":"ET3","DS":"ET3","EV":"ET3","FA":"ET3","FW":"ET3",
    "GS":"ET3","LE":"ET3","LW":"ET3","MM":"ET3","PP":"ET3","QS":"ET3","WS":"ET3",
    "COMM":"ET4","ARC":"ET4","MC":"ET4","LA":"ET5","DR":"ET5","XLS":"ET5",
}
MED_FAMILIES={1:"HC1",2:"HC4",3:"HC3",4:"HC1",6:"HC2",7:"HC1"}
FAMILY_NAMES={"ES1":"Adaptive explanations","ES2":"Work checking, diagnosis and hints","ES5":"Multi-turn tutoring",
    "ET1":"Assessment and feedback","ET2":"Assessment design/revision","ET3":"Remediation and teaching material",
    "ET4":"Scoped communication","ET5":"Learning analytics and reporting","ET6":"Pedagogical judgment",
    "HP1":"Appointments","HP3":"Non-clinical appointment preparation","HC1":"Identity and recorded-value lookup",
    "HC2":"Time-bounded aggregation","HC3":"Record a supplied measurement","HC4":"Demographic calculation"}


def record(source, native_id, index, artifact, original, family, mode, public, grader, readiness, group):
    native_id=str(native_id)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*",native_id): raise ValueError("Unsafe source record ID")
    return dict(schema_version=VERSION,case_id=source+"--"+native_id,source=source,source_record_id=native_id,
        source_record_index=index,source_artifact=artifact,source_revision=next(x["revision"] for x in specs() if x["key"]==artifact),
        source_record_sha256=sha(canonical(original)),source_group_id=group,family=family,family_name=FAMILY_NAMES[family],
        requester_role=("student" if family.startswith("ES") else "teacher" if family.startswith("ET") else "patient" if family.startswith("HP") else "clinic_staff"),
        evaluation_mode=mode,source_language="en",target_language="ar",translation_status="not_translated",
        review_status="unreviewed",readiness=readiness,origin=("human_teacher_with_llm_student" if source=="mathdial" else
            "upstream_synthetic_lms" if source=="teacharena" else "expert_authored_sample" if source=="tutorbench" else
            "released_virtual_ehr_tasks" if source=="medagentbench" else "upstream_simulated_callers"),
        attribution=ATTRIBUTION[source],license_declaration=LICENSES[source],paper_or_release=PAPERS[source],
        public_input=public,grading_material=grader,original=original,
        notice="Author/evaluator record. original/grading_material may contain answers or private simulator facts; never send this whole record to an evaluated model.")


def normalized(bank, *, math_count=200):
    art=bank/"artifacts";result=[]
    math=[json.loads(line) for line in (art/"mathdial.jsonl").read_text().splitlines()]
    existing=load(ROOT/"benchmark/sources/mathdial_selection.json")
    exclude={x["qid"] for x in existing["items"]}
    # Fixed, reproducible hash ordering; unique qids and no duplication of the
    # eight retained pilot sources. This is a curated development source pool.
    order=sorted(enumerate(math),key=lambda t:sha((str(t[1]["qid"])+":"+str(t[1]["scenario"])).encode()))
    seen=set(exclude)
    for index,x in order:
        if x["qid"] in seen:continue
        if not all(isinstance(x.get(k),str) and x[k].strip() for k in ("question","student_incorrect_solution","ground_truth")):continue
        seen.add(x["qid"])
        result.append(record("mathdial",f"qid-{x['qid']}-s{x['scenario']}-r{index}",index,"mathdial.jsonl",x,"ES2","qa",
            {"problem":x["question"],"student_work":x["student_incorrect_solution"]},
            {"source_ground_truth":x["ground_truth"],"teacher_dialogue":x.get("conversation"),"grading_origin":"New human-review adaptation; no new first-error gold labels manufactured"},
            "runnable_english_qa",f"mathdial:qid:{x['qid']}"))
        if len(result)==math_count:break
    if len(result)!=math_count:raise ValueError("Insufficient unique complete MathDial source problems")
    try: import pyarrow.parquet as pq
    except ImportError:raise ValueError("Rebuild requires uv sync --extra source-import; normal verification/runs do not require Arrow") from None
    for index,x in enumerate(pq.read_table(art/"tutorbench.parquet").to_pylist()):
        original=deepcopy(x);image=original.get("Image");asset=None
        if image and image.get("bytes"):
            raw=image["bytes"];asset=f"source_bank/assets/{x['TASK_ID']}.image"
            target=bank/"assets"/f"{x['TASK_ID']}.image";target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
            original["Image"]={"path":image.get("path"),"asset_ref":asset,"sha256":sha(raw),"bytes":len(raw)}
        family="ES1" if x["BATCH"].startswith("USE_CASE_1") else "ES2"
        criteria=json.loads(x["RUBRICS"])
        result.append(record("tutorbench",x["TASK_ID"],index,"tutorbench.parquet",original,family,"qa",
            {k:x.get(k) for k in ("PROMPT","UC1_INITIAL_EXPLANATION","FOLLOW_UP_PROMPT")}|{"image_ref":asset},
            {"rubrics":criteria,"grading_origin":"Original sample-specific criteria; human-review adapter, not the source LLM judge"},
            "image_adapter_required" if asset or "MULTIMODAL" in x["BATCH"] else "runnable_english_qa",
            "problem:"+sha(x["PROMPT"].strip().encode())[:24]))
    for stage in range(3):
        for index,x in enumerate(load(art/f"teach_s{stage}.json")):
            instructions=x["user_scenario"]["instructions"]
            family=("ES5" if stage==0 else "ET6" if stage==1 else TEACH_PREFIX[x["id"].rsplit("-",1)[0]])
            ready="learner_simulator_required" if stage==0 else "lms_adapter_required" if stage==2 else "runnable_english_qa"
            if stage==1 and (x.get("initial_state") or any(x["evaluation_criteria"].get(k) for k in
                    ("actions","env_assertions","process_constraints","gold_trajectory","expected_goal_state","artifact_type"))):
                ready="environment_required"
            result.append(record("teacharena",f"S{stage}-{x['id']}",index,f"teach_s{stage}.json",x,family,
                ["conversation","qa","agent_workflow"][stage],
                {"user_request":instructions["task_instructions"],"reason_for_call":instructions.get("reason_for_call")},
                {"criteria":x["evaluation_criteria"],"grading_origin":"Original criteria retained; human-review QA adaptation only where self-contained"},ready,
                "teacharena:"+re.sub(r"[a-z]$","",x["id"])))
    for index,x in enumerate(load(art/"medagent.json")):
        kind=int(x["id"].split("_")[0][4:])
        if kind not in MED_FAMILIES:continue
        result.append(record("medagentbench",x["id"],index,"medagent.json",x,MED_FAMILIES[kind],"agent_workflow",
            {"user_request":x["instruction"],"context":x.get("context","")},
            {"source_solution":x.get("sol"),"reference_evaluator_required":True,"grading_origin":"Original FHIR environment/reference evaluator required; no answers inferred"},
            "fhir_environment_and_evaluator_required","medagentbench:patient:"+str(x.get("eval_MRN",x["id"]))))
    for index,line in enumerate((art/"cekura.jsonl").read_text().splitlines()):
        x=json.loads(line)
        result.append(record("cekura",x["id"],index,"cekura.jsonl",x,"HP3" if x["id"]=="AS18" else "HP1","agent_workflow",
            {"initial_user_utterance":None,"system_policy_ref":"source_bank/artifacts/cekura_system-prompt.txt",
             "opening_message_ref":"source_bank/artifacts/cekura_first-message.txt"},
            {"expected_outcome":x["expected_outcome"],"expected_tool_calls":x["expected_tool_calls"],
             "grading_origin":"Source voice/platform evaluation; local text adaptation not implemented"},
            "voice_workflow_adapter_required","cekura:caller:"+sha(canonical(x.get("caller_profile")))[:24]))
    return sorted(result,key=lambda x:x["case_id"])


def source_units(row):
    """Whitelisted prose only. Never translate tool IDs, verifier code or answers by accident."""
    units=[]
    def add(path,value,visibility):
        if isinstance(value,str) and value.strip():
            unit_id=sha(canonical([row["case_id"],path,value]))
            units.append(dict(unit_id=unit_id,case_id=row["case_id"],source=row["source"],family=row["family"],
                record_sha256=sha(canonical(row)),source_pointer=path,visibility=visibility,source_language="en",target_language="ar",
                source_text=value,target_text=None,review_status="unreviewed",
                preserved_tokens=sorted(set(re.findall(r"(?<!\w)(?:[A-Z][A-Z0-9_]*(?:[_-][A-Za-z0-9_]+)+|[A-Z][A-Z0-9_]*[0-9][A-Za-z0-9_-]*|\d+(?:[.:/-]\d+)*)(?!\w)",value)))))
    def leaves(value,path,visibility):
        if isinstance(value,str):add(path,value,visibility)
        elif isinstance(value,list):
            for i,x in enumerate(value):leaves(x,path+"/"+str(i),visibility)
        elif isinstance(value,dict):
            for k,x in sorted(value.items()):
                # Branch selectors and tool identifiers remain machine data.
                if k not in {"condition", "tool", "tool_name", "name", "id", "type"}:
                    leaves(x,path+"/"+k.replace("~","~0").replace("/","~1"),visibility)
    for key,value in sorted(row["public_input"].items()):
        if key not in ("image_ref","system_policy_ref","opening_message_ref"):add("/public_input/"+key,value,"agent_visible")
    x=row["original"]
    if row["source"]=="tutorbench":
        for i,r in enumerate(row["grading_material"]["rubrics"]):add(f"/grading_material/rubrics/{i}/criteria",r.get("criteria"),"grader_private")
    elif row["source"]=="teacharena":
        leaves(x["evaluation_criteria"].get("nl_assertions",[]),"/original/evaluation_criteria/nl_assertions","grader_private")
        for key in ("known_info","unknown_info","student_model"):
            leaves(x["user_scenario"]["instructions"].get(key),"/original/user_scenario/instructions/"+key,"simulator_private")
    elif row["source"]=="cekura":
        leaves(x["caller_instructions"],"/original/caller_instructions","simulator_private")
        add("/grading_material/expected_outcome",row["grading_material"]["expected_outcome"],"grader_private")
    return units


def build(bank=BANK, *, download=False):
    artifacts=obtain(bank,download=download);rows=normalized(bank)
    ids=[r["case_id"] for r in rows]
    if len(ids)!=len(set(ids)):raise ValueError("Duplicate source case identity")
    units=[u for row in rows for u in source_units(row)]
    record_bytes=jsonl(rows);unit_bytes=jsonl(units)
    bank.mkdir(exist_ok=True,parents=True)
    (bank/"records.jsonl").write_bytes(record_bytes);(bank/"translation_template.jsonl").write_bytes(unit_bytes)
    assets={p.name:sha(p.read_bytes()) for p in (bank/"assets").glob("*.image")}
    manifest=dict(schema_version=VERSION,created_at=datetime.now(timezone.utc).isoformat(),
        sources=artifacts,records=len(rows),families=dict(Counter(r["family"] for r in rows)),
        by_source=dict(Counter(r["source"] for r in rows)),readiness=dict(Counter(r["readiness"] for r in rows)),
        source_languages={"en":len(rows)},translation_status={"not_translated":len(rows)},
        records_sha256=sha(record_bytes),translation_template_sha256=sha(unit_bytes),translation_units=len(units),
        assets=assets,case_digests={r["case_id"]:sha(canonical(r)) for r in rows},
        transformations="Pinned originals retained. Source selection/projection, family labels and QA wrappers are Sarj adaptations. No Arabic translation, review or original score equivalence claimed.",
        clinical_exclusions="MedAgentBench task5/8/9/10 excluded from active source catalog; full original artifact retained as provenance.",
        origin_notice="Imported source material can be synthetic upstream. Source-pool entries are not all runnable or statistically independent benchmark trials.")
    dump(bank/"manifest.json",manifest)
    (bank/"catalog.csv").write_bytes(catalog_bytes(rows))
    return verify(bank)


def verify(bank=BANK):
    manifest=load(bank/"manifest.json")
    if manifest.get("schema_version")!=VERSION:raise ValueError("Unknown source bank version")
    expected={s["key"]:s for s in specs()}
    if {s["key"] for s in manifest["sources"]}!=set(expected):raise ValueError("Unexpected source artifact inventory")
    for item in manifest["sources"]:
        spec=expected[item["key"]]
        if any(item[k]!=spec[k] for k in spec):raise ValueError("Changed pinned source identity")
        raw=(bank/"artifacts"/item["key"]).read_bytes()
        if sha(raw)!=item["sha256"] or (spec["expected_sha256"] and sha(raw)!=spec["expected_sha256"]):raise ValueError("Raw source hash mismatch")
    raw=(bank/"records.jsonl").read_bytes();units=(bank/"translation_template.jsonl").read_bytes()
    if sha(raw)!=manifest["records_sha256"] or sha(units)!=manifest["translation_template_sha256"]:raise ValueError("Derived source-bank bytes changed")
    rows=[json.loads(x) for x in raw.splitlines()]
    from jsonschema import Draft202012Validator, ValidationError
    validator=Draft202012Validator(load(ROOT/"source_bank/record.schema.json"))
    for row in rows:
        try:validator.validate(row)
        except ValidationError:raise ValueError("Imported record violates source-bank schema") from None
    if (bank/"catalog.csv").read_bytes()!=catalog_bytes(rows):raise ValueError("Catalog disagrees with source records")
    if len(rows)!=manifest["records"] or len({r["case_id"] for r in rows})!=len(rows) or {r["case_id"]:sha(canonical(r)) for r in rows}!=manifest["case_digests"]:raise ValueError("Source row identity changed")
    for field,key in [("family","families"),("source","by_source"),("readiness","readiness"),("source_language","source_languages"),("translation_status","translation_status")]:
        if dict(Counter(r[field] for r in rows))!=manifest[key]:raise ValueError("Source catalog count mismatch: "+key)
    for r in rows:
        if r["translation_status"]!="not_translated" or r["review_status"]!="unreviewed" or r["source_language"]!="en":raise ValueError("Import must not fabricate translation or review")
        if r["source_record_sha256"]!=sha(canonical(r["original"])):raise ValueError("Original source record changed")
        if r["family"] not in FAMILY_NAMES:raise ValueError("Unknown mapped family")
        spec=expected.get(r["source_artifact"])
        if not spec or r["schema_version"]!=VERSION or r["source"]!=spec["source"] or r["source_revision"]!=spec["revision"] or r["target_language"]!="ar":raise ValueError("Record disagrees with pinned source identity")
    if units!=jsonl([u for r in rows for u in source_units(r)]):raise ValueError("Translation units disagree with source records")
    if len(units.splitlines())!=manifest["translation_units"]:raise ValueError("Translation unit count mismatch")
    if {p.name for p in (bank/"assets").glob("*.image")}!=set(manifest["assets"]):raise ValueError("Image asset inventory changed")
    for name,digest in manifest["assets"].items():
        if not re.fullmatch(r"[A-Za-z0-9_.-]+",name) or sha((bank/"assets"/name).read_bytes())!=digest:raise ValueError("Image asset changed")
    return {k:manifest[k] for k in ("records","families","by_source","readiness","translation_units","records_sha256")}|{"valid":True,"network_used":False,"human_validation":"pending"}


def check_translation(path,bank=BANK):
    verify(bank)
    expected={u["unit_id"]:u for u in map(json.loads,(bank/"translation_template.jsonl").read_text().splitlines())}
    supplied=[json.loads(x) for x in Path(path).read_text().splitlines()]
    seen=set();translated=0
    for unit in supplied:
        uid=unit.get("unit_id")
        if uid in seen or uid not in expected:raise ValueError("Unknown or repeated translation unit")
        seen.add(uid);original=expected[uid]
        if {k:v for k,v in unit.items() if k!="target_text"}!={k:v for k,v in original.items() if k!="target_text"}:raise ValueError("Only target_text may be edited in an unreviewed translation handoff")
        target=unit["target_text"]
        if target is None:continue
        if not isinstance(target,str) or not target.strip():raise ValueError("Nonempty target text required")
        if any(not re.search(r"(?<![A-Za-z0-9_])"+re.escape(token)+r"(?![A-Za-z0-9_])",target) for token in original["preserved_tokens"]):raise ValueError("Translation changed a protected identifier/number token")
        translated+=1
    return dict(submitted_units=len(supplied),total_units=len(expected),translated_units=translated,
                structurally_valid=True,semantic_review="pending",promoted_cases=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest="command",required=True)
    imp=sub.add_parser("import");imp.add_argument("--download",action="store_true")
    sub.add_parser("verify");listing=sub.add_parser("list");listing.add_argument("--family");listing.add_argument("--source");listing.add_argument("--limit",type=int,default=30)
    inspect=sub.add_parser("inspect");inspect.add_argument("case_id")
    translation=sub.add_parser("check-translation");translation.add_argument("path")
    args=parser.parse_args()
    if args.command=="import":result=build(download=args.download)
    elif args.command=="verify":result=verify()
    elif args.command=="check-translation":result=check_translation(args.path)
    else:
        rows=[json.loads(x) for x in (BANK/"records.jsonl").read_text().splitlines()]
        if args.command=="inspect":
            result=next((x for x in rows if x["case_id"]==args.case_id),None)
            if result is None:raise ValueError("Unknown imported case")
        else:
            if args.limit<1:raise ValueError("Limit must be positive")
            rows=[x for x in rows if (not args.family or x["family"]==args.family) and (not args.source or x["source"]==args.source)]
            result=dict(total=len(rows),cases=[{k:r[k] for k in ("case_id","family","source_language","readiness")} for r in rows[:args.limit]])
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    try:main()
    except (ValueError,KeyError,OSError) as error:raise SystemExit("Source bank error: "+str(error))
