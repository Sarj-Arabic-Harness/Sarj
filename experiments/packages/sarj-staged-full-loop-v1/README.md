# Sarj: Qwen3-8B on all ten pilot tasks

This package combines the tested tool calls, execution, observations, user interaction, consent, writes, scheduled corrections and timeout recovery into one autonomous loop. It runs the ten original reviewed task definitions: five Islamic services and five commercial customer support tasks.

It is prepared for the existing Colab A100 40GB environment: Python 3.11, vLLM 0.11.0, PyTorch 2.8.0+cu128, Transformers 4.57.1 and jsonschema 4.25.1. No installation or repository checkout is needed.

## Notebook sequence

1. Upload and verify this ZIP. Load `colab_qwen3_setup.py` and `colab_runner.py` with `exec(..., globals())`, setting `SARJ_FULL_DIR` to the extracted folder. Run `check_full_loop_package()` and `prepare_qwen3()`.
2. Run `start_qwen3()`, then `SARJ_QWEN_SMOKE_DIR = smoke_qwen3()`.
3. Run `run_all_ten()`. It performs all-ten offline preflight before the live batch. `OPENAI_API_KEY` is read from Colab Secrets or a hidden prompt for the existing lightweight user interpreter.
4. Download `SARJ_QWEN_RESULTS_ZIP` before disconnecting Colab.

The download cell stops only a verified recorded ALLaM server and its descendants. It checks that port 8000 and GPU memory are released before downloading or starting Qwen. Earlier models and result files are preserved. An unrecognized running process causes setup to stop rather than killing it.

## Model and protocol

- Model: `Qwen/Qwen3-8B`, revision `b968826d9c46dd6066d109eabc6255188de91218`.
- BF16 original weights, no quantization; context served at 16,384 tokens; one sequence.
- Native Qwen template, `enable_thinking=False`; temperature 0.7, top_p 0.8, top_k 20, seed 0.
- Per-call output allowance: 512 tokens. Context is checked before every request.
- Generic JSON grammar allows `tool_call`, `ask_user`, `assistant_message` and `final`. It constrains the envelope only, leaving tool names, arguments and decisions to the model.
- One autonomous trial per task. No automatic retries, JSON repairs, history truncation, reference-action forcing or hidden answer hints.
- The existing pinned user interpreter is unchanged. Its role is to interpret questions and consent proposals; the original controller supplies fixed facts and reviewed replies.

The original task limits, requests, policies, tool schemas, starting data, private facts and checks are unchanged. The original runtime owns the simulated state, tool behavior, events and consent evidence. No service request reaches a shrine, shop, payment processor or government agency.

## Files and connections

```text
stage11/
  colab_qwen3_setup.py      # Verified ALLaM stop, pinned download, Qwen start, smoke test
  colab_runner.py           # Offline checks, all-ten run and results export
  run_batch.py              # Runs each original task once, in a separate process
  run_transaction.py        # Per-task preflight, model setup and original evaluator
  transaction_loop.py       # Model -> action -> tool/user feedback -> model
  combined_protocol.py     # Public request, policy, tool schemas and ordered feedback
  transaction_session.py   # Original runtime and recorded fixed-reply interpreter
  transport_stage1.py       # Exact local model request and response recording
  recording_transport.py   # Exact interpreter API recording without credentials
  validate.py              # Strict action parsing
  snapshot/
    domains/               # Original tasks, databases, policy, tools and fixtures
    runtime/               # Original environment, user controllers, events and limits
    evaluation/            # Original task checks and review handling
  tests/                   # Offline serving/interpreter fixtures, not model scores
  context-audit.json        # Real tokenizer counts for 20 authored software paths
  PROVENANCE.json           # Frozen sources, origins and hashes
  MANIFEST.json             # Hashes of this exact package
```

The snapshot is byte-identical to the previous Stage8 package, including its explicitly recorded interpreter transport hook. It retains source provenance from repository commit `b85315bc57a95a4ced88361a273cccbf50b512c8`. The new adapter enables all ten original tasks, both user-controller families and ordered multi-message events.

## Records and evaluation

Every model step saves its actual request, exact rendered prompt and token IDs, raw server response, parsed action, input delivery evidence, and state before/after. The run saves all public assistant messages, tool results, delivered user replies, private interpreter requests/responses, canonical runtime trace, state commits and final answer. Agent and interpreter tokens/timing are separate. Local GPU cost remains unmeasured.

The original deterministic evaluator runs after each eligible trial. It checks outcomes and applicable constraints such as consent, protected records, authorized access, source observation, changed intent and recovery without duplicate commits. Infrastructure, context or recording faults remain unscored and separately identified. A normal final answer does not establish success.

Semantic and quality checks remain pending for review of the entire user-visible conversation, including intermediate assistant messages. No human approval is fabricated. Utility, Quality, Efficiency and Safety evidence is retained; robustness across dialects requires subsequent matched runs. This first batch is one run of each original Arabic task, not a dialect comparison.

The batch continues to the next task after a model/task failure and saves each termination. A ZIP is produced even when the batch contains failures. Do not interpret the batch process exit code as an overall benchmark success rate.

## Validation scope

Offline tests cover the ten authored main paths and ten valid alternatives, consent failures, ordered corrections, unknown-commit recovery, recording and failure separation. The real pinned Qwen tokenizer fits all 20 authored paths within 16K, including the 512-token reserve. Their largest input is 4,273 tokens. These are software fixtures; real Qwen trajectories and live API integration still need the Colab run.

Official model details: [Qwen3-8B model card](https://huggingface.co/Qwen/Qwen3-8B). The supplied settings use the author's nonthinking sampling recommendation. This is a development adapter configuration, recorded separately from the frozen task definition.
