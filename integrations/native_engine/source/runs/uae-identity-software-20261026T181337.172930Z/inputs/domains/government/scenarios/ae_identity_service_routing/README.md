# UAE identity-service comparison

`GOV-GI-AE-001-ar` v1.0 is an executable development draft. It is not yet human-approved or admitted to the benchmark. The [design specification](../../../../docs/government/uae_identity_routing/README.md) records the source selection and methodological decisions made before implementation.

The Arabic request asks for a comparison of identity renewal and lost/damaged replacement for non-GCC residents, including validity, urgent service, starting channels and the Abu Dhabi/Dubai renewal-residence relationship. Those dimensions require applying different service, applicant-category and emirate conditions. No person, application or government transaction is invented.

Two local read-only tools expose three actual retained official documents: the UAE government identity guidance and the ICP renewal and replacement pages. The [source verifier](verify_sources.py) checks the original bytes and structural quotations, including the actual applicant-category selectors. The model receives public metadata and passages with their category labels; private extraction paths and evaluation criteria stay private. Missing or changed source evidence is an infrastructure failure, never synthesized text.

The model may read any sufficient evidence in any order. Portal plus renewal can suffice because the renewal page retains a real related replacement card. Three reads, a particular sequence, exact wording, a table or additional questions are not required. The task elicits tool selection and retrieval grounding; it does not claim planning, clarification, correction, recovery or persistent memory. Its immutable database is only the three source identifiers.

The initial API input is the natural Arabic request, a short Arabic evidence/citation instruction, neutral Arabic execution limits and the selected tool interfaces. There is no answer-bearing context or reference solution. AR/EN conditions translate tool documentation and ordinary errors while keeping identifiers, schemas, source passages, user wording and evaluation fixed. Structural equivalence is tested; independent linguistic review remains pending.

See the [evaluation protocol](evaluation_protocol.md), [private criteria](reference.json), [private example](reference_answer.md), [evidence provenance](evidence/README.md) and [API protocol](../../../../docs/government/uae_identity_api.md). Reference answers and authored negative controls are software/evaluator material, never official documents or real model results.

From the repository root:

```bash
python3 domains/government/scenarios/ae_identity_service_routing/verify_sources.py
python3 scripts/run_uae_identity_software.py
python3 -m unittest tests.test_uae_identity_tools tests.test_uae_identity_checks tests.test_uae_identity_model tests.test_uae_identity_grading
```

The software pilot makes no API calls. Actual pilot evidence and formal human review are separate. Source/currentness, interpretation, Arabic, rights, task solvability, interface equivalence and semantic/Quality run review remain pending for the approximately ten-task review batch.
