"""Offline form-layout evaluator correction, preserving original API episodes.

Run with --output a NEW directory. For retained reproduction, also pass
--overlay-dir docs/government/forms71_73_layout_correction.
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
 r=subprocess.run([sys.executable,'-I','-B','-c',WORKER,str(tree),str(episode),phase],cwd=tree,env=env,text=True,capture_output=True,timeout=180)
 if r.returncode:raise RuntimeError(r.stderr[-5000:])
 return json.loads(r.stdout)
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,default=Path.cwd());parser.add_argument('--output',required=True,type=Path);parser.add_argument('--overlay-dir',type=Path)
 args=parser.parse_args();root=args.root.resolve();out=args.output.resolve();out.mkdir(parents=True,exist_ok=False)
 original=root/'runs/government-bedrock-forms71-73-20261108T093356.182000Z'
 assert (original/'followup_selection.json').is_file()
 paths=['domains/government/shared/form_checks.py','domains/government/scenarios/jo_family_replacement_form/expected_results.json']
 overlay={p:(args.overlay_dir/Path(p).name if args.overlay_dir else root/p).read_bytes() for p in paths}
 for p,raw in overlay.items():(out/Path(p).name).write_bytes(raw)
 plan={'kind':'Private form-layout evaluator correction, not a model rerun or human review','original_root':original.relative_to(root).as_posix(),'reason':'Judge actual rendered overlay ink instead of unused layout rectangles. Accept equivalent unambiguous marks in the damaged checkbox. Task72 requires a fictional-data label (not mandatory extra training wording) anywhere blank: check actual original pixels rather than requiring the authored top position. Wrong fields, government-area ink and obscured originals remain failures.','overlay_sha256':{p:sha(raw) for p,raw in overlay.items()},'public_model_inputs_changed':False,'model_API_calls':0,'human_reviews':0}
 write(out/'plan.json',plan);results=[]
 episodes=sorted(original.glob('initial/task-*/*/record.json'))+sorted(original.glob('followups/task-*/*/record.json'))
 for rp in episodes:
  episode=rp.parent;old=read(episode/'evaluation.pending.json')
  if old.get('evaluation_status')=='infrastructure_error':continue
  before=tree_hashes(episode);manifest=read(episode/'manifest.json');record=read(rp)
  assert tree_hashes(episode/'inputs')==manifest['sha256']
  relevant={p:raw for p,raw in overlay.items() if p in manifest['sha256']}
  with tempfile.TemporaryDirectory() as tmp:
   tree=Path(tmp)/'frozen';shutil.copytree(episode/'inputs',tree)
   strict=worker(tree,episode,'original');assert strict['evaluation']==old,'Original evaluation not reproduced'
   for p,raw in relevant.items():(tree/p).write_bytes(raw)
   expected=dict(manifest['sha256']);expected.update({p:sha(raw) for p,raw in relevant.items()});assert tree_hashes(tree)==expected
   corrected=worker(tree,episode,'corrected');new=corrected['evaluation'];assert corrected['run_digest']==strict['run_digest']
   changed=[k for k in old['checks'] if old['checks'][k]!=new['checks'][k]];assert set(changed)<={'form_completion'},changed
   for key in ['condition','run_digest','review_provenance','evaluation_status','task_success','score_scope']:assert old[key]==new[key],key
   assert new['task_success'] is None and new['axes']['quality'] is None
   assert new['checks']['workspace_integrity']['passed']
   assert all(c['passed'] is None for c in new['checks'].values() if c['method']=='review')
   assert tree_hashes(tree)==expected
  assert tree_hashes(episode)==before,'Original evidence was modified'
  rel=episode.relative_to(original);dest=out/('-'.join(rel.parts));dest.mkdir()
  shutil.copyfile(episode/'evaluation.pending.json',dest/'original_evaluation.json');write(dest/'corrected_evaluation.json',new)
  result={'episode':episode.relative_to(root).as_posix(),'tool_language':rel.parts[-1],'attempt':rel.parts[0],'task_id':record['task']['task_id'],'run_digest':strict['run_digest'],'original_evaluation_sha256':sha((episode/'evaluation.pending.json').read_bytes()),'original_input_manifest_sha256':sha((episode/'manifest.json').read_bytes()),'original_strict_inputs_verified':True,'original_evaluation_exactly_reproduced':True,'original_evidence_unchanged':True,'private_overlay_only':True,'applied_overlay_sha256':{p:sha(raw) for p,raw in relevant.items()},'changed_checks':changed,'original_failures':old['known_required_failures'],'corrected_failures':new['known_required_failures'],'human_review_pending':True}
  write(dest/'provenance.json',result);results.append(result);print(str(rel),changed,flush=True)
 write(out/'summary.json',dict(plan,episodes=results))
if __name__=='__main__':main()
