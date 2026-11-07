# Task49: explicit source-unit equivalence correction

The original private CSV checker required 8/41, but the public task also permits 8,000,000,000/41,000,000,000: both express the published billions of dirhams. The English model used the latter. We preserve the original automatic failure and correct only this evaluator assumption.

The checker accepts the same declared currency/count unit conversion on both operands. It does not accept mixed units, arbitrary proportional replacements, wrong percentages or changed source values. Billion/million/thousand/individual-unit forms are covered. Human reviewers still verify stated units, source precision and meaning.

[regrade.py](regrade.py) first verifies each original frozen snapshot and actual artifacts, then changes exactly two files in a temporary copy. [Retained checker](workspace_checks.corrected.py) and [private specification](expected_results.corrected.json) make the correction reproducible. Both Arabic and English episodes are re-evaluated; no API rerun and no model edits. Other checks must remain identical.

[Report](report.json) · [Arabic corrected evaluation](ar.evaluation.pending.json) · [English corrected evaluation](en.evaluation.pending.json). Original reviews remain blank. Use this separate evaluation together with the original run and its source files; never replace its retained evaluation.
