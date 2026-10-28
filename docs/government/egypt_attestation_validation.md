# Egyptian attestation development validation

Recorded 26 October 2026, Asia/Beirut. See [structured results](egypt_attestation_validation.json) for timestamps, exact paths and source digest. This validates an executable development draft, not government correctness, human approval or model performance.

| Check | Result |
| --- | --- |
| Repository construction validation | Passed |
| Full unit suite | 423 passed |
| Egyptian authored offline cases | 12 cases × 2 tool-language conditions = 24 passed |
| Existing ten-scenario regression exporter | 77 cases passed |
| Existing Lebanese Task1 regression exporter | 11 cases × 2 conditions = 22 passed |
| Retained Egyptian source | Original 112,802 bytes and SHA-256 verified; 23 normalized table/text components across 7 passages checked |
| Historical Task1 inputs | All54 original hashes reproduced; original input verifier passed for both recorded API episodes |
| New model API calls / human run grades | 0 / 0 |

The [Egypt run artifacts](../../runs/attestation-software-20261026T145819.043297Z/summary.json) include exact input snapshots, public initial input, full traces, saved guide revisions and pending evaluation. All input hashes were unchanged during execution and match the completed task files. A [saved initial guide](../../runs/attestation-software-20261026T145819.043297Z/ar/reference/guide_revision_1.md) and [saved revised guide](../../runs/attestation-software-20261026T145819.043297Z/ar/reference/guide_revision_2.md) are actual outputs of authored local tool calls, not model answers. These original run artifacts are now included in the [Git-tracked review archive](review_archive.md). New generated run directories remain ignored until deliberately archived; `python3 scripts/run_attestation_software.py` creates a new software run rather than replacing this evidence.

Negative cases cover an initially paper-only answer, an unchanged electronic final answer, an incorrect preserved birth route, omission of the revised save, unobserved citations, reading evidence too late, changing then restoring protected text, tampered history and forged source observations. A failed-first-save retry confirms that the follow-up is delivered after the first successful commit. An optional reread confirms no fixed tool sequence is required. Deliberate semantic labels test evaluator aggregation; they do not demonstrate automatic recognition of factual errors. Without those labels, semantic decisions and overall success remain pending.

An early retained software attempt found inconsistent fixture labels: fidelity 0 was paired with truthfulness=true. The fixture was fixed to respect the existing shared evaluator guard; no evaluator rule was weakened. The passing run above is the completed validation result.

Two shared files necessarily changed: the scenario registry registers the new task, and the runtime gains an opt-in successful-commit event gate. Legacy events retain their default behavior. Of the historical pilot's 54 input files, 52 match the current checkout and all 54 match commit `3e8b1136f22b2469cd2487981e8aa179545c8ffb`. The historical Task1 task, sources, answers and input snapshots were not edited. Its existing hash guard correctly requires the original checkout to grade old runs; both retained language-condition manifests were verified from that version.

The remaining gates are independent source/Arabic interpretation review, bilingual interface review, rights review, task admission, and actual model experimentation with a compatible adapter and human grading entry point. A second software-agent review found no remaining blocking issue; it does not substitute for those human gates. See [task explanation](egypt_attestation_task.md) and [evaluation protocol](../../domains/government/scenarios/eg_document_attestation/evaluation_protocol.md).
