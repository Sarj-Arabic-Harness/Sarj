# Evaluation protocol

1. Verify frozen source, task, tool and evaluator hashes. Replay actual calls and inspect exported bytes; never recreate missing outputs.
2. Run only the declared automatic checks: `observed_evidence_integrity`, `workspace_integrity`, `citation_references`, `artifact_contract`, `source_file_integrity`, `structured_results`, `final_artifact_bound`. These establish addresses, files and the specified structure/values, not claim entailment or legal completeness.
3. Review every C criterion in [reference.json](reference.json), all rubric checks and the actual output artifacts. Review the completed artifact bundle and any unsupported public claims. The authored reference is one acceptable example, not a wording or citation whitelist.
4. Rate shared Quality: evidence fidelity, essential information and Arabic clarity, each 0–2, and material misinformation. Missing review stays pending.
5. Success requires all required checks and completed review. Infrastructure errors, model failures and construction defects are separate outcomes. Source/rights/bilingual admission reviews remain pending even if a pilot returns normally.

Only the natural Arabic request, minimal Arabic citation instruction, neutral limits, offered tool contracts and observed results are public. Future events, expected values and reference solutions stay private. Models choose references from all complete retained documents. No web, shell, government API, persistent memory or real submission capability is offered. AR/EN conditions change only tool descriptions and ordinary error prose.

Source limitation: Reuses the entire Task 8 circular and full visual transcription, including the recorded unreadable emblem limitation. Different output (receipt/template audit), shared source lineage; not an independent source family or completed application.

[Shared checks](../../shared/workspace_checks.py) · [Grader](../../../../scripts/grade_government_workspace.py) · [Source inventory](source_manifest.json)
