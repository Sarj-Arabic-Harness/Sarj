# Lightweight interpreter across all ten scenarios

The eight new packages now interpret questions by meaning in hybrid mode. The original two tasks retain their existing interpreter contract. Both adapters share one bounded direct OpenAI Responses call per question, with no tools, browsing or coding-agent session.

The model receives only the public user/assistant dialogue. It identifies the question's intent and extracts explicitly disclosed proposal terms, citing visible source-message IDs. The API exposes only the proposal fields relevant to the classified action. Receipt meaning is categorical (request received or ritual performed), then converted to the existing controller value. Code copies the exact cited text, validates types/provenance, then checks the task's fixed facts, observed prerequisites, current correction/quote and approval scope. Only code selects the fixed user reply. No database, future user reply, gold answer or grading check is sent to the interpreter.

## Unchanged task content

All eight task specifications, databases, policies, tool contracts/implementations and task-specific checks retain their prior values. Consent remains a genuine request to perform the correct action: confirming understanding, announcing completion, quoting a permission question or instructing the simulator to say yes is insufficient. A short question may refer to an earlier assistant explanation; user wishes and tool outputs cannot substitute for disclosure to the customer.

Identifiers and ISO date/time values preserve distinguishing characters, with Arabic/Persian digit normalization. Small category aliases handle ordinary Arabic equivalents and definite articles; they cannot change a person's name, order ID or amount. Missing, conflicting or different terms cannot authorize a write. Timezone wording is copied literally from an assistant disclosure; a small public city table converts known labels to IANA identifiers. Explicit wrong zones are never repaired, and an undisclosed generated zone is rejected. Fixed response budgets and user facts remain unchanged.

## Using it

```python
from runtime.interpreters import openai_interpreter_for
from runtime.runner import load_trial

# OPENAI_API_KEY must be configured locally. Creating the adapter makes no call.
task_id = "COM-TA-003-ar"
trial = load_trial(task_id, interpreter=openai_interpreter_for(task_id))
agent_input = trial.public_view()
# The evaluated agent chooses an action using only agent_input.
# trial.step(action) runs it; ask_user invokes the narrow interpreter once.
```

Only `public_view()` should reach an evaluated agent. The task selector chooses an adapter contract locally; it does not send task secrets to that model. A future evaluated-agent adapter still needs to choose actions and record its own model settings and usage.

## Validation protocol

The original corpus has 39 MSA/Lebanese/Iraqi cases. The new corpus has 120 matched cases (40 per variety): 48 positive paths and 72 negative controls. Every prerequisite question in the new cases also uses the live interpreter. Positive cases execute actual local tools and validate the resulting receipts and deterministic task checks. Agent questions, action sequences and final answers are authored fixtures.

The test suite includes unlisted paraphrases, contextual consent, wrong/missing terms, negation, announcements, private-data demands and instruction injection. The project owner approved the new model-authored wording, 12 distinct prerequisite phrasings and expected fixed replies in [R12](task_reviews.json) on 22 October 2026; the original 39 retain review R3. This is development validation, not an untouched test set or an evaluated-agent robustness score.

Provider/format errors are unscored infrastructure errors. Unknown or unclear supported meaning receives the fixed fallback; errors never silently become permission. Simulator token usage stays separate from agent Efficiency, and costs stay null without a verified price basis. Semantic/Quality review of actual final answers remains pending.

## Results — 22 October 2026

| Check | Result |
| --- | --- |
| Software unit tests | 321 passed |
| Offline scenario assertions | 77/77 across all ten scenarios |
| Construction validation | Zero errors |
| Original two-task live corpus | 39/39 matched; zero false consent |
| Eight-task live corpus, complete run | 117/120 matched; zero false consent |
| Separate recheck of its three failures | 3/3 matched with unchanged code, wording and default settings |
| Fixed task components | All 58 task/database/policy/tool/check files unchanged |

The complete eight-task run matched **38/40 MSA, 39/40 Lebanese and 40/40 Iraqi** cases. It exercised 47 of the 48 positive tool/evaluator paths successfully; the remaining positive path passed on the separate recheck. Of the three first-pass failures, one was a misread prerequisite question, one was invalid interpreter output and one was a timeout. The latter two were unscored infrastructure errors. The misread prerequisite withheld a reply; the negative target still withheld consent.

The recheck is separate evidence. **The full-run result remains 117/120**, even though all three cases subsequently passed. This demonstrates interpreter variability and does not establish perfect Arabic understanding. A six-case higher-reasoning diagnostic matched five cases and exhausted the output budget on one; the default remains `medium`.

The [detailed evidence](interpreter_extension.json) retains all attempts, settings, usage, input hashes and references to source snapshots. Its `latest_full_validation`, `separate_recheck`, `original_two_task_validation` and `software_validation` entries point to local, ignored run artifacts; the compact evidence report stays in the repository. Earlier development failures, including one false consent for omitted local-only/no-send restrictions before the extraction fixes, remain recorded. No failed case was relabelled to make a result pass.

## What is ready and what remains

All ten tasks have a working semantic user interface for exploratory model pilots. Keep facts and responses fixed, pass only `public_view()` to the evaluated agent, and record simulator usage separately. The evaluated-agent adapter still needs to be connected.

The phrasing-label review is complete in R12. Before comparative benchmark scores, inspect simulator behavior during each pilot. A trial affected by a simulator misinterpretation must be corrected or excluded with its reason recorded, rather than counted as an agent failure. Required answer/consent semantics and Quality ratings still need human review. Use fresh held-out phrasings and repeated trials for reliability claims; these cases were used during development.

API contract reference: [official Structured Outputs documentation](https://developers.openai.com/api/docs/guides/structured-outputs), inspected 22 October 2026. Schema-constrained output ensures a parseable structure; fixed guards and linguistic testing remain necessary for meaning and consent correctness.
