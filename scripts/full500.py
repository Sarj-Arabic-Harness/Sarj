"""Check or launch the balanced Arabic Sarj study, one independent process per model."""
import argparse
from collections import Counter
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv
from runtime.experiments import preflight, registry_for, resolve_config, run_experiment, select_tasks

CONFIG = ROOT / 'configs/benchmark/full500/ar.json'
DOMAINS = ('education', 'healthcare', 'islamic', 'commercial', 'government')
SMOKE = ['SARJ-ES2-MD-5000006-ar', 'SARJ-HC3-MAB-ADAPT-S1715871-625538-ar',
         'ISL-TA-017-ar', 'COM-GI-001-ar', 'GOV-TA-JO-010-ar']


def configure_environment():
    env_file = os.getenv('SARJ_ENV_FILE')
    if env_file and not Path(env_file).is_file():
        raise ValueError('SARJ_ENV_FILE must point to an existing dotenv file')
    load_dotenv(env_file or ROOT / '.env', override=False, interpolate=False)
    tokenizer_cache = ROOT / '.venv/share/sarj-tokenizers'
    if tokenizer_cache.is_dir():
        os.environ.setdefault('TIKTOKEN_CACHE_DIR', str(tokenizer_cache))
    for chromium in ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                     '/usr/bin/chromium', '/usr/bin/chromium-browser'):
        if Path(chromium).is_file():
            os.environ.setdefault('SARJ_CHROMIUM_PATH', chromium)
            break


def check_browser():
    """Exercise the same Chromium startup and DOM operations as government replay."""
    from playwright.sync_api import sync_playwright
    try:
        with sync_playwright() as engine:
            executable = os.environ.get('SARJ_CHROMIUM_PATH') or engine.chromium.executable_path
            with engine.chromium.launch(executable_path=executable, headless=True,
                                        args=['--no-sandbox', '--disable-dev-shm-usage']) as browser:
                page = browser.new_page()
                page.set_content('<p>Sarj offline browser check</p>')
                if page.locator('p').inner_text() != 'Sarj offline browser check':
                    raise RuntimeError('DOM check failed')
            os.environ['SARJ_CHROMIUM_PATH'] = executable
        return {'status': 'passed'}
    except Exception as exc:
        return {'status': 'blocked', 'error': type(exc).__name__,
                'message': 'Government browser replay requires a host that can start Chromium and read a local page.'}


def make_config(model, base_url=None):
    config = json.loads(CONFIG.read_text())
    config['agent']['model'] = model
    if base_url:
        config['agent']['base_url'] = base_url
    return resolve_config(config, ROOT)


@contextmanager
def output_lock(output, resume):
    output.parent.mkdir(parents=True, exist_ok=True)
    with (output.parent / ('.' + output.name + '.lock')).open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError(f'Another run is using {output}') from None
        if resume != output.exists():
            raise ValueError('Use a new output path for a fresh job or --resume with an existing job')
        yield


def run_one(args):
    model = args.model or ('mockllm/model' if args.action == 'check' else os.getenv('SARJ_MODEL'))
    if not model:
        raise ValueError('Supply --model with the Inspect provider/model ID')
    if args.action != 'check' and model.startswith('mockllm/'):
        raise ValueError('Use check for offline validation. Live results require an evaluated model ID.')
    config = make_config(model, args.base_url)
    registry = registry_for(config, ROOT)
    selected = select_tasks(config, registry)
    counts = Counter(t['domain'] for _, t in selected)
    ids = {t['task_id'] for _, t in selected}
    if counts != {domain: 100 for domain in DOMAINS} or len(ids) != 500 or len(config['task_ids']) != 500:
        raise ValueError(f'Expected exactly 100 unique cases per domain. Loaded {dict(counts)}')
    if args.action == 'check':
        checked = preflight(config, registry)
        browser = check_browser()
        print(json.dumps({'model': model, 'tasks': len(ids), 'by_domain': counts,
                          'model_requests_made': checked['model_requests_made'],
                          'packs': {p['pack_id']: p.get('tasks') for p in checked['packs']},
                          'browser': browser}, indent=2), flush=True)
        if browser['status'] != 'passed':
            raise SystemExit(1)
        return
    if args.action == 'smoke':
        subset = [t['domain'] for _, t in selected if t['task_id'] in SMOKE]
        if sorted(subset) != sorted(DOMAINS):
            raise ValueError('Smoke selection must include one case per domain')
        config['task_ids'] = SMOKE
    browser = check_browser()
    if browser['status'] != 'passed':
        raise SystemExit(browser['message'])
    output = args.output.resolve()
    with output_lock(output, args.resume):
        summary = run_experiment(config, output, root=ROOT, registry=registry, resume=args.resume)
    print(json.dumps({'output': str(output), 'tasks': summary['trials'],
                      'pending_review': summary['pending_review'],
                      'infrastructure_attempts': summary['infrastructure_attempts']}))


def run_roster(args):
    rows = json.loads(args.roster.read_text())
    if not isinstance(rows, list) or not rows:
        raise ValueError('Roster must be a nonempty JSON list')
    names, endpoints = set(), set()
    for row in rows:
        if not isinstance(row, dict) or not {'name', 'model'} <= row.keys() <= {'name', 'model', 'base_url'}:
            raise ValueError('Each roster entry requires name and model, with optional base_url')
        name, model, url = row['name'], row['model'], row.get('base_url')
        if not isinstance(name, str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]*', name) or name in names:
            raise ValueError('Give every model a unique filesystem-safe name')
        if not isinstance(model, str) or (url is not None and not isinstance(url, str)):
            raise ValueError('Models and base URLs must be strings')
        if (model, url) in endpoints or (args.action != 'check' and model.startswith('mockllm/')):
            raise ValueError('Duplicate model endpoint or mock model in a live roster')
        make_config(model, url)
        if args.action != 'check' and not args.resume and (args.output / name).exists():
            raise ValueError(f'Output already exists for {name}. Use a new directory or --resume.')
        names.add(name)
        endpoints.add((model, url))
    children = []
    try:
        for row in rows:
            cmd = [sys.executable, str(Path(__file__).resolve()), args.action, '--model', row['model']]
            if row.get('base_url'):
                cmd.extend(['--base-url', row['base_url']])
            if args.action != 'check':
                output = args.output.resolve() / row['name']
                cmd.extend(['--output', str(output)])
                if args.resume and output.exists():
                    cmd.append('--resume')
            children.append((row['name'], subprocess.Popen(cmd)))
        failed = [name for name, child in children if child.wait()]
        if failed:
            raise SystemExit('Jobs with errors: ' + ', '.join(failed))
    finally:
        for _, child in children:
            if child.poll() is None:
                child.terminate()
                child.wait()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['check', 'smoke', 'run'])
    selector = parser.add_mutually_exclusive_group()
    selector.add_argument('--model', help='Inspect provider/model ID')
    selector.add_argument('--roster', type=Path, help='JSON list of model endpoints to launch concurrently')
    parser.add_argument('--base-url', help='Endpoint for a single evaluated model')
    parser.add_argument('--output', type=Path, help='Result directory for one model, or parent directory for a roster')
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    if args.action != 'check' and not args.output:
        parser.error('smoke and run require --output')
    if args.base_url and not args.model:
        parser.error('--base-url requires --model')
    if args.action == 'check' and (args.resume or args.output):
        parser.error('check does not write or resume result directories')
    configure_environment()
    if args.roster:
        run_roster(args)
    else:
        run_one(args)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, FileNotFoundError) as exc:
        sys.exit(str(exc))
