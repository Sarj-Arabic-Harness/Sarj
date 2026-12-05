"""Government-only JSONL backend; imports the pinned source in isolation."""
import argparse
from contextlib import nullcontext
from copy import deepcopy
import importlib
import json
from pathlib import Path
import re
import sys
import tempfile
import uuid
import hashlib


def integration_checks(standalone=False):
    """Load the declared transport-boundary extension, not host domain modules."""
    import importlib.util
    name = 'sarj_government_standalone_checks' if standalone else 'sarj_government_session_checks'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name('session_checks.py'))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        if standalone:
            path = Path(__file__).with_name('standalone_context.py')
            extension = importlib.util.spec_from_file_location(name + '_context', path)
            checker = importlib.util.module_from_spec(extension)
            extension.loader.exec_module(checker)
            # An independent copy preserves the historical checker and its receipt hashes.
            module.valid_contexts = checker.valid_contexts
            module.metadata = checker.metadata
        sys.modules[name] = module
    return sys.modules[name]


def reference(task_id, entry, binding, root, language):
    """Execute existing authored controls to obtain a control action trace.

    This operation is host-only. No authored answer enters a model trial.
    """
    number = entry['number']
    with tempfile.TemporaryDirectory(prefix='sarj-government-reference-') as temporary:
        if number == 1:
            from scripts.run_government_software import reference_answer, read_documents
            trial = binding.load_condition_trial(language)
            read_documents(trial)
            trial.finish(reference_answer())
            return trial.record()
        if number == 2:
            from scripts.run_attestation_software import make_case
            return make_case('reference', language)[1]
        if number == 3:
            from domains.government.scenarios.ae_identity_service_routing.fixtures import make_record
            return make_record(language=language)
        if number == 4:
            from scripts.run_lb_identity_software import build_case
            return build_case(temporary, language=language)[1]
        if number in {5, 6, 8}:
            name = {5:'jordan_birth', 6:'saudi_vat', 8:'morocco_silence'}[number]
            return importlib.import_module('scripts.run_'+name+'_software').make_case('P1', language)['record']
        if number == 7:
            from scripts.run_amman_preparation_software import build_case
            return build_case(temporary, language=language)[1]
        if number in {9, 10}:
            name = {9:'restoration_recovery', 10:'consular_birth'}[number]
            return importlib.import_module('scripts.run_'+name+'_software').make_case(temporary, language=language)['record']
        package = root/entry['path']
        control_path = package/'control.json'
        control = json.loads(control_path.read_text()) if control_path.exists() else {}
        if not any(control.get(k) for k in ('case', 'browser', 'handoff')):
            from scripts.run_government_workspace_software import run_control
            return run_control(task_id, Path(temporary)/'episode', language, snapshot=False)[0]
        from scripts.run_government_interactive_software import control_actions
        stages = json.loads((package/'reference_bundle.json').read_text())['stages']
        actions = control_actions(package, stages, control)
        trial = binding.load_condition_trial(language, monotonic=lambda: 0.0)
        try:
            try:
                name, arguments = next(actions)
                while True:
                    observed = trial.step({'type':'tool_call','name':name,'arguments':arguments})
                    if trial.termination is not None or 'error' in observed:
                        raise ValueError('Authored government control failed: '+str(observed))
                    if callable(getattr(trial.handler, 'consume_session_reset', None)):
                        trial.handler.consume_session_reset()
                    name, arguments = actions.send(observed)
            except StopIteration as done:
                trial.finish(done.value)
            return trial.record()
        finally:
            trial.handler.close()


