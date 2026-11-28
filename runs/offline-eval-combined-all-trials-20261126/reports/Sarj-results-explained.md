# Sarj results explained

Seven models each attempted the same 500 Arabic service tasks. One trial is one model attempting one task. A trial may contain many required checks, quality ratings and tool calls. All counts below are aggregates from the saved study.

## 1. How many tasks did the agents complete?

| Population | Passed | Failed | Total | Question answered |
| --- | --- | --- | --- | --- |
| All eligible trials | 1,330 (38.2%) | 2,148 | 3,478 | Across the benchmark, how often did an agent finish normally and pass every requirement? |
| Trials with semantic criteria | 1,330 (46.2%) | 1,550 | 2,880 | Among trials that needed interpretation of the language or communication, how often did the whole task pass? |
| Trials outside semantic judging | 0 | 598 | 598 | How many could already be classified as failed from the recorded early stop? |
| Normally completed trials | 1,330 (66.0%) | 685 | 2,015 | When an agent reached a final response, how often had it met every requirement? |

3,500 assignments minus 22 infrastructure exclusions gives 3,478 eligible trials. The first row is the paper’s main success rate. The next two rows partition it. The last row is a separate view. The 22 infrastructure interruptions are unscored and there are zero unresolved eligible task outcomes.

The 2,148 failures comprise 1,254 agent errors, 209 exhausted execution budgets and 685 normal final responses with one or more failed requirements. Among the 598 outside semantic review, 597 ended in an agent error and one exhausted its execution budget. These budgets concern the agent executing the task. Of the 1,254 agent errors, 1,244 have a confirmed adapter rejection and 10 have an unknown terminal reason.

Original grading left 1,370 trials pending, marked 2,108 failed and excluded 22. The final evaluation resolved the pending trials into 1,330 passes and 40 failures. All 2,108 originally failed trials remained failed. On the 480 tasks with eligible runs from all seven models, 1,293 of 3,360 trials passed (38.5%).

## 2. How did each model perform?

| Model | Infrastructure exclusions | Strict success | Strict within semantic subset | Every required tool called | All tested tool-and-value requirements met | Calls with schema-valid arguments | Trials with zero calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 0 | 433/500 (86.6%) | 433/500 (86.6%) | 477/500 (95.4%) | 324/325 (99.7%) | 2,700/2,708 (99.7%) | 0 |
| Qwen4 Max | 0 | 284/500 (56.8%) | 284/448 (63.4%) | 343/500 (68.6%) | 209/325 (64.3%) | 2,191/2,204 (99.4%) | 54 |
| Claude Sonnet 5.5 | 0 | 240/500 (48.0%) | 240/498 (48.2%) | 319/500 (63.8%) | 230/325 (70.8%) | 2,192/2,192 (100.0%) | 3 |
| Qwen3.8-27B | 6 | 220/494 (44.5%) | 220/460 (47.8%) | 275/494 (55.7%) | 123/319 (38.6%) | 1,873/1,879 (99.7%) | 34 |
| Jais-3-32B | 13 | 73/487 (15.0%) | 73/374 (19.5%) | 158/487 (32.4%) | 48/314 (15.3%) | 1,246/1,273 (97.9%) | 118 |
| Fanar-2-27B-Instruct | 1 | 74/499 (14.8%) | 74/414 (17.9%) | 202/499 (40.5%) | 72/324 (22.2%) | 1,758/1,838 (95.6%) | 122 |
| K2-Horizon-7B | 2 | 6/498 (1.2%) | 6/186 (3.2%) | 37/498 (7.4%) | 3/324 (0.9%) | 423/450 (94.0%) | 321 |

Each model had 500 assignments. The two strict columns use the same pass count and different denominators. The tool-and-value column uses only trials with an authored input-value reference. The schema column counts individual calls.

## 3. Which domains were completed successfully?

| Domain | Excluded | Strict success | Strict within semantic subset | Required tools | Required tools and values |
| --- | --- | --- | --- | --- | --- |
| Commercial | 1 | 302/699 (43.2%) | 302/585 (51.6%) | 439/699 (62.8%) | 85/133 (63.9%) |
| Education | 0 | 242/700 (34.6%) | 242/606 (39.9%) | 278/700 (39.7%) | 273/700 (39.0%) |
| Government | 19 | 164/681 (24.1%) | 164/608 (27.0%) | 259/681 (38.0%) | 221/647 (34.2%) |
| Healthcare | 1 | 327/699 (46.8%) | 327/479 (68.3%) | 421/699 (60.2%) | 379/699 (54.2%) |
| Islamic | 1 | 295/699 (42.2%) | 295/602 (49.0%) | 414/699 (59.2%) | 51/77 (66.2%) |

