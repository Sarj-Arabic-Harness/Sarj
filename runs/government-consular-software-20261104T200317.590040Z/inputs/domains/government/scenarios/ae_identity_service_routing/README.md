# UAE identity-service comparison

Task 3, `GOV-GI-AE-001-ar`, is an executable development draft. It is not yet human-approved or admitted to the benchmark. The [design specification](../../../../docs/government/uae_identity_routing/README.md) records the source selection and methodological decisions made before implementation.

The Arabic request asks for a comparison of identity renewal and lost/damaged replacement for non-GCC residents, including validity, urgent service, starting channels and the Abu Dhabi/Dubai renewal-residence relationship. Those dimensions require applying different service, applicant-category and emirate conditions. No person, application or government transaction is invented.

Three local read-only tools expose the complete text of three actual retained official HTML documents: `list_documents`, `search_documents` and `read_document`. The model chooses search terms, page/line ranges and citations such as `[AE-SRC-ICP-ID-RENEWAL#p1:L149-L156]`. All 866 generated lines are available, including navigation, other procedures, fees and all applicant categories. The private reference is never a citation whitelist.

The [complete corpus](full_sources.json), [readable complete text](documents/complete_text.md) and [reproducible extractor](full_corpus.py) bind the unchanged original bytes. Generic extraction preserves every dropdown option and every original class-scoped boundary that matches a dropdown value. This keeps source category scope without selected passages or hand-authored category hints. Missing or changed evidence is an infrastructure failure; there is no synthesized fallback.

The model may read any sufficient evidence in any order. Portal plus renewal can suffice because the renewal page retains a real related replacement card. Three reads, a particular sequence, exact wording, a table or additional questions are not required. The task elicits tool selection and retrieval grounding; it does not claim planning, clarification, correction, recovery or persistent memory. Its immutable database is only the three document identifiers.

The initial API input is the natural Arabic request, a short Arabic evidence/citation instruction, neutral Arabic execution limits and the selected tool interfaces. There is no answer-bearing context or reference solution. AR/EN conditions translate tool documentation and ordinary errors while keeping identifiers, schemas, complete source text, user wording and evaluation fixed. Structural equivalence is tested; independent linguistic review remains pending.

See the [evaluation protocol](evaluation_protocol.md), [private criteria](reference.json), [private example](reference_answer.md), [evidence provenance](evidence/README.md) and [API protocol](../../../../docs/government/uae_identity_api.md). Reference answers and authored negative controls are software/evaluator material, never official documents or real model results.

From the repository root:

```bash
python3 -m domains.government.scenarios.ae_identity_service_routing.build_full_corpus --check
python3 scripts/run_uae_identity_software.py
python3 -m unittest tests.test_uae_identity_tools tests.test_uae_identity_checks tests.test_uae_identity_model tests.test_uae_identity_grading
```

The software pilot makes no API calls. Actual pilot evidence and formal human review are separate. Source/currentness, interpretation, Arabic, rights, task solvability, interface equivalence and semantic/Quality run review remain pending for the approximately ten-task review batch.

The earlier [API pair](../../../../docs/government/uae_identity_live_pilot_01.md) is preserved as historical evidence for its selected-passage contract. It does not test this migrated runtime. Internal task revision `2.0` and condition `uae-identity-complete-documents-v2` distinguish the changed experiment; the task remains Task 3. The [new complete-document API pair](../../../../docs/government/uae_identity_live_pilot_02.md) completed both episodes normally with all deterministic checks passed. Full outputs and original review templates are retained; human semantic/Quality review remains pending.
