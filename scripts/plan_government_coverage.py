#!/usr/bin/env python3
"""Check source-gated government planning counts and render progress; never grade agents."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / 'docs/government/expansion_plan.json'
DOCUMENT = ROOT / 'docs/government/expansion_plan.md'
MANIFEST = ROOT / 'domains/government/scenarios/manifest.json'


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_file(path):
    candidate = (ROOT / path).resolve()
    require(not Path(path).is_absolute() and candidate.is_relative_to(ROOT) and candidate.is_file(),
            'Missing or invalid repository reference: ' + path)
    return candidate


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                     '| ' + ' | '.join(['---'] * len(headers)) + ' |',
                     *['| ' + ' | '.join(map(str, row)) + ' |' for row in rows]])


def unique(items, key, label):
    indexed = {row[key]: row for row in items}
    require(len(indexed) == len(items), 'Duplicate ' + label)
    return indexed


def integer(n, minimum=0):
    return type(n) is int and n >= minimum


def render(plan, manifest, audit):
    total = plan['target_base_tasks']
    require(integer(total, 1), 'Invalid base-task target')
    countries = unique(plan['countries'], 'country_id', 'country')
    outputs = unique(plan['deliverables'], 'id', 'deliverable')
    entries = unique(manifest['tasks'], 'task_id', 'registered task')
    classifications = unique(audit['seed_deliverables'], 'task_id', 'seed classification')
    seeds = plan['seed_task_ids']
    require(len(set(seeds)) == len(seeds) and set(seeds) <= entries.keys(), 'Missing/duplicate seed task')
    require(set(classifications) == set(seeds), 'Seed audit does not match the plan')
    require(set(plan['baseline_task_ids']) <= set(seeds), 'Baseline missing from seeds')
    require(plan['complex_core_target'] + len(set(plan['baseline_task_ids'])) == total, 'Baseline/core mismatch')
    require(all(integer(o[k]) for o in outputs.values() for k in ('preferred_count', 'lower_target', 'upper_target')),
            'Invalid deliverable count')
    require(all(o['lower_target'] <= o['preferred_count'] <= o['upper_target'] for o in outputs.values()),
            'Preferred deliverable count outside band')
    require(sum(o['preferred_count'] for o in outputs.values()) == total, 'Preferred outputs do not sum to target')
    require(sum(o['lower_target'] for o in outputs.values()) <= total <= sum(o['upper_target'] for o in outputs.values()),
            'Output bands cannot accommodate target')
    cp = plan['country_policy']
    floor, ceiling = cp['qualified_target_floor_per_country'], cp['concentration_ceiling_per_country']
    require(integer(floor) and integer(ceiling) and floor <= ceiling, 'Invalid country envelope')
    require(len(countries) * floor + cp['flexible_slots'] == total, 'Country floor/flexible total mismatch')
    require(len(countries) * ceiling >= total and integer(cp['flexible_slots']), 'Infeasible country envelope')
    require(cp['floor_is_conditional_on_eligibility'] is True, 'Country floor must remain source conditional')
    if plan.get('split_status') == 'deferred_by_user':
        require(plan['split_targets'] is None, 'Deferred allocation must not retain active split targets')
    else:
        require(all(integer(v) for v in plan['split_targets'].values()) and sum(plan['split_targets'].values()) == total,
                'Split totals mismatch')
        require(len(seeds) <= plan['split_targets']['development'], 'Seeds exceed development allocation')
    policy = plan['source_outcome_policy']
    require(policy['sufficient_substantive_outcome_minimum'] + policy['primary_insufficiency_or_conflict_outcome_maximum'] == total,
            'Source outcome coverage bounds mismatch')
    caps = unique(plan['capability_targets'], 'id', 'capability')
    require(plan['capability_counts_overlap'] is True, 'Capabilities must be explicitly overlapping')
    for c in caps.values():
        require(integer(c['minimum_tasks']) and c['minimum_tasks'] <= total, 'Invalid capability task target')
        require(integer(c['minimum_countries']) and c['minimum_countries'] <= min(len(countries), c['minimum_tasks']),
                'Invalid capability country target')
    for path in [plan['audit_ref'], *plan['reference_paths']]:
        local_file(path)
    country_counts, output_counts = Counter(), Counter()
    for task_id, entry in entries.items():
        country = entry.get('country_id', task_id.split('-')[2])
        output = entry.get('primary_deliverable', classifications.get(task_id, {}).get('primary_deliverable'))
        require(country in countries, 'Registered task outside sourcing slate: ' + task_id)
        require(output in outputs, 'Registered task needs a valid deliverable classification: ' + task_id)
        country_counts[country] += 1
        output_counts[output] += 1
        if task_id in classifications:
            observed = classifications[task_id]
            require(observed['country_id'] == country and observed['number'] == entry['number'], 'Seed audit identity mismatch')
            require(observed['legacy_archetype'] == entry['family_id'], 'Seed audit family mismatch')
            require(observed['primary_deliverable'] == output, 'Seed deliverable reclassification needs an explicit audit update')
            for evidence in observed['evidence']:
                actual = hashlib.sha256(local_file(evidence['path']).read_bytes()).hexdigest()
                require(actual == evidence['sha256'], 'Seed evidence changed; update classification audit: ' + evidence['path'])
    seed_counts = dict(Counter(row['primary_deliverable'] for row in classifications.values()))
    require(all(audit['seed_counts'].get(k, 0) == seed_counts.get(k, 0) for k in set(audit['seed_counts']) | set(seed_counts)),
            'Seed deliverable totals mismatch')
    require(len(entries) <= total and all(n <= ceiling for n in country_counts.values()), 'Registered coverage exceeds plan')
    require(all(output_counts[k] <= o['upper_target'] for k, o in outputs.items()), 'Registered output coverage exceeds band')
    slots = unique(plan['next_research_slots'], 'id', 'research slot')
    require(len(slots) == 10, 'Next research wave must contain ten slots')
    for s in slots.values():
        require(s['country_id'] in countries and s['primary_deliverable'] in outputs, 'Unknown research country/deliverable')
        require(s['selection_status'] == 'research_priority_not_an_executable_task', 'Research slot cannot claim admission')
    source_labels = {
        'new_official_access_blocked_by_cloud_policy': 'Access blocked; procedure audit pending',
        'official_sources_retrieved_candidate_review_pending': 'Official content retrieved; task qualification and review pending',
        'retained_official_sources_existing_development_tasks_review_pending': 'Retained sources; new selection and human review pending',
    }
    require(all(c['source_status'] in source_labels for c in countries.values()), 'Unknown source-readiness status')
    country_rows = [[c['name'], country_counts[c['country_id']], floor, ceiling,
                     source_labels[c['source_status']]] for c in countries.values()]
    output_rows = [[o['id'] + ': ' + o['name'], o['preferred_count'], f"{o['lower_target']}–{o['upper_target']}", output_counts[o['id']]] for o in outputs.values()]
    output_rows.append(['**Total preferred / registered**', total, 'Bands are selection goals', len(entries)])
    return {
        'countries': table(['Country', 'Registered packages', 'Conditional floor', 'Concentration ceiling', 'Source status'], country_rows),
        'outputs': table(['Primary deliverable', 'Preferred count', 'Selection band', 'Registered'], output_rows),
        'capabilities': table(['Capability', 'Minimum task goal', 'Minimum country goal', 'Required evidence'],
                              [[c['id'], c['minimum_tasks'], c['minimum_countries'], c['meaning']] for c in caps.values()]),
        'slots': table(['Research slot', 'Country / output', 'Resources needed', 'Selection gate'],
                       [[s['id'], s['country_id'] + ' / ' + s['primary_deliverable'], s['needed'], s['gate']] for s in slots.values()]),
        'stages': table(['Stage', 'Work', 'Exit evidence'], [[s['id'], s['name'], s['exit']] for s in plan['stages']])
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    try:
        plan = read(PLAN)
        blocks = render(plan, read(MANIFEST), read(local_file(plan['audit_ref'])))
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
        print(f"PASS: {plan['target_base_tasks']} task target, {len(plan['countries'])}-country selection policy, deliverables, source-bound seed audit and generated tables. No source approval or model evaluation.")
    except (OSError, KeyError, ValueError, IndexError, TypeError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')


if __name__ == '__main__':
    main()
