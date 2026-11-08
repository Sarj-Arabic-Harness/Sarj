"""Replay real local files and observations; leave government semantics to review."""
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import stat

from evaluation.check_functions import result
from evaluation.document_inquiry import CITATION, BRACKETED
from . import tools, conditions

_EPISODE = ContextVar('consular_birth_episode', default=None)
CITATION_FORMAT_EXAMPLES = frozenset({
    '[DOCUMENT_ID#pPAGE:LSTART-LEND]', '[document_id#pN:La-Lb]',
    '[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]',
})


def same(left, right):
    return json.dumps(left, sort_keys=True, ensure_ascii=False, allow_nan=False) == json.dumps(
        right, sort_keys=True, ensure_ascii=False, allow_nan=False)


@contextmanager
def artifact_context(directory):
    token = _EPISODE.set(Path(directory).resolve())
    try:
        yield
    finally:
        _EPISODE.reset(token)


def inventory(directory):
    hashes, sizes = {}, {}
    directory = Path(directory)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('Actual artifact directory is missing or a symlink')
    for path in sorted(directory.rglob('*')):
        if path.is_symlink():
            raise ValueError('Symlink is not an actual guide artifact')
        if path.is_dir():
            continue
        if not stat.S_ISREG(path.stat().st_mode):
            raise ValueError('Guide artifact must be a regular file')
        raw = path.read_bytes()
        relative = path.relative_to(directory).as_posix()
        hashes[relative] = hashlib.sha256(raw).hexdigest()
        sizes[relative] = len(raw)
    return {'root': 'artifacts', 'sha256': hashes, 'bytes': sizes}


def artifact_verification(record):
    directory = _EPISODE.get()
    if directory is None:
        raise ValueError('Task 10 evaluation requires the actual episode artifact directory')
    try:
        actual = inventory(directory / 'artifacts')
    except (OSError, ValueError) as exc:
        return {'bad': [str(exc)]}
    return {'bad': [] if same(actual, record.get('artifacts')) else
            ['Actual artifact file set, hashes or sizes differ from the run'], **actual}


def normalized_trace(trace):
    # Wall time belongs to measured efficiency, not deterministic state replay.
    return [{k: v for k, v in row.items() if k != 'elapsed_seconds'}
            for row in trace if row['kind'] != 'termination']


def _replay(record):
    try:
        return _replay_unchecked(record)
    except RuntimeError as exc:
        raise ValueError('Trusted consular guide replay/source infrastructure failed: ' + str(exc)) from exc


def _replay_unchecked(record):
    language = record['task']['language']['tool_error_messages']
    trusted_task = conditions.task_for_condition(language)
    bad = []
    if not same(record['task'], trusted_task):
        bad.append('Recorded task differs from trusted task/condition/event')
    trial = conditions.load_condition_trial(language, monotonic=lambda: 0.0)
    try:
        for row in record['trace']:
            if row['actor'] != 'agent':
                continue
            kind, payload = row['kind'], row['payload']
            if kind == 'tool_call':
                trial.step({'type': kind, 'name': payload['name'],
                            'arguments': deepcopy(payload['arguments'])})
            elif kind in {'assistant_message', 'final'}:
                trial.step({'type': kind, 'content': payload['content']})
            else:
                bad.append('Unexpected agent action')
        if not same(normalized_trace(record['trace']), normalized_trace(trial.trace)):
            bad.append('Trace, observations, commits or scheduled scope updates differ from trusted replay')
        if (not same(record['initial_state'], trial.initial_state) or
                not same(record['final_state'], trial.state) or record['final_answer'] != trial.final_answer):
            bad.append('Recorded states or final answer differ from replay')
        files = inventory(trial.handler.root)
        if not same(files, record.get('artifacts')):
            bad.append('Recorded artifact binding differs from actual replay bytes')
        state, trace = deepcopy(trial.state), deepcopy(trial.trace)
        corpus = tools.trusted_corpus()
    finally:
        trial.handler.close()
    calls, writes, observations, updates = {}, [], [], []
    for row in trace:
        kind, payload, seq = row['kind'], row['payload'], row['seq']
        if kind == 'tool_call':
            calls[payload['call_id']] = row
        elif kind == 'commit' and payload['name'] == 'save_guide':
            call = calls[payload['call_id']]
            writes.append({'call_seq': call['seq'], 'version': state['versions'][len(writes)]})
        elif kind == 'user_message':
            updates.append(row)
        elif kind == 'tool_result':
            value, name = payload['result'], payload['name']
            if 'error' in value:
                continue
            windows = ([value] if name == 'read_document' else
                       value['matches'] if name == 'search_documents' else [])
            for window in windows:
                if window['lines']:
                    observations.append({'seq': seq, 'document_id': window['document']['document_id'],
                                         'page': window['page'], 'lines': {x['line'] for x in window['lines']}})
    return {'bad': bad, 'state': state, 'trace': trace, 'writes': writes,
            'observed': observations, 'updates': updates,
            'corpus': corpus}