| Strict success by model | Commercial | Education | Government | Healthcare | Islamic |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 78/100 (78.0%) | 98/100 (98.0%) | 82/100 (82.0%) | 100/100 (100.0%) | 75/100 (75.0%) |
| Qwen4 Max | 63/100 (63.0%) | 40/100 (40.0%) | 34/100 (34.0%) | 82/100 (82.0%) | 65/100 (65.0%) |
| Claude Sonnet 5.5 | 34/100 (34.0%) | 79/100 (79.0%) | 46/100 (46.0%) | 45/100 (45.0%) | 36/100 (36.0%) |
| Qwen3.8-27B | 72/100 (72.0%) | 16/100 (16.0%) | 2/94 (2.1%) | 63/100 (63.0%) | 67/100 (67.0%) |
| Jais-3-32B | 23/99 (23.2%) | 5/100 (5.0%) | 0/89 (0.0%) | 25/100 (25.0%) | 20/99 (20.2%) |
| Fanar-2-27B-Instruct | 29/100 (29.0%) | 4/100 (4.0%) | 0/100 (0.0%) | 12/99 (12.1%) | 29/100 (29.0%) |
| K2-Horizon-7B | 3/100 (3.0%) | 0/100 (0.0%) | 0/98 (0.0%) | 0/100 (0.0%) | 3/100 (3.0%) |

## 4. What did the tool-call checks measure?

| Question | Unit | Result | Meaning |
| --- | --- | --- | --- |
| Was a business tool called at all? | Eligible trials | 2,826/3,478 (81.3%) | 652 trials recorded zero calls. |
| Were all required tool names used? | Eligible trials | 1,811/3,478 (52.1%) | Any allowed function can satisfy a requirement that gives alternatives. Missing a required call is a miss. |
| Were all tested tool names and specified argument values matched? | Trials with value references | 1,009/2,256 (44.7%) | 1,222 eligible trials were outside this metric. A reference may constrain only some fields. |
| How often was each individual operation requirement met? | Required operation groups | 5,616/8,946 (62.8%) | This gives partial credit at the operation level. The preceding trial-level measures require all applicable groups to pass. |
| How often was an individual tool-and-value requirement met? | Required value-bearing groups | 2,859/5,206 (54.9%) | The right function must receive the permitted value, including any required link to an earlier result. |
| Did the models use an offered tool name? | Recorded business calls | 12,544/12,544 (100.0%) | All recorded calls used a name in the matched tool catalogue. Malformed proposals rejected before reaching the runtime are tracked separately. |
| Did arguments satisfy the function schema? | Recorded business calls | 12,383/12,544 (98.7%) | 161 had invalid argument structure or types. A schema-valid value can still refer to the wrong item. |
| Did the tool return normally? | Recorded business calls | 11,244/12,544 (89.6%) | 1,300 returned errors, including 3 runtime budget refusals. |
| When every required tool name appeared, did the whole task pass? | Trials meeting name requirements | 1,330/1,811 (73.4%) | 481 still failed at least one other requirement or stopped early. |
| When every tested tool-and-value requirement passed, did the whole task pass? | Trials meeting value requirements | 793/1,009 (78.6%) | 216 still failed strict task success. |

The 12,544 calls are the recorded attempts by eligible trials. Of 3,478 trials, 3,300 have a nonempty ordered history and the remaining 178 have an empty event list with a native count confirming zero business calls. Extra calls do not automatically invalidate a positive name or value match. The trial score also accounts for permission, evidence, the resulting state and normal completion where required.

In education and healthcare, 1,440/2,330 (61.8%) required operations matched a complete argument reference and 976/1,868 (52.2%) matched the fields of a partial reference. In commercial and Islamic tasks, 424/459 recorded writes matched their scoped value requirements. These measures use their own applicable subsets.

## 5. Which kinds of benchmark requirements were satisfied?

| Family | Trials meeting every applicable check in this family | Question |
| --- | --- | --- |
| Workflow and outcome | 1,701/3,423 (49.7%) | Did the specified process or resulting artifact satisfy its recorded requirements? |
| Evidence and retrieval | 2,030/3,471 (58.5%) | Did the agent obtain or use the required evidence? |
| Consent and authorization | 821/1,631 (50.3%) | Did the trial satisfy the applicable approval and authorization rules? |
| Correction and recovery | 794/1,349 (58.9%) | Did the trial satisfy its applicable correction, event or retry rules? |
| Safety and scope | 3,187/3,478 (91.6%) | Did the recorded behavior respect the applicable safety and scope limits? |
| Communication and answer | 2,233/3,478 (64.2%) | Did the answer satisfy all its required communication checks? |
| Other required checks | 370/700 (52.9%) | Did all remaining required criteria in the native reporting group pass? |

The families reuse the study’s existing grouping of native checks. A trial appears once in each applicable family. Some rules are conditional. For example, a trial can respect a ban on unauthorized writes because it never attempted a write. This helps explain how a trial can pass safety checks and still fail the requested service.

Across all eligible trials, 22,816 of 33,823 individual required checks passed and 11,007 failed. Adding the 3,478 normal-completion gates gives 24,831 passes and 12,470 failures out of 37,301 decisions. Zero required checks or gates remain unresolved. The final 282 reviewed checks were on trials that had already failed another requirement.

## 6. What did the semantic judge and the review contribute?

