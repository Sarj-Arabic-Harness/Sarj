# Sarj: ALLaM 7B with the combined all-ten runner

This is a new deployment package for the same ten reviewed pilot tasks and the same combined interaction loop used in the Qwen run. It runs one autonomous trial per task: five Islamic services and five commercial customer-support tasks. Qwen records and the previous package remain unchanged.

## Notebook sequence

Use the existing Colab A100 40GB runtime, Python 3.11 environment, vLLM 0.11.0, torch 2.8.0+cu128, Transformers 4.57.1 and jsonschema 4.25.1. No installation or repository checkout is needed.

1. Upload and verify the package. Load `colab_allam_setup.py` and `colab_runner.py`, set `SARJ_FULL_DIR`, and run `check_full_loop_package()` then `prepare_allam()`.
2. Run `start_allam()` and `SARJ_ALLAM_SMOKE_DIR = smoke_allam()`.
3. Run `SARJ_LAST_BATCH_ROOT = run_all_ten()`. All ten receive offline preflight before live task calls. The existing fixed-reply interpreter reads `OPENAI_API_KEY` from Colab Secrets or a hidden prompt.
4. Download `SARJ_ALLAM_RESULTS_ZIP` before disconnecting.

The preparation cell verifies saved process identities before stopping the previous Qwen/ALLaM server and its workers. It verifies GPU release and a free port 8000. It leaves unrelated processes, previous runs and cached model files untouched. Previously downloaded ALLaM files are reused at the exact pinned revision; missing files are downloaded.

## Model settings and comparison

- Model: `humain-ai/ALLaM-7B-Instruct-preview`.
- Exact revision: `a28dd1e67420cde72d3629c8633a974cf7d9c366`.
- Original BF16 weights, no quantization; one sequence; native context limit 4,096 tokens.
- Native ALLaM chat template, with no Qwen thinking flags.
- Temperature 0.7, top_p 0.8, top_k 20, seed 0; 512 output tokens per request.
- Sampling and output budget match the recent Qwen run. This differs from the greedy decoding used in earlier staged ALLaM probes, and must be identified as a new configuration.
- Same generic JSON grammar for `tool_call`, `ask_user`, `assistant_message` and `final`. Tool names, arguments and decisions are not forced.
- One trial per task, no automatic retries, JSON repairs, history truncation or extra answer hints.

## What remains unchanged

The 111 frozen snapshot files are byte-identical to the Qwen package: tasks, policies, starting databases, tools, private user facts, consent rules, events, limits and evaluation checks. The core `transaction_loop.py`, `combined_protocol.py`, `transaction_session.py` and raw request/response transports are also unchanged. The CLI, notebook helpers and report labels select ALLaM and its context limit. Source provenance is retained in `PROVENANCE.json`.

The original runtime owns tool execution, local state changes, consent evidence and timeout recovery. Service actions remain simulated. The existing OpenAI interpreter only interprets questions/proposals; the reviewed user controller supplies the facts and replies.

## Context and evaluation

An offline check with the cached ALLaM tokenizer found all ten starting prompts fit within 4,096 tokens with the fixed 512-token output reserve. The largest initial prompt is 3,193 tokens, leaving 391 for history. See `context-audit.json`. This does not establish that full autonomous conversations fit.

Before each model call the runner checks the entire unchanged history and output reserve. On overflow it saves the prompt and context details, sends no request, preserves prior evidence and reports `context_limit_unscored`. The batch continues with the next task. Output truncation is separately labelled `output_limit_unscored`. The original evaluator's infrastructure-error status remains for compatibility; neither capacity stop counts as an established behavioral task failure.

Every model call records exact inputs, rendered tokens, original output, parsed actions, delivered observations/user replies and state changes. User-interpreter inputs/outputs and usage are recorded separately without credentials. Initial preflight records contain public messages, token IDs and fit checks. The results export includes source hashes and all run records, even after a failed batch.

Eligible runs use the original deterministic checks. Semantic and Quality checks remain pending review; no human approval is fabricated. Final answers do not alone establish success. Matched dialect runs are needed to measure Robustness; this batch runs the ten original Arabic tasks once.

## Files

```text
allam_full_loop/
  colab_allam_setup.py       # Verified previous-server stop, pinned model, native template, smoke
  colab_runner.py            # Software tests, all-ten preflight/run, results ZIP
  run_transaction.py         # Exact ALLaM profile and original evaluation
  run_batch.py               # Sequential task trials and explicit capacity-stop labels
  transaction_loop.py        # Unchanged action/observation/user interaction loop
  combined_protocol.py       # Unchanged public instructions and JSON-action grammar
  transaction_session.py     # Original controllers and recorded interpreter
  snapshot/                  # Original tasks, tools, data, simulator and evaluator
  tests/                     # Offline software fixtures; never model scores
  context-audit.json         # ALLaM initial-prompt tokenizer check
  PROVENANCE.json            # Frozen source provenance
  MANIFEST.json              # Exact package hashes
```

## Validation scope

Offline tests cover all ten authored main paths and ten alternatives using synthetic model/interpretation output against the real frozen runtime. Additional checks cover process ownership, credential redaction, exact deployment identity, native ALLaM template settings, the 4K input/output boundary, later history overflow, recording and unscored failure separation. Live loading, smoke testing and autonomous model outcomes still require execution in Colab.
