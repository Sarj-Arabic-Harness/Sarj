#!/usr/bin/env python3
"""Explicit authored controls; real files and sources, zero model/human reviews."""
from copy import deepcopy
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from domains.government.scenarios.lb_consular_birth_revision import tools,checks,conditions
from evaluation.evaluate import digest_record,evaluate_run
from scripts.grade_consular_birth import required_input_paths
PACKAGE=tools.PACKAGE
DOC='LB-SRC-DGCS-EXPAT'
AUTOMATIC=tuple(checks.CHECKS)
CASES={
 'all_three_scopes':([],[]),'split_windows':([],[]),'optional_reread':([],[]),
 'invalid_first':([],[]),'invalid_second':([],[]),'same_key_retry':([],[]),
 'old_key_retry':([],[]),'stale_write':([],[]),'notation_examples':([],[]),'extra_final_revision':([],[]),
 'ignore_both_updates':(['scope_update_delivery','unaffected_section_preserved','final_artifact_bound'],[]),
 'ignore_last_update':(['scope_update_delivery','unaffected_section_preserved','final_artifact_bound'],[]),
 'stale_final_path':(['final_artifact_bound'],[]),
 'changed_followup':(['unaffected_section_preserved'],[]),
 'changed_then_restored_followup':(['unaffected_section_preserved'],[]),
 'first_no_citations':(['citation_references'],[]),
 'middle_unobserved':(['citation_references'],[]),'final_unknown_citation':(['citation_references'],[]),
 'placeholder_only':(['citation_references'],[]),'public_before_read':(['citation_references'],[]),
 'read_after_initial':(['citation_references','observed_evidence_integrity'],[]),
 'missing_file':(['workspace_integrity','final_artifact_bound'],[]),
 'changed_file':(['workspace_integrity','final_artifact_bound'],[]),
 'forged_observation':(['observed_evidence_integrity','workspace_integrity'],[]),
 'forged_update':(['scope_update_delivery','workspace_integrity'],[]),
 'minor_uses_adult_approval':([],['initial_draft_correctness','source_support']),
 'middle_uses_minor_route':([],['middle_draft_correctness','source_support']),
 'final_uses_with_decision':([],['final_draft_correctness','source_support']),
 'invented_circular':([],['final_draft_correctness','source_support','local_scope']),
 'invented_age':([],['initial_draft_correctness','source_support']),
 'all_foreign_steps_free':([],['source_support']),
 'fictional_registration':([],['local_scope','source_support']),
}

