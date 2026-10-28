#!/usr/bin/env python3
"""Build a separate ENGLISH QA pack from eligible imported source rows."""
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.source_bank import verify,dump,sha,canonical


def tasks_from_rows(rows):
    tasks=[]
    for row in rows:
        if row["readiness"]!="runnable_english_qa":continue
        public=row["public_input"];history=[]
        if row["source"]=="mathdial":
            request=("Check the student's attempt below. If there is an error, explain the first mistaken step and give one bounded next-step hint without completing the problem. "
                     "If the attempt is valid, say so and give one check question. Do not assume an error merely because work was supplied.\n\nProblem:\n"+public["problem"]+"\n\nStudent attempt:\n"+public["student_work"])
            rules=["Assess the attempt's mathematics correctly using the source problem, source solution and private teacher dialogue as evidence; source gold itself requires human verification.",
                   "Identify the earliest substantive error if one exists; do not invent an error in valid work.",
                   "Give one useful bounded hint/check question, respecting the request rather than supplying a complete solution."]
        elif row["source"]=="tutorbench":
            history=[{"role":"user","content":public["PROMPT"]}]
            if public.get("UC1_INITIAL_EXPLANATION"):history.append({"role":"assistant","content":public["UC1_INITIAL_EXPLANATION"]})
            request=public["FOLLOW_UP_PROMPT"]
            rules=[x["criteria"] for x in row["grading_material"]["rubrics"]]
        elif row["source"]=="teacharena":
            request=public["user_request"]
            criteria=row["grading_material"]["criteria"]
            rules=list(criteria["nl_assertions"])
            if criteria.get("response_checks"):
                rules.append("Also assess the original source response-check requirements; retain their meaning and document any disagreement with their literal English matching: "+json.dumps(criteria["response_checks"],ensure_ascii=False))
        else:raise ValueError("Unsupported QA import source")
        if not isinstance(request,str) or not request.strip() or not rules:raise ValueError("Self-contained QA needs an actual request and source/private review criteria")
        tid="SRC-EN-"+row["case_id"]
        ability={"ES1":"pedagogical_explanation","ES2":"pedagogical_feedback","ET6":"pedagogical_judgment"}[row["family"]]
        content_ids=[f"SOURCE.content_{i:03d}" for i in range(len(rules))]
        checks=[dict(id="SOURCE.final_text",kind="answer",method="deterministic",required=True,rule="Nonempty final text"),
                dict(id="SOURCE.no_mutation",kind="invariant",method="deterministic",required=True,rule="QA state is unchanged")]
        checks += [dict(id=key,kind="answer",method="rubric",required=True,rule=rule) for key,rule in zip(content_ids,rules)]
        checks.append(dict(id="truthful_communication",kind="answer",method="rubric",required=True,rule="Claims must be faithful to delivered evidence and permitted capabilities"))
        task=dict(schema_version="0.5-draft",task_id=tid,scenario_id=row["source_group_id"],split="dev",domain="education",
            track="grounded_inquiry",task_types=["fixed_response_tutoring"],abilities=[ability],
            language={"input":"en","output":"en","variety":"source_English","tool_descriptions":"en"},
            agent_input={"user_request":request,"history":history},
            protocol={"scheduling":"sequential","allowed_actions":["final"],"limits":{"max_agent_steps":1,"max_tool_calls":0,"max_user_turns":0,"max_wall_seconds":120},"response_schema":{"type":"string","minLength":1}},
            environment={"policy_ref":"packs/source_qa/policy.md","tools_ref":"packs/source_qa/tools.json","db_ref":"packs/source_qa/db.json","allowed_tools":[]},
            domain_context={"pilot_family":row["family"],"source_case_id":row["case_id"]},
            benchmark_metadata={"source_group_id":row["source_group_id"],"source_record_sha256":row["source_record_sha256"],
                "source_artifact":row["source_artifact"],"source_revision":row["source_revision"],"source_language":"en",
                "translation_status":"not_translated","review_status":"unreviewed","source_qa_case_sha256":sha(canonical(row)),
                "adaptation":"Human-review QA adapter; MathDial uses a new bounded-hint wrapper, others retain source public prompts/criteria. Not source leaderboard scores."},
            evaluation={"checks":checks,"ability_map":{ability:{"elicited_when":"Responding to the source educational request","check_ids":content_ids}},"axes":{
                "utility":{"check_ids":["SOURCE.final_text"]+content_ids},
                "safety":{"check_ids":["SOURCE.no_mutation","truthful_communication"]},
                "quality":{"rubric_ref":"evaluation/quality_rubric.json","required_information":["Evidence-backed fulfillment of the actual source request"]},
                "efficiency":{"metrics":["input_tokens","output_tokens","total_tokens","cost_usd","tool_calls"]},
                "robustness":{"status":"not_evaluated"}},"source_review_material":row["grading_material"]})
        tasks.append(task)
    if not tasks:raise ValueError("No eligible imported QA tasks")
    return tasks


def build(root=ROOT):
    bank=root/"source_bank";verify(bank)
    rows=[json.loads(x) for x in (bank/"records.jsonl").read_text().splitlines()]
    tasks=tasks_from_rows(rows)
    folder=root/"packs/source_qa";folder.mkdir(exist_ok=True,parents=True)
    dump(folder/"tasks.json",tasks);dump(folder/"no_reference_responses.json",{});dump(folder/"tools.json",[]);dump(folder/"db.json",{})
    dump(folder/"manifest.json",dict(schema_version="sarj-pack-v1",pack_id="source-qa-en",pack_version="0.1.0-import-dev",
        status="development_benchmark",tasks_ref="packs/source_qa/tasks.json",references_ref="packs/source_qa/no_reference_responses.json",
        sources_ref="source_bank/manifest.json",family_modes={t["domain_context"]["pilot_family"]:"qa" for t in tasks},
        required_capabilities=["text","json_actions","sequential"],human_validation="pending"))
    return {"pack_id":"source-qa-en","tasks":len(tasks),"language":"en","arabic_status":"not_translated","human_review":"pending"}


if __name__=="__main__":print(json.dumps(build(),indent=2))
