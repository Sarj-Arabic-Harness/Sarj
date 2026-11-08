"""Reproduce the private status-equivalence correction using frozen code only.

Use --output NEW_DIRECTORY. Original episodes/grades are never edited. No API
calls or human ratings. This helper is archived with this specific correction.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
COHORT = HERE.parent
EXPECTED = 'domains/government/scenarios/qa_school_premises_dossier_audit/expected_results.json'


def read(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    destination = args.output.resolve()
    destination.mkdir(parents=True, exist_ok=False)
    corrected = read(HERE/'expected_results.corrected.json')
    for language in ['ar', 'en']:
        episode = COHORT/'primary/task-21'/language
        manifest = read(episode/'manifest.json')
        previous = read(episode/'inputs'/EXPECTED)
        previous['json_value_aliases']['inventory_audit.json'].append(
            {'path':['items','I06','status'], 'values':['unverified_type','wrong_scope']})
        if previous != corrected:
            raise ValueError('Correction changes more than the documented status equivalence')
        with tempfile.TemporaryDirectory(prefix='sarj-frozen-task21-') as directory:
            frozen = Path(directory)
            for relative, expected_hash in manifest['sha256'].items():
                path = Path(relative)
                if path.is_absolute() or '..' in path.parts:
                    raise ValueError('Unsafe frozen input path')
                source = episode/'inputs'/path
                if source.is_symlink() or hashlib.sha256(source.read_bytes()).hexdigest()!=expected_hash:
                    raise ValueError('Changed frozen input: '+relative)
                target = frozen/path
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(source,target)
            (frozen/EXPECTED).write_bytes((HERE/'expected_results.corrected.json').read_bytes())
            output = destination/(language+'.evaluation.pending.json')
            code = '''import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from evaluation.evaluate import evaluate_run
from domains.government.shared.workspace_checks import artifact_context
p=Path(sys.argv[2]); record=json.loads((p/'record.json').read_text())
with artifact_context(p): result=evaluate_run(record)
Path(sys.argv[3]).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\\n')
'''
            subprocess.run([sys.executable,'-c',code,str(frozen),str(episode),str(output)],cwd=frozen,check=True)
            result=read(output)
            if result != read(HERE/(language+'.evaluation.pending.json')):
                raise ValueError('Reproduced evaluation differs from retained correction')
    print('Reproduced both evaluations from frozen inputs; original evidence unchanged;0 API calls.')


if __name__=='__main__':
    main()
