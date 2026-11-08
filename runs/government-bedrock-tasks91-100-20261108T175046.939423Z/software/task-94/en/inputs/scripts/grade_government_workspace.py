#!/usr/bin/env python3
"""Apply an identified, digest-bound human review to a workspace episode."""
import importlib
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from runtime.catalog import get_profile
from domains.government.shared.grading import (InputVersionError, read_json, verify_snapshot,
    apply_review, grade_main)
from domains.government.shared.workspace_snapshot import required_input_paths
from domains.government.shared.workspace_checks import artifact_context, inventory, same


def verify_run_inputs(record,manifest_path):
    task_id=record['task']['task_id']
    profile=get_profile(task_id)
    manifest_path=Path(manifest_path)
    manifest=read_json(manifest_path)
    if manifest.get('task_id')!=task_id:
        raise InputVersionError('Task/manifest mismatch')
    verify_snapshot(ROOT,record,manifest_path,manifest,required_input_paths(task_id))
    condition=importlib.import_module(profile['package'].replace('/','.')+'.conditions')
    language=record.get('condition',{}).get('tool_language')
    if language not in {'ar','en'} or not same(record['condition'],condition.condition_metadata(language)) or not same(record['task'],condition.task_for_condition(language)):
        raise InputVersionError('Task or condition differs from trusted frozen inputs')
    if not same(manifest.get('condition'),record['condition']):
        raise InputVersionError('Manifest condition differs')
    if record.get('model_run_settings') and not same(record['model_run_settings']['condition'],record['condition']):
        raise InputVersionError('Model condition differs')
    actual,_=inventory(manifest_path.parent/'artifacts')
    if not same(actual,record.get('artifacts')):
        raise InputVersionError('Actual artifact bytes are missing or changed')
    return manifest


def apply_human_review(record,review,*,episode_directory=None):
    return apply_review(record,review,task_id=record['task']['task_id'],
                        episode_directory=episode_directory,artifact_context=artifact_context)


def main(argv=None):
    import argparse
    argv=sys.argv[1:] if argv is None else argv
    preliminary=argparse.ArgumentParser(add_help=False)
    preliminary.add_argument('--record',type=Path,required=True)
    args,_=preliminary.parse_known_args(argv)
    try:
        task_id=read_json(args.record)['task']['task_id']
        required_input_paths(task_id)
    except (OSError,ValueError,KeyError) as exc:
        preliminary.error(str(exc))
    return grade_main(argv,description=__doc__,task_id=task_id,verify_inputs=verify_run_inputs,
                      apply_human_review=apply_human_review,artifacts=True)


if __name__=='__main__':
    raise SystemExit(main())
