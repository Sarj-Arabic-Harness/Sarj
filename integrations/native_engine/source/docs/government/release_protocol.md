# Construction and development acceptance protocol

This is a proposed workflow, not a claim that the government benchmark is ready. DGCS sources have been captured; independent review and municipal source access remain outstanding.

## Source admission

1. Retrieve the real source through permitted access with TLS verification intact. A failed request, search snippet, domain name, or remembered procedure is not an admitted source.
2. Inspect the retrieved content and establish the publishing authority and service scope. Save the original requested URL, final URL, capture timestamp, content type, byte count, and cryptographic hash.
3. Record the publication/version and effective dates only when evidenced. Keep capture time separate. Unknown dates remain null with an explanation.
4. Locate the exact passages or form fields supporting each required task fact. Check for relevant applicant categories, locality, exceptions, and conflicts.
5. Distinguish direct quotations, reviewed extractions/translations, and benchmark-authored instructions. Preserve the relationship to original evidence; do not replace unreadable sections with guessed text.
6. Record source retention/redistribution status and independent review. Only then add an entry to `admitted_sources` and mark a task as admitted. A development draft may link inspected captures for implementation and review while explicitly retaining their pending admission status.

When access, OCR, translation, document completeness, or applicability fails, record the failure and leave dependent facts unresolved. Acquire another actual authoritative document only if it can independently support the same claim; do not fill gaps with synthetic rules, invented forms, fake older versions, or fabricated applicant data.

## Task admission

- The exact service, authority, jurisdiction, applicant category, source version, and intended outcome are explicit.
- For release admission, every expected factual claim or mandatory action is grounded in an admitted source or an actual supplied task input. During development, links to inspected captures remain visibly pending independent admission. A benchmark-only interaction rule is labelled as such and visible to the agent where necessary.
- Private expected answers and grading rules are excluded from agent input. Source documents intended for retrieval are exposed through the declared tools.
- An independent reviewer can solve the task from public inputs and allowed observations; exact reference wording or a single tool sequence is not required.
- All five axes use `0.5-draft`. Inquiry answer facts and source support are reviewed semantically; source IDs alone do not prove correctness.
- The initial language condition is documented. Related procedures, translations, and controlled variants have an explicit common leakage group before any later split assignment.
- A local preparation artifact remains unsubmitted. Personal fields remain blank unless actual legitimate inputs are available. There is no invented official API or claim of connection to a government service.
- The task remains a draft until source and task review are recorded; accepted initial items belong to development, not a hidden test release.

## Minimal development integration

Use the existing package interfaces. Add government discovery in `runtime/catalog.py` and package-local `tools.py.execute` and `checks.py.CHECKS`. Reuse `runtime/runner.py:load_trial` and `evaluation/evaluate.py` rather than replacing the shared harness.

Known compatibility items must be addressed only when required by the accepted packets:

- The old fictional government contracts use `format: date`; `runtime/schema.py` currently permits only `email`. Task 1 uses identifiers and nullable date metadata, without date-valued tool arguments, so no schema extension is required. A future date argument requires meaningful calendar-date validation.
- A noninteractive inquiry must not call `load_scripted_trial`, which forces a simulator. Use `load_trial` with no `ask_user` and no simulator.
- Interactive package simulation uses task-specific acts and rules. New government conversations require explicit support and interpretation validation, not only a new JSON file.
- The existing batch helpers/exporter assume the ten Islamic/commercial scenarios. Keep their coverage and add government reference evidence without relabelling authored scripts as model runs.
- The existing construction test expects eight package IDs. Preserve that domain coverage while adding explicit government coverage; do not weaken assertions to make registration pass.
- Unregistered draft packets need explicit construction validation. A global JSON parsing pass does not prove their task semantics or executability.
- Every new authored directory needs a README under the repository's construction checks.

## Executable validation

After implementation, run construction validation, the existing complete unit suite, the original ten-scenario replay, and government-specific tests/replays. Preserve underlying command exit codes and report actual test counts, skips, expected negative outcomes, and errors.

For each government packet, check a valid path, a legitimate alternative where available, and targeted violations of every required check. Suitable negative outputs include unsupported claims or wrong-source answers. They are explicitly authored evaluator tests, not fabricated government evidence. Any contradictory or older source document used as task evidence must itself be real and admitted.

Verify fresh-state isolation, public/private separation, permitted source access, output contracts, protected records, and pending-review behavior. A read-only invariant is not evidence of general write-authorization competence.

Human answer/source reviews remain separate from fixture labels. Record initial independent ratings, disagreements, and adjudication. Preserve hashes of the exact task, sources, tools, checks, and run evidence.

## Development completion and later experiments

The first milestone is two admitted, independently solvable, locally validated development tasks with no unsupported factual fields and no unexplained required failures. It is not a representative Lebanese benchmark or a measured agent-performance result.

Before model comparisons, freeze task/source revisions, prompts, tools, budgets, model settings, repeat counts, retry rules, scoring procedures, and uncertainty reporting. Distinguish agent mistakes from source/specification, simulator, infrastructure, and evaluator failures. Repair evaluator defects and regrade retained evidence rather than rerunning agents until they succeed.

Choose expansion and held-out families from coverage needs and source/review capacity. Do not turn these iteratively developed public pilots into untouched test items or count paraphrases as independent procedures.
