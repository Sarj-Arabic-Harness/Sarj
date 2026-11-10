# Government 100 development intake

100 underlying tasks, eight countries, two tool-language conditions. The owner
has [confirmed completion of human review](../../../reports/government-integration/human-review.md).
The intake files preserve their verification-time statuses under the shared
development-intake schema. The 200 condition versions are not 200 independent tasks.
Source and API parameter contracts are preserved; this is not a task translation.

- [intake.json](intake.json): provenance, run/control configurations and expected negative checks.
- [cases.json](cases.json): exact underlying identities, conservative related-source groups and condition membership.
- [source_terms.md](source_terms.md): authentic sources, fictional applicant cases, prior model drafts and outstanding review.
- [Operating guide](../../../docs/GOVERNMENT_BENCHMARK.md): setup, local inference, retained sources and review.

Use the existing `benchmark validate`, `benchmark inspect` and `benchmark verify`
commands. Verification executes 400 offline controls and creates a fresh local
receipt. Registration is separate and optional; neither operation activates this
pack as the repository default. Direct model configurations are available now.

The older five-task government intake overlaps this cohort. Preserve historical
receipts without adding their tasks to the count. Native `dev` / `unassigned`
labels remain intact; no held-out split is asserted by public development intake.