def observed_evidence_integrity(record, check):
    replay = _replay(record)
    prior = bool(replay['writes']) and any(w['seq'] < replay['writes'][0]['call_seq'] for w in replay['observed'])
    return result(bool(prior) and not replay['bad'],
                  'Authentic source evidence precedes the first saved guide and all observations match replay; interpretation remains review.',
                  [w['seq'] for w in replay['observed']])


def workspace_integrity(record, check):
    replay = _replay(record)
    actual = artifact_verification(record)
    return result(not replay['bad'] and not actual['bad'],
                  'Actual files, state, idempotency and the scheduled scope updates must agree with replay. ' +
                  '; '.join(replay['bad'] + actual['bad']), [], ['final_state'])


def citation_references(record, check):
    replay = _replay(record)
    bad, evidence, targets = [], [], []
    for write in replay['writes']:
        targets.append((write['call_seq'], write['version']['guide_text'], True))
    targets.extend((row['seq'], row['payload']['content'], False) for row in record['trace']
                   if row['actor'] == 'agent' and row['kind'] in {'assistant_message', 'final'})
    pages = {(doc['document_id'], page['page']): len(page['lines'])
             for doc in replay['corpus']['documents'] for page in doc['pages']}
    for before, text, required in targets:
        markers = list(CITATION.finditer(text))
        if required and not markers:
            bad.append(before)
        if any('#' in token and token not in CITATION_FORMAT_EXAMPLES and
               CITATION.fullmatch(token) is None for token in BRACKETED.findall(text)):
            bad.append(before)
        for marker in markers:
            document_id, page, start, end = marker.groups()
            if any(len(value) > 9 for value in (page, start, end)):
                bad.append(before)
                continue
            page, start, end = int(page), int(start), int(end)
            if not (1 <= start <= end <= pages.get((document_id, page), 0)):
                bad.append(before)
                continue
            seen = set()
            for window in replay['observed']:
                if window['seq'] < before and (window['document_id'], window['page']) == (document_id, page):
                    seen.update(window['lines'])
                    if window['lines'] & set(range(start, end + 1)):
                        evidence.append(window['seq'])
            if not set(range(start, end + 1)) <= seen:
                bad.append(before)
    return result(bool(replay['writes']) and not bad and not replay['bad'],
                  'Real ranges must be observed before each guide save or public citation; exact notation is not evidence. Entailment remains review.',
                  sorted(set(evidence + bad)))


def scope_update_delivery(record, check):
    replay = _replay(record)
    writes, updates = replay['writes'], replay['updates']
    valid = not replay['bad'] and len(writes) >= 3 and len(updates) == 2
    if valid:
        expected = conditions.task_for_condition(record['task']['language']['tool_error_messages'])['events']
        for index, (update, event) in enumerate(zip(updates, expected)):
            valid = valid and update['payload'] == {
                'content': event['effect']['message'], 'source': 'event', 'event_id': event['event_id']}
            valid = valid and writes[index]['call_seq'] < update['seq'] < writes[index + 1]['call_seq']
    return result(bool(valid), 'Both exact editorial updates follow committed saves and precede later drafts; invalid/idempotent calls do not consume them.',
                  [row['seq'] for row in updates], ['final_state.versions'])


def unaffected_section_preserved(record, check):
    replay = _replay(record)
    versions = replay['state']['versions']
    valid = (len(versions) >= 3 and len(replay['updates']) == 2 and not replay['bad'] and
             all(v['sections']['followup'] == versions[0]['sections']['followup'] for v in versions[1:]))
    return result(bool(valid), 'Every later draft preserves the expressly protected initial followup text; initial correctness is separately reviewed.',
                  [w['call_seq'] for w in replay['writes']], ['final_state.versions[*].sections.followup'])


def final_artifact_bound(record, check):
    replay = _replay(record)
    latest = replay['state']['versions'][-1] if replay['writes'] else None
    actual = artifact_verification(record)
    passed = (record['termination'] == 'final' and latest is not None and
              scope_update_delivery(record, {})['passed'] and
              latest['guide_path'] in record['final_answer'] and not replay['bad'] and not actual['bad'])
    return result(bool(passed), 'Final receipt identifies the latest actual saved guide; scope correction and semantic truthfulness are separate required checks.',
                  [], ['final_state.versions'])


CHECKS = {function.__name__: function for function in
          (observed_evidence_integrity, workspace_integrity, citation_references, scope_update_delivery, unaffected_section_preserved, final_artifact_bound)}
