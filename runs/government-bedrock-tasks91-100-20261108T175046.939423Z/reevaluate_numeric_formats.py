"""Separate replay-bound format checks; never overwrite original evaluations."""
from pathlib import Path
import hashlib,json,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1];sys.path.insert(0,str(ROOT))
from domains.government.shared.case_files_checks import CaseFilesChecks
from domains.government.shared.workspace_checks import artifact_context
read=lambda p:json.loads(p.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
results=[]
for number,scenario in [(98,'sa_vat_registration_ledger'),(99,'sa_sweetened_beverage_ledger')]:
 run=OUT/'initial'/f'task-{number}'/'en';relative=Path('domains/government/scenarios')/scenario;package=ROOT/relative
 old=read(run/'inputs'/relative/'expected_results.json');new=read(package/'expected_results.json')
 omit={'json_string_aliases','json_value_aliases'}
 assert {k:v for k,v in old.items() if k not in omit}=={k:v for k,v in new.items() if k not in omit}
 for name in ['task.json','tools.json','conditions.json','case_files.json','case_fixture.json','full_sources.json','source_lock.json']:
  assert sha(package/name)==sha(run/'inputs'/relative/name),(number,name)
 record=read(run/'record.json');original=read(run/'evaluation.pending.json')
 with artifact_context(run):verdict=CaseFilesChecks(package).structured_results(record,{})
 assert verdict['passed'],(number,verdict)
 results.append({'task':number,'language':'en','run':run.relative_to(ROOT).as_posix(),'record_sha256':sha(run/'record.json'),'original_evaluation_sha256':sha(run/'evaluation.pending.json'),'original_expected_results_sha256':sha(run/'inputs'/relative/'expected_results.json'),'new_expected_results_sha256':sha(package/'expected_results.json'),'old_verdict':original['checks']['structured_results'],'new_verdict':verdict,'other_original_automatic_findings':[k for k,v in original['checks'].items() if k!='structured_results' and v.get('passed') is False]})
result={'kind':'Separate deterministic format-only reevaluation, not an API rerun or human grade','scope':'structured_results only; originals, recorded requests/responses, artifacts and evaluations are not edited. Replay verifies identical actual tool observations/state/files under the current runtime. Public inputs/source/case bindings are unchanged for these two tasks.','changes':'Exact calendar boundary dates are accepted for month windows; null is accepted only for already-required excluded juice/milk tax. Numeric answers and every other private criterion are unchanged.','human_reviews':0,'semantic_successes_claimed':0,'results':results}
(OUT/'numeric_format_reevaluation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('Separate structured-results checks pass for98EN and99EN; no other original automatic findings. Human review pending.')