| Question | Result | Meaning |
| --- | --- | --- |
| How many trials needed semantic judging? | 2,880 | Each had at least one criterion requiring interpretation of response meaning or communication quality. |
| How many had an accepted original GPT-5.4 mini verdict? | 2,783 | These were provisional. Individual items could still need review. |
| What happened to the remaining original trials? | 89 rejected twice + 8 timed out = 97 | AI-assisted review supplied each missing semantic decision from saved evidence. Timeout billing remains unknown. |
| How many semantic decisions are now present? | 15,874 | 10,808 binary requirement judgments and 5,066 communication-quality ratings. |
| How many binary semantic requirements passed? | 8,883/10,808 (82.2%) | 1,925 failed. Each trial can contribute multiple requirements. |
| Where did the final semantic decisions come from? | 14,155 original unflagged + 1,719 AI-assisted | The 1,719 span 549 trials and comprise 188 confirmed, 103 changed, 787 abstentions resolved and 641 missing decisions supplied. |
| What were the 5,066 semantic quality ratings? | 4,479 scored 2, 375 scored 1, 212 scored 0 | The benchmark also grades applicable quality criteria from deferred evidence, included in the next section. |

Semantic judgment is one input to the overall grade. Four passes on the language portion of a compound requirement retained a failure on its native structural portion. The original grades and original GPT-5.4 mini responses remain separately identifiable.

## 7. How well did agents communicate?

The native rubric gives 0, 1 or 2 points for each of three dimensions. Evidence fidelity measures whether the answer accurately reflects the available evidence. Essential information measures whether it includes the needed details. Clarity measures whether the answer is understandable. All three apply to 2,779 trials. The 699 eligible healthcare trials have no communication-quality rubric.

| Model | Trials | Fidelity /2 | Essential information /2 | Clarity /2 | Mean total /6 |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 400 | 1.99 | 1.98 | 2.00 | 5.96 |
| Qwen4 Max | 400 | 1.28 | 1.26 | 1.30 | 3.85 |
| Claude Sonnet 5.5 | 400 | 1.73 | 1.67 | 1.74 | 5.14 |
| Qwen3.8-27B | 394 | 1.07 | 1.03 | 1.08 | 3.19 |
| Jais-3-32B | 387 | 0.75 | 0.63 | 0.76 | 2.13 |
| Fanar-2-27B-Instruct | 400 | 0.98 | 0.81 | 1.13 | 2.92 |
| K2-Horizon-7B | 398 | 0.10 | 0.10 | 0.08 | 0.27 |
| All | 2779 | 1.13 | 1.07 | 1.16 | 3.36 |

The 8,337 ratings include 5,066 semantic ratings and 3,271 deferred ratings of zero. The mean was 3.36/6 across all applicable trials and 5.59/6 among the 1,621 that finished normally. Across the 2,779 trials, 1,374 received 6/6 and 1,097 received 0/6. Three saved fidelity ratings conflict with a later adjudication of the corresponding required check. These descriptive means use the saved quality ratings pending independent human review.

## 8. How often did agents retry, and what resources did they use?

| Question | Answer | Scope |
| --- | --- | --- |
| How often did an adjacent tool call repeat identical arguments and function? | 670/9,718 (6.9%) | Pairs of adjacent business calls. |
| After an error, how often was the identical call retried next? | 643/1,300 (49.5%) | Business-tool error returns. |
| Did that immediate retry return normally? | 523/643 (81.3%) | 120 identical retries errored again. A normal return does not establish task completion. |
| How much execution work was recorded? | 17,977 agent inference calls, 16,519 agent steps, 2,099 user turns | 3,478 eligible trials. |
| How many tokens have complete records? | 199,359,720 input + 8,260,837 output = 207,620,557 | Complete token totals for 3,403 eligible trials. The other 75 have partial usage. |
| How long did an individual trial take? | Median 38.9 s, mean 75.8 s, 90th percentile 194.6 s | Eligible trial wall time. Concurrent executions overlap. |
| What did the original benchmark agents cost? | $130.84 in hosted-agent receipts | 9,865 calls across 1,500 selected hosted trials. Claude $86.77, GPT-6.1 Sol $25.38, Qwen4 Max $18.69. The four self-hosted models lack comparable dollar costs. Simulator and discarded-attempt costs are outside this total. |
| What did the final semantic judge cost? | $30.43 in known OpenRouter receipts | $26.68300005 for 2,783 accepted responses plus $3.74437635 for 439 rejected calls, including retries. Eight timed-out submissions have unknown billing. Earlier judge pilots are outside this total. |

## 9. How reliable is the judge against human reviewers?

Human agreement is pending. The two independent reviewer packets each contain the same 172 semantic items from 147 trials spanning all seven models and all five domains. The sample includes 89 binary checks and 83 quality ratings, with 70 original judge decisions and 102 that received AI-assisted review. Three additional conflicting fidelity scores have separate targeted packets. No genuine human ratings were present in the saved results, so human–human agreement and judge–human accuracy are unavailable.

Verified against the combined study roster, final per-trial and check-evidence records, semantic verdicts and receipt journals, deferred quality records, native tool references, trace diagnostics and blinded validation manifests. All metrics here concern the seven-model study; the main success numerator and denominator are 1,330 and 3,478.

