# Fanar education dispatch investigation

**AWS confirmed termination of the eight-A100 Spot instance by 02:11 Beirut on December 5, 2026.** All model containers stopped before shutdown at 01:56. The instance had zero GPU compute processes, and its 320 GiB root volume disappeared from EC2. Estimated instance compute through the shutdown command was **$32.77**. AWS billing, storage and simulator API charges are separate. [Release verification](../release.json) · [Spot price calculation](../compute-cost-estimate.json)

## What happened

| Completed trials in order | Government with scripted users | Fanar education | Real conversational simulator activity |
|---|---:|---:|---:|
| First 69 | 51 | 18 | 0 calls |
| All 100 available at shutdown | 55 | 26 | 47 calls across 16 trials |

Of the first 18 Fanar education trials, 16 returned tool markup in an ordinary assistant message and 11 named `sarj_ask_user`. The old startup check forced a single flat tool. The actual education catalog presented eight non-strict tools with automatic choice, including an optional, nested publication proposal. Fanar could read records and save drafts through native calls. When it printed malformed JSON, the Hermes parser returned the text as the assistant reply. Sarj tried to grade that reply as the final education answer. The simulator receives a question only after a valid native action. [Startup probe](../bundle/replicas.py) · [Example trial](../cluster-results/gpu-0/sarj-full500-core-ar/sarj-full500-core-ar/SARJ-ES2-MD-5000112-ar/trial-001/attempt-001/harness-epoch-001.jsonl) · [Pinned Hermes parser](https://github.com/vllm-project/vllm/blob/v0.30.0/vllm/tool_parsers/hermes_tool_parser.py)

At shutdown, **22 of 26** Fanar education final responses contained tool markup. Fourteen closed the tag with the outer JSON brace missing. Eight never closed the tag. Seventeen of the 22 named the user-question tool. The other four education responses asked in free prose, which the education contract cannot dispatch. Across the complete receipts the real conversational user made 41 calls in 13 Fanar trials and six in three Qwen trials. [Case-by-case replay](replay.json) · [Original results](../cluster-results/results.json)

| Original graded receipts | Completed | Confirmed pass | Failed | Pending human review | Unscored |
|---|---:|---:|---:|---:|---:|
| Fanar | 70 | 0 | 63 | 4 | 3 |
| Qwen | 30 | 0 | 5 | 11 | 14 |

The two models completed different subsets of the planned 100 cases each. These figures describe an interrupted baseline. All historical grades are preserved.

## What changed

**Where generation broke.** Across the 26 education trials Fanar dispatched 74 native reads, lookups and draft calls before the final failures. In the linked ES2 trial it read the student's work and submitted a draft. Its next response opened three JSON objects (call, arguments, proposal), closed two, then emitted the closing tool tag. The provider marked that response complete at 365 of 4,096 output tokens. All 22 malformed responses had a completed provider status below the cap (180–3,749 output tokens). These traces establish the formatting error and the server's response. They do not establish why the weights preferred the early closing token.

I also checked the actual next-token mask with Fanar's tokenizer at the first invalid decision in each saved visible output. In the 14 missing-brace cases the premature `</` token was unavailable and a closing `}` was available. After that brace, the matcher permitted the closing tool tag and end of turn. The other eight outputs hit an unavailable newline or tag fragment. This used the CPU decoder and the installed Fanar harness profile. The archived API responses contain neither alternative token probabilities nor a fresh continuation from Fanar. [Token-by-token evidence](generation-mask.json)

- The named Fanar deployment keeps free-text replies and automatic tool choice. Once a Hermes tag opens, token-level decoding requires a complete call with a name and JSON arguments. The model supplies all names, values, and consent requests. The benchmark still evaluates incorrect choices and missing task arguments. Fanar’s server applies the grammar on later turns after tool results. [Harness code](../../../Sarj-Harness/src/sarj_harness/hermes.py) · [Serving profile](../../../Sarj-Harness/src/sarj_harness/deployments/fanar.toml) · [Pinned vLLM automatic behavior](https://github.com/vllm-project/vllm/blob/v0.30.0/vllm/tool_parsers/structural_tag_registry.py#L108-L124) · [vLLM reasoning-phase mask](https://github.com/vllm-project/vllm/blob/v0.30.0/vllm/v1/structured_output/__init__.py#L233-L257)
- A residual action-shaped text response on this deployment is retained with its original output and classified as an unscored dispatch error. Only native calls with IDs reach the environment. Budget exhaustion remains a separate outcome. [Controller](../../../Sarj-Harness/src/sarj_harness/agent.py)
- The corrected launcher verifies actual container arguments, then runs Arabic controls on each Fanar replica before trial dispatch. One requires a record read, a nested question and delivery of the denial back to the model. Another allows ordinary text with the same tools offered. A recurrence during a trial stops further scheduling at completed-trial boundaries. The corrected study writes to a fresh directory. [Live probe](../../../Sarj-Harness/research/check_hermes_dispatch.py) · [Launcher](run_corrected.py)

## What ran after the fix

| Local check | Actual result |
|---|---|
| Fanar tokenizer and XGrammar 0.2.1 on CPU | Replayed the original visible text against both stop tokens. All **22/22** malformed completions were blocked. All four ordinary education replies remained expressible. **13/13** positive and negative syntax controls behaved as expected, including unknown tools and incorrect business arguments. The saved API traces contain output text, so the replay re-tokenizes it. [Replay receipts](replay.json) |
| Two original education cases through the installed harness, HTTP and native benchmark | **12/12** controls met expectations. Across ES2, ET6 and both user modes, four approved drafts were published once, four rejected proposals produced zero publications, and four malformed outputs produced zero user turns or publications. Valid drafts kept their semantic review pending. The conversational simulator used a deterministic local provider for these controls. [Native environment and qualification receipts](native-controls.json) |
| Startup and regression coverage | The revised startup check admitted the native-call HTTP control and rejected the text-only imitation. The historical forced-only qualification was rejected on both Fanar replica plans. **80/80 harness tests** and **8/8 benchmark executor tests** passed. [Launcher checks](launch-check.json) · [Regression test receipts](regression-tests.json) |
| Fresh model performance | **Zero fresh Fanar or Qwen trials.** The GPU stayed off. The first live check is one ES2 and one ET6 Fanar case under the corrected configuration. A model score change requires fresh inference. |

## Reproduce locally

From the interrupted study directory in this workspace, these commands use the installed local environments. No model server is needed.

```sh
fanar-fix/.venv/bin/python fanar-fix/replay.py
fanar-fix/.venv/bin/python fanar-fix/check_generation_mask.py
bundle/benchmark/.venv/bin/python fanar-fix/check_native.py
bundle/benchmark/.venv/bin/python fanar-fix/check_launch.py
bundle/benchmark/.venv/bin/python fanar-fix/run_corrected.py
```

The last command prints the two-case plan. Adding `--models both --population all` prints the original 200 model–case assignments. For a future live run, the staged server files are in [serving](serving/). Use the new server's qualification file and an empty output path with `--qualification /path/to/qualified.json --run /path/to/new-output`. The corrected launcher uses the original native datasets, model revisions, prompt, budgets and grading. The prior study directory remains closed to inference.
