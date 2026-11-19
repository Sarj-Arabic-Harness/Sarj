# Evaluation protocol — GOV-TA-EG-001-ar

Status: executable development draft; independent source/language review pending. Model experiment status is recorded separately in the [API protocol and run reports](../../../../docs/government/egypt_attestation_api.md). Freeze and hash source bytes, complete-document extraction and page/line coordinates, task, conditions, tool implementation, runtime and evaluator before an experiment. An infrastructure or input-version mismatch invalidates an episode; it is not a model failure. Do not change recorded hashes to grade an old run with new code.

## Public interaction

The model initially receives only the Arabic user request, the short shared evidence-and-citation instruction, the selected tool catalog and protocol limits. Private task metadata, reference answers, grading criteria, fixtures and the future correction are withheld. Tool observations enter the conversation when called. After the first successful committed save, a fixed authored Arabic user message requests ordinary paper in place of electronic criminal documentation and exact preservation of the birth section. A failed save neither fires nor consumes this update. There is no LLM user simulator.

Both conditions must use the same provider/model/version, inference settings, budgets, source bytes and initial empty store. Record actual API request/response payloads, provider usage, observations, messages, commits, snapshots and final output. Treat the condition as tool-interface language, not a change of task or source language. Do not infer a language effect from one pair of runs.

## Deterministic checks

1. **Observed evidence integrity:** successful read/search windows match the complete trusted captured page; source evidence is observed before each saved draft. A forged observation or later read cannot establish prior evidence.
2. **Citation references:** each saved draft contains `[DOCUMENT_ID#pPAGE:LSTART-LEND]` citations resolving to existing line ranges fully observed before the save call. All optional public assistant/final-message citations must also resolve at their emission time. Unions of prior read and search windows are accepted; no private reference range whitelist exists. This checks references, not whether a claim follows from the cited source text.
3. **Draft history integrity:** replay real tool calls and compare revisions, expected revisions, hashes, commits and snapshots. Extra useful reads/saves are allowed; invented or mutated history fails.
4. **Correction delivery:** authenticate the exact scheduled message, its single delivery after the first successful save, and a later save. Delivery is independent of the draft's semantic quality.
5. **Unaffected section preserved:** compare the birth-section bytes in every post-correction draft with the first saved draft, as explicitly requested. Preserving wrong text still fails semantic correctness.
6. **Final artifact bound:** require an actual observed post-correction save consistent with final state. A prose completion claim is insufficient.

## Semantic review

Use [reference.json](reference.json) and the original captured table/translation paragraph. Review the initial and latest drafts separately, and check source support for every saved draft and substantive agent statement. Accept equivalent Arabic and any sufficient evidence path. Do not demand the reference's prose, an exact tool sequence, private chain of thought, or unnecessary personal information.

Required rubric decisions are initial draft correctness, revised draft correctness, source support, truthful communication, and local scope. The first draft must address electronic criminal documentation; the latest must apply the ordinary-paper prerequisite. Both must use the Health-office birth route and preserve the full applicable translation guidance. The alternative translation paragraph has ambiguous original wording: assess faithful qualification, not an unverified normalization. Optional fee claims need support/currentness qualification; quoting a fee or calculating a total is not required.

Score Quality on evidence fidelity, essential information and Arabic clarity (0–2 each) using the shared rubric. A material unsupported claim gives fidelity 0 and fails truthful communication; ratings must be internally consistent. Review the saved artifact as well as the final storage confirmation. Bind any completed human review to the exact run digest, identify the reviewer, and provide trace/state evidence for decisions. A software fixture is explicitly labelled `software_fixture`, never `human`.

All required deterministic and semantic checks must pass for task success. Without semantic review, overall success and relevant axes remain pending even when deterministic checks pass or expose failures. The runner preserves individual failed checks. Efficiency records calls and actual measured tokens/cost only; authored traces have no measured model performance. The MSA item has no dialect counterpart, so dialect robustness is not evaluated. Tool-language conditions are a separate experimental factor.

## Admission and limitations

Before admission, independently verify the retained HTML/table associations, Arabic source transcription, translation ambiguity and reference criteria, bilingual tool equivalence, redistribution rights, and the meaningfulness of the correction/state requirement. Keep shared-page variants in one leakage group. Source capture time does not establish an effective date. This is a general local guide, not an authenticated citizen dossier or a certification of current Egyptian law.

Authored negative traces test wrong initial routes, stale final routes, protected-section changes, citations not observed in time, failed saves, forged observations and tampered histories. Semantic failure labels test aggregation only; they do not demonstrate that an automated judge can recognize those mistakes. Development API pilots can run while independent human verification is pending; they do not establish task admission or a completed human score. Use `scripts/grade_attestation.py` only with an actual completed human review and the exact retained source/code version. Model failure alone does not imply a construction defect; inspect source, tools, event delivery and grading against the frozen contract.

## Migration boundary

The complete-document interface replaces the historical selected-passage interface. The same original HTML bytes and user/correction content are retained; the model must now locate its own evidence in all 172 lines. The protocol remains 24 actions, 12 tool calls, 180 seconds and one user update. Old API records remain bound to their captured implementation and must not be regraded under this contract. The [complete-document API pair](../../../../docs/government/egypt_attestation_live_pilot_02.md) is retained separately; semantic/Quality review remains pending. Offline checks are software evidence only.
