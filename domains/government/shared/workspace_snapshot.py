"""Explicit dependency closure for document-workspace episodes.

Keep registry task definitions and imported Python modules, selected task
material, shared contracts/evaluator and that task's actual source originals.
Unrelated task PDFs and archived runs are not duplicated into each episode.
"""
import hashlib
import json
from pathlib import Path

from runtime.catalog import get_profile
from .workspace import ROOT


def required_input_paths(task_id):
    profile=get_profile(task_id)
    if profile['task'].get('construction',{}).get('batch') not in {'government-02','government-03','government-04','government-05','government-06','government-07','government-08', 'government-09', 'government-10'}:
        raise ValueError('Select a registered document-workspace task')
    package=ROOT/profile['package']
    files=set()
    def include(folder,pattern='*'):
        for p in folder.rglob(pattern):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix not in {'.pyc','.pyo'} and not p.name.startswith('.env'):
                files.add(p.relative_to(ROOT).as_posix())
    for name in ('runtime','evaluation','domains/government/shared'):
        include(ROOT/name)
    include(ROOT/'domains/government','*.py')
    include(package)
    for relative in json.loads((package/'source_lock.json').read_text()):files.add(relative)
    for domain in ('islamic','commercial','government'):
        base=ROOT/'domains'/domain
        for p in [base/'tasks.json',base/'scenarios/manifest.json',*(base/'scenarios').glob('*/task.json')]:
            files.add(p.relative_to(ROOT).as_posix())
    for name in ('run_government_model.py','grade_government_workspace.py','run_government_workspace_software.py',
                 'export_government_walkthrough.py','build_government_corpus.py','run_government_interactive_software.py','run_government_case_software.py'):
        files.add('scripts/'+name)
    files.add('configs/government-workspace-requirements.txt')
    return files


def snapshot_inputs(destination,task_id):
    hashes={}
    for relative in sorted(required_input_paths(task_id)):
        raw=(ROOT/relative).read_bytes()
        target=Path(destination)/'inputs'/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(raw)
        hashes[relative]=hashlib.sha256(raw).hexdigest()
    return hashes