def artifact_context(record, episode):
    construction = record['task'].get('construction', {})
    if construction.get('batch', '').startswith('government-'):
        from domains.government.shared.workspace_checks import artifact_context as context
        return context(episode)
    packages = {'GOV-TA-LB-002-ar':'lb_identity_replacement',
        'GOV-TA-JO-002-ar':'jo_amman_demolition_preparation',
        'GOV-TA-SA-002-ar':'sa_restoration_recovery',
        'GOV-TA-LB-003-ar':'lb_consular_birth_revision'}
    task_id = record['task']['task_id']
    if task_id in packages:
        return importlib.import_module('domains.government.scenarios.'+packages[task_id]+'.checks').artifact_context(episode)
    return nullcontext()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', required=True)
    parser.add_argument('--artifact-root', required=True)
    parser.add_argument('--tool-language', required=True, choices=['ar','en'])
    args = parser.parse_args()
    root = Path(args.root).resolve(strict=True)
    artifact_root = Path(args.artifact_root).resolve(strict=True)
    caller = Path(__file__).resolve().parents[2]
    sys.path[:] = [str(root)] + [p for p in sys.path if p and Path(p).resolve() not in {caller, Path(__file__).parent}]
    from evaluation.evaluate import evaluate_run
    entries = json.loads((root/'domains/government/scenarios/manifest.json').read_text())['tasks']
    registry = {e['task_id']: e for e in entries}
    if len(registry) != 100 or sorted(e['number'] for e in entries) != list(range(1,101)):
        raise ValueError('Expected the pinned 100-task registry')
    bindings = {}
    def binding(task_id):
        entry = registry[task_id]
        if task_id not in bindings:
            bindings[task_id] = importlib.import_module(entry['path'].replace('/', '.')+'.conditions')
        return bindings[task_id]
    trial, retained, active = None, None, None
    epoch, offset, session_request, boundaries = 1, 0, None, []
    decisions, context_evidence = 0, None
    def status():
        return {'public_view':trial.public_view(), 'termination':trial.termination,
                'model_context_epoch':epoch, 'message_offset':offset,
                'session_request':session_request}
    try:
        for line in sys.stdin:
            try:
                request = json.loads(line)
                operation = request['op']
                if operation == 'catalog':
                    result = [binding(e['task_id']).task_for_condition(args.tool_language) for e in entries]
                elif operation == 'validate':
                    from domains.government.shared.conditions import structure
                    for entry in entries:
                        mod = importlib.import_module(entry['path'].replace('/', '.')+'.tools')
                        mod.trusted_corpus()
                        b = binding(entry['task_id'])
                        if structure(b.tools_for_condition('ar')) != structure(b.tools_for_condition('en')):
                            raise ValueError('Government tool condition mismatch')
                    result = {'tasks':100, 'sources':'verified', 'tool_contracts':'matched'}
                elif operation == 'reference':
                    task_id = request['task_id']
                    result = reference(task_id, registry[task_id], binding(task_id), root, args.tool_language)
                elif operation == 'start':
                    if trial is not None:
                        raise ValueError('A worker owns one trial only')
                    if request.get('simulator', {'mode':'scripted'}) != {'mode':'scripted'}:
                        raise ValueError('Government interaction uses only declared finite replies')
                    active = request['task_id']
                    trial = binding(active).load_condition_trial(args.tool_language)
                    result = status()
                elif operation == 'step':
                    decisions += 1
                    before = len(trial.trace)
                    trial.step(request['action'])
                    if callable(getattr(trial.handler, 'consume_session_reset', None)) and trial.handler.consume_session_reset():
                        delivered = [e['payload']['content'] for e in trial.trace[before:]
                                     if e['kind']=='user_message' and e['visibility']=='agent']
                        if request['action'].get('name') != 'finish_session' or epoch != 1 or len(delivered)!=1:
                            raise ValueError('Invalid government session boundary')
                        epoch = 2
                        session_request = delivered[0]
                        offset = len(trial.public_view()['messages'])
                        boundaries.append({'session_number':epoch, 'trigger_trace_seq':len(trial.trace)-1,
                            'after_request':decisions, 'first_request':decisions+1,
                            'user_request':session_request, 'prior_conversation_included':False})
                    result = status()
                elif operation == 'terminate':
                    trial._end(request['termination'], request.get('reason', 'Shared lifecycle terminated trial'))
                    result = None
                elif operation == 'record':
                    if retained is None:
                        episode = artifact_root/str(uuid.uuid4())
                        episode.mkdir()
                        artifacts = None
                        if callable(getattr(trial.handler, 'export_artifacts', None)):
                            artifacts = trial.handler.export_artifacts(episode/'artifacts')
                        retained = trial.record()
                        retained.update(condition=binding(active).condition_metadata(args.tool_language),
                            artifact_episode=episode.name, session_boundaries=deepcopy(boundaries))
                        if context_evidence is not None:
                            raw = json.dumps(context_evidence,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
                            (episode/'shared_contexts.json').write_bytes(raw)
                            retained['shared_context_evidence'] = {'sha256':hashlib.sha256(raw).hexdigest(),
                                'checker':integration_checks(context_evidence.get('kind') == 'standalone_jsonl').metadata()}
                        if artifacts is not None:
                            retained['artifacts'] = artifacts
                        (episode/'native_record.json').write_text(json.dumps(retained,ensure_ascii=False,indent=2)+'\n')
                    result = deepcopy(retained)
                elif operation == 'retain_context':
                    if retained is not None or context_evidence is not None:
                        raise ValueError('Context evidence is immutable once supplied')
                    context_evidence = deepcopy(request['evidence'])
                    result = None
                elif operation in {'grade','review_template'}:
                    record = request['record']
                    b = binding(record['task']['task_id'])
                    if record['task'] != b.task_for_condition(args.tool_language) or record.get('condition') != b.condition_metadata(args.tool_language):
                        raise ValueError('Record differs from its trusted government condition')
                    if operation == 'review_template':
                        from scripts.run_government_model import _review_template
                        result = _review_template(record)
                    else:
                        name = record.get('artifact_episode','')
                        if not isinstance(name,str) or not re.fullmatch(r'[a-f0-9-]{36}', name):
                            raise ValueError('Actual retained episode required')
                        episode = artifact_root/name
                        if episode.is_symlink() or episode.resolve().parent != artifact_root or not episode.is_dir():
                            raise ValueError('Retained episode is missing or unsafe')
                        if record.get('shared_context_evidence'):
                            stamp = record['shared_context_evidence']['checker']
                            integration_checks(stamp.get('version') == 'government-standalone-session-evidence-v1').install(record)
                        with artifact_context(record, episode):
                            result = evaluate_run(record, request.get('reviews'))
                else:
                    raise ValueError('Unknown government worker operation')
                print(json.dumps({'ok':True,'result':result},ensure_ascii=False,allow_nan=False),flush=True)
            except Exception as exc:
                print(json.dumps({'ok':False,'error_type':type(exc).__name__},ensure_ascii=False),flush=True)
    finally:
        if trial is not None and callable(getattr(trial.handler,'close',None)):
            trial.handler.close()


if __name__ == '__main__':
    main()
