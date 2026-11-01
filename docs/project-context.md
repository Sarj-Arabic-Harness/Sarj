# Sarj project context

Updated 25 October 2026. Repository: `Sarj-Arabic-Harness/Sarj`, branch
`full-agentic-loop-structure`.

Sarj evaluates the Arabic agentic loop: understand, clarify, call tools, inspect
results, adapt, obtain scoped consent and finish. Its two tracks are grounded
inquiry and transactional action. Results separate Utility, Quality, Efficiency,
Safety and matched-run Robustness.

## Current task set

There are ten executable `dev` tasks: five Islamic services and five commercial
customer support. Education, healthcare and government/law remain specification
scaffolds. The expansion target is **100 base tasks per implemented domain,
200 total**, leaving 95 per domain. Dialect variants share a base scenario.

The project owner approved content and Arabic phrasing packets in chat; the
scope and versions are in [task_reviews.json](task_reviews.json). Those approvals
do not establish independent review, run success or calibrated semantic grading.

## Final implementation and evidence

The retained model-run packages are:

- [Qwen3-8B](../experiments/packages/sarj-staged-full-loop-v1/): local vLLM,
  16,384-token served context, thinking disabled.
- [ALLaM-7B](../experiments/packages/sarj-staged-allam-full-loop-v1/): the same
  combined interaction loop, local vLLM, native 4,096-token context.
- [OpenAI API v2](../experiments/packages/sarj-openai-api-v2/): `gpt-6-luna` and
  `gpt-6.1-sol` through the phase-aware Responses API adapter.

All three preserve identical 111-file benchmark snapshots: requests, public
policies/contracts, databases, tool handlers, private facts, consent rules,
events, limits and evaluator. Package manifests record exact file hashes. The
canonical repository baseline matches the frozen benchmark sources, including
the tested interpreter response-reader hook used for recording. Older prototype
presentation and repeated-disclosure changes are not the final run condition.

Local models generate the common JSON action envelope under a generic grammar.
The API adapter uses JSON mode and selects the unique executable final-phase
action; commentary is preserved but never executed as an action. These serving
details differ and must remain visible in comparisons. No runner silently
repairs JSON, replaces arguments, truncates history or retries a request.

[Colab instructions](../experiments/colab/README.md) reproduce setup, execution
and export. [Final pilot evidence](../runs/pilot_2026_10_25/README.md) preserves
**40 task attempts: four models × ten MSA tasks**, including failures and capacity
stops. Records include exact model requests/responses, parsed actions, tool
observations, delivered user replies and state changes. Interpreter usage and
recording remain separate from evaluated-agent usage. All service tools act on
local simulated state.

The [PDF reports](reports/) summarize the results and show the complete
`COM-TA-003-ar` interaction. The audits are assistant-led assessments. Canonical
semantic/Quality checks remain pending where review has not been supplied; no
independent human approval is invented. Passing software tests or reaching a
final answer does not establish task success.

## Remaining work

- Resolve the registration interpreter's literal quantity requirement, which
  can reject singular wording even when the intended request is clear.
- Clarify the cancellation policy/controller contract around its separate
  second consent receipt. Current affected failures are not clean model-only
  evidence.
- Keep ALLaM context/output capacity stops separate from behavioral task
  failures. Initial prompt fit does not guarantee that the full history fits.
- Validate fixes with positive, alternative and deliberately invalid paths,
  then freeze a new condition before rerunning models.
- Complete independent task/source review and semantic/Quality grading.
  Matched full-task dialect trials are still required for Robustness.
- Expand in reviewed batches of ten after the runner and checks are settled.

Original outputs remain unchanged. Future fixes must not retroactively relabel
the preserved runs as having used the revised implementation. Source reuse
clearance, split design and release preparation remain separate work.

## Curation progress — 1 November 2026

The pilot and retained packages above remain the 25 October baseline. There are
now 200 authored base tasks (100/domain), all with recorded owner content approval.
B02 through B20 each have ten reviewed cards with versioned approval evidence. B05-B20 use `split: unassigned` until
protocol freeze and scenario-family qualification. Source/family overlap is
recorded explicitly; no untouched or protected evaluation claim is made.
Only B01's ten tasks are active. Integration, software validation and dialect
variants for B02-B20 remain pending. The remaining target is 0 base tasks. See
[curation](../curation/README.md) and [the plan](curation_plan.json).
