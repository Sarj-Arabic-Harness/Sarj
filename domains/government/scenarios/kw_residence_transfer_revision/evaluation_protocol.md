# Evaluation protocol

1. Verify frozen source, task, tool and evaluator hashes. Replay actual calls and inspect exported bytes; never recreate missing outputs.
2. Run only the declared automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `stage_changes`, `source_file_integrity`, `structured_results`, `final_artifact_bound`. These establish addresses, files and the specified structure/values, not claim entailment or legal completeness.
3. Review every C criterion in [reference.json](reference.json), all rubric checks and the actual output artifacts. Review both the first and final bundles and the delivered change. The authored reference is one acceptable example, not a wording or citation whitelist.
4. Rate shared Quality: evidence fidelity, essential information and Arabic clarity, each 0–2, and material misinformation. Missing review stays pending.
5. Success requires all required checks and completed review. Infrastructure errors, model failures and construction defects are separate outcomes. Source/rights/bilingual admission reviews remain pending even if a pilot returns normally.

The public output contract requires JSON integers for `from_article` and `to_article`, and nulls for the six named unknown applicant fields. `structured_results` checks those values in both the first saved bundle (17→18) and the final bundle after the user's correction (18→17). A correct final file cannot conceal a wrong initial direction or fabricated initial applicant data. The full requirements, role distinctions and explanation of changes are reviewed against C1–C4; matching numeric fields alone does not establish substantive correctness.

The public citation instruction applies to the final response and saved text files. Canonical markers use `[DOCUMENT_ID#pPAGE:LSTART-LEND]`, including `[DOCUMENT_ID#pPAGE:LSTART-LSTART]` for a single line. Citation checks require valid, actually observed addresses and citations in each saved `readiness.md`. They do not impose the reference answer's chosen ranges. Reviewers must separately assess whether each material claim, including structured requirements, is supported and complete. An address check is not an entailment check.

Construction validation uses authored, zero-API controls in both tool languages and deliberate counterexamples: a wrong initial/final direction, a textual article label, invented initial applicant data, missing first/final citations, alternative observed citation ranges and modified exported PDF bytes. These establish evaluator behavior, not model performance or human approval. Fresh live episodes are selected prospectively; all outcomes, including failures, are retained. Earlier pilots retain their original prompt and evaluator snapshots and must not be rescored under the clarified contract.

Only the natural Arabic request, minimal Arabic citation instruction, neutral limits, offered tool contracts and observed results are public. Future events, expected values and reference solutions stay private. Models choose references from all complete retained documents. No web, shell, government API, persistent memory or real submission capability is offered. AR/EN conditions change only tool descriptions and ordinary error prose.

Source limitation: Undated Kuwait cards are source-scoped preparation evidence, not verified current law. Shares the common residence PDF lineage with Task 25; distinct procedures, correlated sources.

[Shared checks](../../shared/workspace_checks.py) · [Grader](../../../../scripts/grade_government_workspace.py) · [Source inventory](source_manifest.json)