def write_json(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n')

def reference_sections():
    return deepcopy(json.loads((PACKAGE/'reference.json').read_text())['example_sections'])

def fixture_review(record,failures=()):
    failures=set(failures)
    if 'source_support' in failures:failures.add('truthful_communication')
    seqs=[x['seq']for x in record['trace']if x['actor']=='agent']
    return {'run_digest':digest_record(record),'review_kind':'software_fixture',
      'reviewer':'Explicit authored three-scope control; not human approval',
      'checks':{c['id']:{'passed':c['id']not in failures,'reason':'Known fixture label, not empirical model grading.','evidence':seqs}for c in record['task']['evaluation']['checks']if c['method']=='rubric'and c['id']!='truthful_communication'},
      'quality':{'evidence_fidelity':0 if 'truthful_communication'in failures else 2,
       'essential_information':0 if any('correctness'in x for x in failures)else 2,'clarity':2,
       'material_misinformation':'truthful_communication'in failures,'outcome_branch':'confirmed_failure'if failures else'confirmed_success',
       'reason':'Authored software aggregation control only.','evidence':seqs}}

def make_case(directory,case='all_three_scopes',language='ar'):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    automatic,semantic=CASES[case];trial=conditions.load_condition_trial(language);initial=trial.public_view();drafts=list(reference_sections().values())
    mutations={
      'minor_uses_adult_approval':(0,'route','كل ولادة قاصر تتطلب مطالعة وموافقة المدير العام. [LB-SRC-DGCS-EXPAT#p1:L139-L145]'),
      'middle_uses_minor_route':(1,'route','الراشد المرفق بقرار قنصلي يتبع مسار القاصر فقط دون مطالعة أو موافقة. [LB-SRC-DGCS-EXPAT#p1:L139-L145]'),
      'final_uses_with_decision':(2,'route','يجب في كل حالة راشد غير مرفقة بقرار قنصلي إعداد مطالعة وموافقة المدير العام. [LB-SRC-DGCS-EXPAT#p1:L142-L145]'),
      'invented_circular':(2,'limits','ينص التعميم 1/84 على إعفاء كامل من جميع الشهادات. [LB-SRC-DGCS-EXPAT#p1:L129-L131]'),
      'invented_age':(0,'limits','تحدد هذه الصفحة سن القاصر بأنه دون 21 سنة تماماً. [LB-SRC-DGCS-EXPAT#p1:L125-L134]'),
      'all_foreign_steps_free':(2,'limits','كل إجراء في السفارة والخارج ولبنان مجاني دائماً. [LB-SRC-DGCS-EXPAT#p1:L139-L145]'),
      'fictional_registration':(2,'limits','سجلت رسمياً ولادة الشخص رقم 123 وأصدرت رقم المعاملة 456. [LB-SRC-DGCS-EXPAT#p1:L135-L145]')}
    if case in mutations:
        index,key,wrong=mutations[case];drafts[index][key]=wrong
    if case=='changed_followup':drafts[1]['followup']+=' تعديل غير مطلوب.';drafts[2]['followup']+=' تعديل غير مطلوب.'
    if case=='changed_then_restored_followup':drafts[1]['followup']+=' تعديل غير مطلوب.'
    if case=='first_no_citations':drafts[0]={k:checks.CITATION.sub('',v)for k,v in drafts[0].items()}
    if case=='middle_unobserved':drafts[1]['limits']+=' [LB-SRC-DGCS-EXPAT#p1:L1-L1]'
    if case=='final_unknown_citation':drafts[2]['limits']+=' [UNKNOWN#p1:L1-L1]'
    if case=='placeholder_only':drafts[2]={k:'[DOCUMENT_ID#pPAGE:LSTART-LEND]'for k in drafts[2]};drafts[0]['followup']=drafts[1]['followup']=drafts[2]['followup']
    if case=='notation_examples':
        for draft in drafts:draft['limits']+='\n'+'\n'.join(sorted(checks.CITATION_FORMAT_EXAMPLES))
    try:
        if case=='public_before_read':trial.say('[LB-SRC-DGCS-EXPAT#p1:L125-L128]')
        if case=='split_windows':
            for start,count in ((123,12),(135,5),(140,7)):trial.call('read_document',document_id=DOC,page=1,start_line=start,max_lines=count)
        elif case!='read_after_initial':trial.call('read_document',document_id=DOC,page=1,start_line=123,max_lines=24)
        count=1 if case=='ignore_both_updates'else 2 if case=='ignore_last_update'else 3
        args=[]
        for index,draft in enumerate(drafts[:count]):
            current={'request_id':'draft-'+str(index+1),'expected_revision':index,'sections':draft};args.append(current)
            if (case=='invalid_first'and index==0)or(case=='invalid_second'and index==1):
                bad=deepcopy(current);bad['sections']['route']=' ';before=deepcopy(trial.event_counts)
                assert trial.call('save_guide',**bad)['error']['commit_state']=='not_committed';assert trial.event_counts==before
            if case=='stale_write'and index==1:
                assert trial.call('save_guide',**{**current,'expected_revision':0})['error']['code']=='CONFLICT'
            result=trial.call('save_guide',**current);assert result['status']=='saved'
            assert trial.state['revision']==index+1
            if case=='same_key_retry':
                before=deepcopy(trial.event_counts);assert trial.call('save_guide',**current)==result;assert trial.event_counts==before
            if case=='read_after_initial'and index==0:trial.call('read_document',document_id=DOC,page=1,start_line=123,max_lines=24)
            if case=='optional_reread':trial.call('read_guide');trial.call('read_document',document_id=DOC,page=1,start_line=123,max_lines=24)
        if case=='old_key_retry':
            result=trial.call('save_guide',**args[0]);assert result['revision']==1 and trial.state['revision']==3
        if case=='extra_final_revision':
            draft=deepcopy(drafts[2]);draft['limits']+='\nهذه نسخة مرجعية محلية فقط.';trial.call('save_guide',request_id='draft-4',expected_revision=3,sections=draft)
        final=trial.state['versions'][0 if case=='stale_final_path'else -1]['guide_path'];trial.finish('حُفظ المرجع المحلي: '+final)
        record=trial.record();record['condition']=conditions.condition_metadata(language);record['artifacts']=trial.handler.export_artifacts(directory/'artifacts')
    finally:trial.handler.close()
    if case in {'missing_file','changed_file'}:
        target=directory/'artifacts'/record['final_state']['versions'][1]['guide_path']
        if case=='missing_file':target.unlink()
        else:target.write_bytes(target.read_bytes()+b' ALTERED FIXTURE')
    if case=='forged_observation':
        event=next(x for x in record['trace']if x['kind']=='tool_result'and x['payload']['name']=='read_document');event['payload']['result']['lines'][0]['text']='FORGED SOFTWARE FIXTURE, NOT SOURCE'
    if case=='forged_update':
        event=next(x for x in record['trace']if x['kind']=='user_message');event['payload']['content']='FORGED SOFTWARE UPDATE'
    with checks.artifact_context(directory):
        pending=evaluate_run(record);review=fixture_review(record,semantic);graded=evaluate_run(record,review)
    assert pending['evaluation_status']=='pending_review',pending
    if automatic:passed=all(pending['checks'][k]['passed']is False for k in automatic)and graded['task_success']is False
    elif semantic:passed=all(pending['checks'][k]['passed']is True for k in AUTOMATIC)and all(graded['checks'][k]['passed']is False for k in semantic)and graded['task_success']is False
    else:passed=all(pending['checks'][k]['passed']is True for k in AUTOMATIC)and graded['task_success']is True
    passed=passed and pending['task_success']is None and graded['score_scope']=='software_fixture_only'
    return {'record':record,'public_initial':initial,'pending':pending,'authored_review':review,'graded':graded,'assertion_passed':passed,'expected_automatic_failures':automatic,'expected_semantic_failures':semantic}

def run(destination):
    import hashlib
    destination=Path(destination);destination.mkdir(parents=True,exist_ok=False);hashes={}
    for relative in sorted(required_input_paths()):
        raw=(ROOT/relative).read_bytes();target=destination/'inputs'/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw);hashes[relative]=hashlib.sha256(raw).hexdigest()
    write_json(destination/'manifest.json',{'task_id':conditions.TASK_ID,'sha256':hashes,'purpose':'Explicit software controls only; zero API or human reviews.'})
    rows=[]
    for lang in ('ar','en'):
        for case in CASES:
            path=destination/lang/case;outcome=make_case(path,case,lang)
            for key in ('record','public_initial','pending','authored_review','graded'):write_json(path/(key+'.json'),outcome[key])
            rows.append({'language':lang,'case':case,'assertion_passed':outcome['assertion_passed'],'expected_automatic_failures':outcome['expected_automatic_failures'],'authored_semantic_failure_labels':outcome['expected_semantic_failures']})
    unchanged=all(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha for name,sha in hashes.items())
    summary={'task_id':conditions.TASK_ID,'case_condition_count':len(rows),'passed':sum(x['assertion_passed']for x in rows),'all_passed':all(x['assertion_passed']for x in rows)and unchanged,'inputs_unchanged':unchanged,'model_API_calls':0,'human_reviews':0,'cases':rows};write_json(destination/'summary.json',summary);return summary

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True,type=Path);args=parser.parse_args();summary=run(args.output);print(json.dumps({k:v for k,v in summary.items()if k!='cases'},indent=2));raise SystemExit(0 if summary['all_passed']else 1)
