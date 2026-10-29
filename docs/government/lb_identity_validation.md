# Lebanese identity-replacement runtime validation

> Historical result: this report applies to the original selected-passage Task 4 contract. The [current runtime](../../domains/government/scenarios/lb_identity_replacement/README.md) uses complete documents and page/line citations. Its source and tool changes are not retrospectively applied to this run, its outputs or its recorded scores.

**All 562 regression tests and all 40 offline case/condition checks passed before model inference.** The latter exercise the 20 specified controls in Arabic and English. Input hashes stayed unchanged during the retained software run, and matched tool observations were identical across languages. See the [structured report](lb_identity_validation.json), [complete controls](../../runs/lb-identity-software-20261028T205812.531413Z/summary.json), [frozen software inputs](../../runs/lb-identity-software-20261028T205812.531413Z/inputs/) and [test output](../../runs/lb-identity-software-20261028T205812.531413Z/regression_tests.txt).

The runtime copies actual unchanged PDF bytes into isolated workspaces, saves immutable checklist/manifest revisions, and exports existing files before evaluation. Tests cover idempotent imports, wrong form selection that is structurally valid, missing references, corrected private drafts, unobserved citations, forged receipts, actual file corruption, source corruption and strict grading bindings. Alternative HTML evidence routes are accepted. The whole suite also exercises the existing tasks after the minimal shared handler-factory/API integration.

Independent AI code review caught two defects before inference: receipt matching accepted a valid path as a prefix of a nonexistent `.bak` path, and history validation allowed the initial state snapshot to be removed. Both were fixed and independently retested. Natural Arabic revision wording and Markdown links remain accepted; exact reference-answer sentences are not required.

These are software checks. Known semantic failure labels in authored fixtures test evaluator aggregation; they do not validate an automatic semantic judge or supply human scores. Original government resources were not generated or changed. Human source/PDF, Arabic, tool equivalence, task solvability and semantic/Quality review remain pending. No live model calls were made during validation.

Reproduce from the frozen implementation checkout:

```bash
python3 -m unittest discover -s tests -q
python3 scripts/validate.py
python3 domains/government/scenarios/lb_identity_replacement/verify_sources.py
python3 scripts/run_lb_identity_software.py --output NEW_SOFTWARE_DIRECTORY
```

The [API protocol](lb_identity_api.md) fixes the next paired experiment. Full API records and actual packet files will be retained separately from this software run. A model failure alone does not justify altering these criteria or rerunning for a pass.
