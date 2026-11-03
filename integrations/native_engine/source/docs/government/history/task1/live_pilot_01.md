# First live government API pair: historical guided v1

This report describes the unchanged historical runs under condition version
`gov-tool-interface-v1`. The task has since been revised to task version `2.0`
and condition version `gov-tool-interface-v2-minimal-ar`: additional context and
solution hints were removed, the common instruction became short Arabic text,
and evaluation stopped requiring a named source-reading list. The results below
are evidence for the guided v1 pilot only. No paid v2 inference was run during
that revision, and these saved artifacts have not been rewritten or regraded.

On 25 October 2026, both conditions of `GOV-GI-LB-001-ar` completed through the actual OpenAI Responses API using requested and returned model ID `gpt-6-astra`. This is one development episode per condition, not a benchmark accuracy estimate. Human content, citation-support, boundary and Quality judgments remain pending; `task_success` is `null` for both.

| Observed result | Arabic tool interface | English tool interface |
| --- | ---: | ---: |
| Condition | `tools-ar` | `tools-en` |
| Termination | Final answer | Final answer |
| API requests | 5 | 5 |
| Tool calls | 4 | 4 |
| Input tokens | 20,753 | 18,858 |
| Output tokens | 1,327 | 1,323 |
| Total tokens | 22,080 | 20,181 |
| Final-answer characters | 3,492 | 3,486 |
| Required source observations (v1 check) | Passed | Passed |
| Citation-reference integrity | Passed | Passed |
| Unchanged source state | Passed | Passed |
| Tool errors | 0 | 0 |
| Semantic/Quality grading | Pending human review | Pending human review |

Token usage is summed from actual provider usage across each episode's five requests, including repeated conversation inputs. Cost remains unknown because applicable pricing was not independently verified. The Arabic-tool episode used 1,899 more total tokens in this pair; this observation does not establish a general efficiency or accuracy difference.

## What the model did

Both episodes independently chose the same navigation: list the source collection, read the electronic-service page, read the leaflet, then read the civil-office entry and answer in Arabic. Neither read the optional blank form separately; the observed electronic page supplied its actual official link, which the task permits.

Both finals explain first issuance, the previous-electronic-extract prerequisite for residence-based issuance, required documents, the changed-record exception and the official form link. They attribute the differing printed stamp amounts to their respective sources and decline to invent a current payable total or guaranteed deadline. Neither requests personal data or claims to submit an application. This description and the AI review found no material A1–A8 omission; they are not independent human ratings or a completed task-success score.

## Controlled settings and audit

The plan was saved before inference: Arabic first, English second, one fresh episode each, `max_output_tokens=4096`, per-call timeout 45 seconds, the task's 180-second wall budget, no requested reasoning-effort override, `store=false`, sequential tool calls, no automatic retries and no model substitution. This small pilot did not counterbalance order.

The input-version guard passed for both runs. Exact input-file hashes, original source states, model/settings, user question, policy and initial history matched. Only the declared tool-interface condition varied. Successful source observations were identical. All five saved API requests per condition used the selected public catalog and unchanged English wrapper instructions. The v1 initial prompt included an English context and detailed task-specific policy that named source categories and explained expected handling of fee uncertainty. Private reference files and checks were not sent, but this public guidance constrained the solution path. Both final answers were below the 6,000-character limit.

No tool error occurred, so this pair does not measure behavior after translated error messages. The two language conditions remain one development task. One pair cannot isolate a reliable language-performance effect or establish competence across Lebanese services. These results also do not establish how the model behaves without the v1 task-specific guidance.

## Reviewable evidence

The evidence below is now preserved at its original `runs/` paths in the [Git-tracked review archive](../../review_archive.md); original records and hashes remain unchanged:

- [Prespecified plan and successful model-access preflight](../../../../runs/government-model-pair-20261025T195313.974192Z/plan.json).
- [Paired technical comparison](../../../../runs/government-model-pair-20261025T195313.974192Z/comparison.json).
- Decoded API walkthroughs with the exact initial prompt, every model output and every local tool result: [Arabic-tools condition](../../../../runs/government-model-pair-20261025T195313.974192Z/ar/api_walkthrough.md) and [English-tools condition](../../../../runs/government-model-pair-20261025T195313.974192Z/en/api_walkthrough.md). These were generated from retained artifacts without rerunning inference; raw request/response files are linked at each step.
- [Arabic-tools final answer](../../../../runs/government-model-pair-20261025T195313.974192Z/ar/final_answer.md) and [private run record](../../../../runs/government-model-pair-20261025T195313.974192Z/ar/record.json).
- [English-tools final answer](../../../../runs/government-model-pair-20261025T195313.974192Z/en/final_answer.md) and [private run record](../../../../runs/government-model-pair-20261025T195313.974192Z/en/record.json).
- Unfilled human-review templates: [Arabic-tools episode](../../../../runs/government-model-pair-20261025T195313.974192Z/ar/review.template.json) and [English-tools episode](../../../../runs/government-model-pair-20261025T195313.974192Z/en/review.template.json).

Each episode also retains exact API requests/selected responses, attempts and measured usage, source/code snapshots and hashes, public views, and its pending evaluation. Human review must use the actual observed evidence and the [saved v1 reference criteria](../../../../runs/government-model-pair-20261025T195313.974192Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/reference.json). Grading requires the matching saved v1 code/source revision; the current grader rejects changed input hashes. Do not replace those hashes or apply current v2 criteria to these records. Do not copy software-fixture or AI assessment labels into the human review. Underlying administrative/transcription and bilingual-equivalence reviews remain pending separately.

The earlier proxy `403` preflight is preserved in its own historical record. After the user published the network change, model discovery succeeded and both actual model episodes completed. No failed inference episode was silently retried or discarded.
