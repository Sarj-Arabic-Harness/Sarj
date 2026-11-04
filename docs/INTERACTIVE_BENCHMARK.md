> Preserved original 500-case interaction revision. All 500 underlying identities now have active workflow versions, including 200 new education workspaces; see [the current guide](AGENT_BENCHMARK.md).

# Preserved interactive Arabic revision

[The archived interaction registry](../configs/archive/interactive500/benchmark.current.json) selects **500 Arabic interactive cases**, 100 per family. ES2/ET6 use conversation mode; HC1–HC3 combine user interaction with persistent EHR tool state. The old one-response source tasks remain available through their explicit original configs; they are outside the active selection.

The agent must obtain missing information from the actual user dialogue and use it. Clinical tools enforce disclosure and patient verification before access; BP writing also requires a source-matching confirmation. User state and database state reset for every trial. Evaluation adds fact-delivery and authorization checks to all original outcome/grading criteria. There is no turn-count reward or forced wording in live hybrid mode; combined questions and different valid information-gathering orders are supported. The 100 HC3 positive controls exercise separate patient, measurement and consent exchanges.

The [pack design](../packs/interactive500/README.md) specifies each family, source transformations, policy changes and boundaries. This is a source-backed development adaptation. It does not establish realistic learner behavior, learning gains or calibrated simulator semantics. All new dialogue and domain review stays pending. Existing source translations and human notes are preserved; their reviews do not approve the new interaction wrappers.

## Run

```sh
uv sync --locked
uv run python scripts/build_interactive500.py build
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-positive
uv run python scripts/sarj.py run --control negative --output runs/my-negative
uv run python scripts/inspect_arabic_benchmark.py
```

For model evaluation configure credentials outside repository files and set `SARJ_MODEL` and `SARJ_USER_MODEL` separately. The latter is the meaning interpreter, not the evaluated agent. Both roles use hosted APIs; no local model is launched. The bounded hosted runner explicitly sets both roles to its pinned cheap API profile and accounts for both under one budget:

```sh
uv run python scripts/run_hosted_benchmark.py --smoke --api-key-stdin \
  --output runs/my-interactive-smoke --max-usd 1
```

Without a configured credential, software/engineering controls are runnable but no hosted-model result is claimed. The smoke selects one new case from each family, five Arabic versions total. A full run selects 500. Semantic dialogue, education and source/translation validity remain pending human review after execution.

## Inspect and verify

[All active Arabic cases](../runs/interactive-500-20261104/inspection/INDEX.html) contain the actual initial text, available tools, private user facts clearly separated from public input, source adaptation notes and grading criteria. Owner inspection includes private material and must not be sent to the evaluated model. Saved positive control dialogues are engineering traces, not model outputs.

```sh
uv run python -m unittest discover -s tests -q
uv run python scripts/build_interactive500.py verify
uv run python scripts/audit_interactive500.py --output runs/my-interaction-audit.json
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-interactive-500/intake.json \
  --output runs/my-interaction-verification
```

The shared intake workflow validates original task selection and source hashes, opens real sessions for inspection, executes positive/negative controls through the shared runner, and verifies expected failure reasons. Human approvals stay pending. Preserve source-reference and native registrations separately from the current 500 cases. Karnib's native implementation and branches are untouched.
