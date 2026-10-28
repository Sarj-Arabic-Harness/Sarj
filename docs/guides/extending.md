# Extending Sarj

## Evaluation packs

- Keep task data, policies, tools, initial state and references in one named pack
  directory. Preserve native source IDs/payloads and document transformations.
- Register trusted Python through `register(registry, root)`. Task JSON cannot
  select arbitrary executable imports.
- Use `EvaluationPack` with handler/simulator/checker bindings. Override
  `open_session` only for a distinct native backend.
- Give alias views a canonical `execution_key`; the selector rejects duplicate
  task versions across aggregate/family views.
- Add a separate configuration, provenance and positive/negative controls before
  admitting source cases to an active population.

## Backends and simulators

Implement `TrialSession` from `runtime/contracts.py`: `advance`, `public_view`,
`step`, `stop`, `record` and `close`. The shared lifecycle invokes the agent;
backends own state, action contracts, budget checks and native evidence. Native
permission/grading behavior requires parity before migration.

Learner cases provide `controlled-learner-v1` profiles and task-owned
`evaluation.learner_contract` goals. The generic controller/grader handles them
without lesson-specific branches in the shared loop. Behavioral and bilingual
validity still require review; engineering fixtures are not benchmark samples.

## Models

Use an Inspect provider/model ID and explicit endpoint where needed. Select JSON
or native actions in the configuration; configure the user interpreter
separately. Test actual responses, call correlation, errors, budgets and usage.
Do not repair model actions or weaken grading to force a pass.

See [the implemented architecture](../RUNTIME_AND_BENCHMARKS.md) and the curated,
tutoring and team plugins for executable integrations.
