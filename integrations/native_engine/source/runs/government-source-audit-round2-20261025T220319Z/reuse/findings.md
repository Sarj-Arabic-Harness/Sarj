# Arabic benchmark follow-up audit

Hugging Face metadata and ordinary files are now reachable. This pass inspected MAPS Arabic task data and MASSIVE Arabic reference calls; AISA's actual data and MASSIVE's paired inputs still redirect to a blocked download host, `us.aws.cdn.hf.co`.

## Findings that affect construction

- **MAPS Arabic does not mean every tool-facing field is Arabic.** In the inspected 400-row ASB attack catalogue, all attacker instructions contain Arabic, while every Description contains Latin letters and none contains Arabic. Tool names/field keys are English. This claim is limited to that attack catalogue.
- **Translation version must travel with the answer key.** Original Arabic GAIA and LILT-v2 each have 165 matching task IDs; 50 answer strings differ. For task 56137764-b4e0-45b8-9c52-1866420c3df5, the original answer is `لي بنغ`, the newer answer is `Li Peng`. This is a version/normalization issue, not evidence of changed underlying facts.
- **The concrete government-standard calculation example is foreign and incomplete here.** Task b2c257e0-3ad7-4f05-b8e3-d9da973be36e asks about a US ice-cream standard via Wikipedia 2020 and requires an image whose path points to an upstream machine's cache. No image or legal rule was independently acquired. It cannot become an Arab-country task by translation or country-name substitution.
- **An upstream zero-answer is not our verified absence finding.** Task 9f41b083-683e-4dcf-9185-ccfeaa88fa45 has an IPCC 85-page report question with reference 0; the report was not independently inspected here. Reuse the full-document scope-checking pattern, not its answer as government evidence.
- **MASSIVE evidence is partial.** Its 602-row Arabic gold file and standalone CC-BY 4.0 license were retrieved; paired input is blocked. A `datetime.query` gold row with `السعودية` as a place argument establishes neither a government service nor tool-description language.
- **AISA remains promising for diagnostics but unverified at row level.** The pinned card declares Apache 2.0 and advertises Arabic dialects and three government-status functions. No actual query/schema rows loaded. Card-level function names do not establish authentic APIs, citizen facts, complex task execution or administrative grounding. Its ThinkRate is not an appropriate planning-success metric for our benchmark.

Five exact example/reference records in `findings.json` include pinned links, source hashes, locators, observed fields, reuse decisions and limitations. The two MAPS GAIA files were keyword-screened for target-country/government terms; only three task IDs matched, none a verified target-country administrative task. This bounded screen does not prove none exists elsewhere.

**Decision:** retain method/format findings; approve zero direct government-content imports. Next, enable the observed HF download host and inspect actual AISA development rows plus MASSIVE query/schema pairs. Never fill missing inputs, images or government resources with generated replacements.
