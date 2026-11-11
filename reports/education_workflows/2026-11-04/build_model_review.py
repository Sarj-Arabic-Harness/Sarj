"""Render retained preflight evidence; no execution, regrading or model calls.

Reuse the existing HTML renderer, distinguishing unscored infrastructure records
from pending semantic judgments. Original records/evaluations stay immutable.
"""
import argparse
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from scripts import report_hosted_benchmark as renderer

original_outcome = renderer.outcome
original_aggregate = renderer.aggregate


def outcome(grade):
    if grade['status'] == 'unscored' or grade['termination'] in {'infrastructure_error', 'evaluator_error'}:
        return 'unscored'
    return original_outcome(grade)


def aggregate(rows):
    value = original_aggregate(rows)
    counts = {}
    for row in rows:
        task = row['record']['task_snapshot']
        family = task.get('domain_context', {}).get('pilot_family')
        key = family + '-' + task['language']['output'] if family else row['group']
        counts.setdefault(key, Counter())[outcome(row['grade'])] += 1
    value['groups'] = {key: {state: counter[state] for state in ('pass', 'fail', 'pending', 'unscored')}
                       for key, counter in sorted(counts.items())}
    value['classification'] = 'Status-aware display; no source grade or record changed'
    value['scope'] = 'Retained preflight evidence, not final-release API certification'
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    renderer.outcome = outcome
    renderer.aggregate = aggregate
    print(renderer.render(renderer.collect(args.run.resolve()), args.output.resolve()))


if __name__ == '__main__': main()
