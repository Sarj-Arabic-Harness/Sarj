"""Current benchmark entry and explicit legacy config paths; no agent execution."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def current_benchmark(root=ROOT):
    value=json.loads((Path(root)/'benchmark.current.json').read_text())
    if value.get('schema_version')!='sarj-current-benchmark-v1':
        raise ValueError('Unsupported current benchmark registry')
    return value


def benchmark_config(language=None,control=None,*,root=ROOT):
    entry=current_benchmark(root);language=language or entry['default_language']
    if language not in entry['configs']:raise ValueError('Unsupported benchmark language')
    if control is not None and control not in {'positive','negative'}:raise ValueError('Unsupported engineering control')
    return Path(root)/(entry['controls'][language][control] if control else entry['configs'][language])


def config_path(reference,root=ROOT):
    """Existing custom files remain supported; missing old repo paths use aliases.

    Alias targets must stay in configs/. No fallback to a different population.
    This also lets source builders write archived configurations in place.
    """
    root=Path(root).resolve();path=Path(reference)
    candidate=path if path.is_absolute() else root/path
    if candidate.is_file():return candidate
    resolved=candidate.resolve()
    if not resolved.is_relative_to(root):return candidate
    aliases=root/'configs/archive/aliases.json'
    if not aliases.is_file():return candidate
    table=json.loads(aliases.read_text())
    if table.get('schema_version')!='sarj-config-path-aliases-v1':raise ValueError('Unsupported config alias map')
    target=table['paths'].get(resolved.relative_to(root).as_posix())
    if target is None:return candidate
    result=(root/target).resolve()
    if not result.is_relative_to(root/'configs') or result==resolved:
        raise ValueError('Invalid archived configuration target')
    return result


def read_config(reference,root=ROOT):
    from runtime.adapters import strict_json
    return strict_json(config_path(reference,root).read_text(encoding='utf-8'))
