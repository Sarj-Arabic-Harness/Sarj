"""Offline Task 80 sign-comparison correction; never edits original episodes.

Run from the repository with --output a NEW directory. To reproduce the retained
correction, also pass --overlay-dir docs/government/task80_sign_correction.
"""
import argparse,hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path

WORKER=r'''
import json,pathlib,sys
root,episode,phase=map(pathlib.Path,sys.argv[1:4])
sys.path.insert(0,str(root))
def deny_network(event,args):
 if event.startswith('socket.'):raise RuntimeError('Offline correction forbids network access')
sys.addaudithook(deny_network)
from scripts.grade_government_workspace import verify_run_inputs
from domains.government.shared.workspace_checks import artifact_context
from evaluation.evaluate import evaluate_run,digest_record
record=json.loads((episode/'record.json').read_text())
if str(phase)=='original':verify_run_inputs(record,episode/'manifest.json')
with artifact_context(episode):evaluation=evaluate_run(record)
evaluation['condition']=record['condition']
print(json.dumps({'evaluation':evaluation,'run_digest':digest_record(record)},ensure_ascii=False))
'''

def sha(raw):return hashlib.sha256(raw).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def tree_hashes(root):return {p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
def worker(tree,episode,phase):
 env={k:os.environ[k] for k in ['PATH','LANG','LC_ALL'] if k in os.environ}
 result=subprocess.run([sys.executable,'-I','-B','-c',WORKER,str(tree),str(episode),phase],cwd=tree,env=env,text=True,capture_output=True,timeout=180)
 if result.returncode:raise RuntimeError(result.stderr[-4000:])
 return json.loads(result.stdout)

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,default=Path.cwd());parser.add_argument('--output',required=True,type=Path);parser.add_argument('--overlay-dir',type=Path)
 args=parser.parse_args();root=args.root.resolve();out=args.output.resolve();out.mkdir(parents=True,exist_ok=False)
 original=root/'runs/government-bedrock-tasks74-80-20261107T195848.408859Z'
 assert (original/'execution_summary.json').is_file()
 paths=['domains/government/shared/workspace_checks.py','domains/government/scenarios/ae_interest_carryforward_calculation/expected_results.json']
 overlay={p:(args.overlay_dir/Path(p).name if args.overlay_dir else root/p).read_bytes() for p in paths}
 for p,raw in overlay.items():(out/Path(p).name).write_bytes(raw)
 plan={'kind':'Explicit private-evaluator correction, not a model rerun or human review','task_id':'GOV-TA-AE-016-ar','original_root':original.relative_to(root).as_posix(),'reason':'The public request asks for explained signs and does not fix the display sign of four raw source-input amount categories. Magnitudes may be represented with a statement/deduction sign; net quantities, carry balances and explicit accounting adjustments retain their signed expectations.','overlay_sha256':{p:sha(raw) for p,raw in overlay.items()},'public_model_inputs_changed':False,'model_API_calls':0,'human_reviews':0}
 write(out/'plan.json',plan)
 results=[]
 for phase in ['initial','followups']:
  for language in ['ar','en']:
   episode=original/phase/'task-80'/language
   before=tree_hashes(episode);manifest=read(episode/'manifest.json');record=read(episode/'record.json')
   assert record['task']['task_id']==plan['task_id']
   assert tree_hashes(episode/'inputs')==manifest['sha256']
   with tempfile.TemporaryDirectory() as tmp:
    tree=Path(tmp)/'frozen';shutil.copytree(episode/'inputs',tree)
    strict=worker(tree,episode,'original');old=read(episode/'evaluation.pending.json');assert strict['evaluation']==old,'Original evaluation not reproduced'
    for p,raw in overlay.items():(tree/p).write_bytes(raw)
    expected=dict(manifest['sha256']);expected.update(plan['overlay_sha256']);assert tree_hashes(tree)==expected,'Unexpected overlay changes'
    corrected=worker(tree,episode,'corrected');new=corrected['evaluation'];assert corrected['run_digest']==strict['run_digest']
    changed=[k for k in old['checks'] if old['checks'][k]!=new['checks'][k]]
    assert set(changed)<={'structured_results'},changed
    for key in ['condition','run_digest','review_provenance','evaluation_status','task_success','score_scope']:
     assert old[key]==new[key],key
    assert new['task_success'] is None and new['axes']['quality'] is None
    assert new['checks']['workspace_integrity']['passed']
    assert all(c['passed'] is None for c in new['checks'].values() if c['method']=='review')
    assert tree_hashes(tree)==expected
   assert tree_hashes(episode)==before,'Original evidence was modified'
   dest=out/(phase+'-'+language);dest.mkdir();shutil.copyfile(episode/'evaluation.pending.json',dest/'original_evaluation.json');write(dest/'corrected_evaluation.json',new)
   result={'episode':episode.relative_to(root).as_posix(),'tool_language':language,'attempt':phase,'run_digest':strict['run_digest'],'original_evaluation_sha256':sha((episode/'evaluation.pending.json').read_bytes()),'original_input_manifest_sha256':sha((episode/'manifest.json').read_bytes()),'original_strict_inputs_verified':True,'original_evaluation_exactly_reproduced':True,'original_evidence_unchanged':True,'private_overlay_only':True,'changed_checks':changed,'original_failures':old['known_required_failures'],'corrected_failures':new['known_required_failures'],'human_review_pending':True}
   write(dest/'provenance.json',result);results.append(result);print(phase,language,changed,flush=True)
 write(out/'summary.json',dict(plan,episodes=results))
if __name__=='__main__':main()
