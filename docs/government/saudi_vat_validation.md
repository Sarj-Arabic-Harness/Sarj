# Task 6 software validation

Task 6’s complete-guide runtime passed **667 regression tests** and **52 authored control-condition cases** (26 Arabic, 26 English). Construction checks found zero errors. This report contains no model inference or formal human review.

The implementation is frozen at `84a0ddc59741b6d28ba9ff663964b8960eac087f`. The [retained validation evidence](../../runs/government-sa-runtime-validation-20261103T171949.849536Z/) contains the full test log, corpus verification, exact Decimal arithmetic witness and separate AI integrity inspection. [Machine-readable report](saudi_vat_validation.json).

The unchanged official PDF has 59 pages, represented by 1,765 neutral lines and additional generic renderings of all 10 detected tables. Independent extraction reproduced the retained native/table hashes; all 10 pinned-input corruption probes failed closed. Original source discrepancies remain visible. Full-source, Arabic/transcription and interface-equivalence human reviews remain pending.

The private reference answer has 3044 characters, within the 6,000-character public-message limit. Its conditional calculations were independently verified: 4% economic allocation, 40% taxable allocation, 6,000 SAR economic overhead VAT and 2,400 SAR deductible overhead VAT; printed 2,000/800 remain distinct. This is a source-consistency audit, not a legally corrected return.

Controls test authentic observations, arbitrary observed citation ranges, union/gap/chronology, tampered results, source/state integrity, substantive wrong-answer fixtures and preserved pending semantics. They do not automatically judge Arabic numerical explanations. Correct copying of a source’s printed 800 is insufficient for the requested independent audit.

Software evidence:

- [saudi-vat-software-ar-20261103T171141.674020Z](../../runs/saudi-vat-software-ar-20261103T171141.674020Z/summary.json): 26 controls, unchanged inputs; all 323 snapshot hashes match the frozen commit.
- [saudi-vat-software-en-20261103T171217.916609Z](../../runs/saudi-vat-software-en-20261103T171217.916609Z/summary.json): 26 controls, unchanged inputs; all 323 snapshot hashes match the frozen commit.

The [Task 5 checkpoint](task5_length_checkpoint.md) confirmed its preserved length failures without retrying or relaxing criteria. The [Task 6 API protocol](saudi_vat_api.md) fixes the next paired experiment. Runtime/model success, semantic correctness and benchmark admission remain separate.

## Final criteria freeze before inference

V1 was clarified before any model call: a correct audit need not repeat publication/example dates. If dates are discussed, they must be interpreted correctly. The public request, runtime, source/tool bytes and budgets did not change. All **52 control-condition cases** passed again with unchanged inputs at `a72ef59760533337f4bbb3a783e750e251516752`. The earlier 52 cases remain preserved; these are two validation passes over the same controls, not 104 distinct tests.

- [Final saudi-vat-software-ar-20261103T172033.751707Z](../../runs/saudi-vat-software-ar-20261103T172033.751707Z/summary.json)
- [Final saudi-vat-software-en-20261103T172107.127888Z](../../runs/saudi-vat-software-en-20261103T172107.127888Z/summary.json)
