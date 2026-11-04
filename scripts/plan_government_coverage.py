#!/usr/bin/env python3
"""Validate/render government construction targets; no task execution or grading."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / 'docs/government/expansion_plan.json'
DOCUMENT = ROOT / 'docs/government/expansion_plan.md'
MANIFEST = ROOT / 'domains/government/scenarios/manifest.json'
LABELS = ['Inquiry', 'Correction', 'Packet', 'Cross-authority', 'Calculation', 'Recovery']


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                     '| ' + ' | '.join(['---'] * len(headers)) + ' |',
                     *['| ' + ' | '.join(map(str, row)) + ' |' for row in rows]])


def render(plan, manifest, shortlist):
    """Reject inconsistent counts/slots before generating any documentation."""
    total = plan['target_base_tasks']
    families = plan['archetype_order']
    allocations = plan['country_allocations']
    countries = {r['country_id']: r for r in allocations}
    require(type(total) is int and total > 0, 'Invalid total')
    require(len(countries) == len(allocations), 'Duplicate country')
    require(len(families) == 6 and len(set(families)) == 6, 'Expected six unique archetypes')
    require(set(families) == set(plan['archetype_targets']), 'Archetype target mismatch')
    column_totals = Counter()
    targets = {}
    for row in allocations:
        require(set(row['by_archetype']) == set(families), 'Country/archetype mismatch')
        require(all(type(n) is int and n >= 0 for n in row['by_archetype'].values()), 'Invalid cell count')
        require(sum(row['by_archetype'].values()) == row['target'], 'Country total mismatch')
        column_totals.update(row['by_archetype'])
        targets.update({(row['country_id'], f): n for f, n in row['by_archetype'].items()})
    require(dict(column_totals) == plan['archetype_targets'], 'Family column totals mismatch')
    require(sum(column_totals.values()) == total, 'Allocation does not sum to target')
    for field in ('service_area_targets', 'split_targets'):
        require(all(type(n) is int and n >= 0 for n in plan[field].values()), 'Invalid ' + field)
        require(sum(plan[field].values()) == total, field + ' does not sum to target')
    require(sum(w['base_tasks'] for w in plan['construction_waves']) == total, 'Wave total mismatch')
    require(plan['complex_core_target'] + len(plan['baseline_task_ids']) == total, 'Baseline/core mismatch')
    require(plan['sufficient_source_outcome_minimum'] + plan['primary_insufficiency_or_conflict_outcome_maximum'] == total,
            'Outcome coverage bounds mismatch')
    capabilities = plan['capability_targets']
    require(len({c['id'] for c in capabilities}) == len(capabilities), 'Duplicate capability target')
    require(all(type(c['minimum_tasks']) is int and 0 <= c['minimum_tasks'] <= total for c in capabilities),
            'Invalid capability target')
    require(plan['capability_counts_overlap'] is True, 'Capability counts must be explicitly overlapping')
    entries = manifest['tasks']
    task_ids = {e['task_id'] for e in entries}
    require(len(task_ids) == len(entries), 'Duplicate registered task')
    seeds = plan['seed_task_ids']
    require(len(set(seeds)) == len(seeds) and set(seeds) <= task_ids, 'Missing/duplicate seed task')
    require(set(plan['baseline_task_ids']) <= set(seeds), 'Baseline absent from seeds')
    require(plan['construction_waves'][0]['base_tasks'] == len(seeds), 'Seed wave mismatch')
    current = Counter()
    for e in entries:
        country = e['task_id'].split('-')[2]
        key = (country, e['family_id'])
        require(key in targets, 'Task outside planned country/family: ' + e['task_id'])
        current[key] += 1
    require(all(current[k] <= targets[k] for k in current), 'Registered count exceeds a target; revise plan explicitly')
    require(len(entries) <= total, 'Registered task count exceeds total')
    for path in plan['reference_paths']:
        require((ROOT / path).is_file(), 'Missing plan reference: ' + path)
    candidates = {c['candidate_id']: c for c in shortlist['candidates']}
    slots = plan['next_batch_slots']
    require(len(slots) == plan['construction_waves'][1]['base_tasks'], 'Next wave/slot count mismatch')
    require(len({s['slot_id'] for s in slots}) == len(slots), 'Duplicate research slot')
    slot_counts = Counter()
    seed_counts = Counter((e['task_id'].split('-')[2], e['family_id']) for e in entries if e['task_id'] in seeds)
    for slot in slots:
        key = (slot['country_id'], slot['archetype_id'])
        require(key in targets, 'Unknown slot country/archetype')
        slot_counts[key] += 1
        require(slot['service_area'] in plan['service_area_targets'], 'Unknown service area')
        require(set(slot['additional_capabilities']) <= {c['id'] for c in capabilities}, 'Unknown capability')
        candidate_id = slot['candidate_id']
        if candidate_id:
            require(candidate_id in candidates, 'Missing reserve candidate: ' + candidate_id)
            require(candidates[candidate_id]['country_id'] == slot['country_id'], 'Reserve country mismatch')
        require(slot['status'] == 'research_target_not_selected_task', 'Research slots must not claim task admission')
    require(all(seed_counts[k] + n <= targets[k] for k, n in slot_counts.items()), 'Research wave exceeds allocation')
    country_current = Counter()
    family_current = Counter()
    for (country, family), count in current.items():
        country_current[country] += count
        family_current[family] += count
    rows = [[r['name'], *[r['by_archetype'][f] for f in families], r['target'], country_current[r['country_id']],
             r['target'] - country_current[r['country_id']]] for r in allocations]
    rows.append(['**Total**', *[column_totals[f] for f in families], total, len(entries), total - len(entries)])
    allocation = table(['Country', *LABELS, 'Target', 'Registered', 'Remaining'], rows)
    allocation += '\n\nRegistered means executable development packages, **not admitted or human-approved tasks**. Remaining counts assume each registered task survives distinctness/content review.\n\n'
    allocation += table(['Archetype', 'Target', 'Registered', 'Remaining'],
                        [[f, column_totals[f], family_current[f], column_totals[f] - family_current[f]] for f in families])
    return {
        'allocation': allocation,
        'services': table(['Primary service area', 'Target'], [[k.replace('_', ' '), v] for k, v in plan['service_area_targets'].items()]),
        'capabilities': table(['Capability', 'Minimum target', 'Counting rule'],
                              [[c['id'], c['minimum_tasks'], c['scope']] for c in capabilities]),
        'slots': table(['Research slot', 'Country / family', 'Service area', 'Existing reserve', 'Evidence/design needed'],
                       [[s['slot_id'], s['country_id'] + ' / ' + s['archetype_id'], s['service_area'].replace('_', ' '),
                         s['candidate_id'] or 'None selected', s['evidence_needed']] for s in slots])
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    try:
        plan = read(PLAN)
        blocks = render(plan, read(MANIFEST), read(ROOT / 'docs/government/candidate_shortlist.json'))
        original = DOCUMENT.read_text(encoding='utf-8')
        updated = original
        for name, content in blocks.items():
            pattern = rf'<!-- {name}:start -->.*?<!-- {name}:end -->'
            require(len(re.findall(pattern, updated, flags=re.S)) == 1, 'Missing/duplicate generated section: ' + name)
            replacement = f'<!-- {name}:start -->\n{content}\n<!-- {name}:end -->'
            updated = re.sub(pattern, lambda _: replacement, updated, flags=re.S)
        if args.write:
            DOCUMENT.write_text(updated, encoding='utf-8')
        else:
            require(updated == original, 'Stale tables: run python scripts/plan_government_coverage.py --write')
        print(f"PASS: {plan['target_base_tasks']} planned base tasks; allocation, research slots and generated tables consistent. No source approval or model evaluation.")
    except (KeyError, ValueError, IndexError, TypeError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')


if __name__ == '__main__':
    main()
