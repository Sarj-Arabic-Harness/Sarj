# Run the 500-task Arabic Sarj study

Each model attempts the same 500 Arabic tasks, with 100 each in education, healthcare, Islamic services, commercial support and government. The nine-model study produces 4,500 trials. The [task configuration](ar.json) fixes the task IDs and run conditions. The [model roster](models.json) identifies the five AWS models and four models served on GPUs.

## Install from a fresh checkout

Run these commands from the repository root on Linux or macOS, using Python 3.11+ and `uv`. Use an authenticated GitHub CLI account with access to the project's private data release.

```sh
uv sync --locked --extra government
.venv/bin/python scripts/setup_agent500.py --github-release
.venv/bin/python -m playwright install chromium
.venv/bin/python scripts/full500.py check
```

If you already have the authorized data bundle, use `scripts/setup_agent500.py --bundle /path/to/sarj-agent500-ar-data-v1.tar.gz` in place of `--github-release`. The setup script verifies the archive and file digests before installing the education and healthcare fixtures. The repository supplies the Islamic, commercial and government task packages. On Linux, Playwright's `install --with-deps chromium` option also installs browser system dependencies. To use an existing Chromium installation, set `SARJ_CHROMIUM_PATH` to its executable. [Data setup](../../../docs/DOMAIN_BENCHMARK.md) · [Government browser requirements](../../../docs/GOVERNMENT_BENCHMARK.md)

`check` makes zero generation requests. It should report 100 tasks per domain and a passing browser check. Six government tasks use a real Chromium process to render retained pages. Run this check on the machine that will execute the benchmark.

## Connect the nine models

| Inference service | Models under evaluation |
| --- | --- |
| Amazon Bedrock | OpenAI GPT-6.1 Sol, OpenAI GPT-6 Luna, Anthropic Claude Sonnet 5.5, xAI Grok 4.7, Moonshot Kimi K3.1 Pro Highspeed |
| GPU endpoints running vLLM | Jais 3 32B, K2 Horizon 7B, Fanar-2-27B-Instruct, Qwen3.8-27B |

Every full-study run uses **GPT-5.6 Luna on Amazon Bedrock** (`bedrock/us.openai.gpt-5.6-luna`) as the conversational user in education, healthcare, Islamic services and commercial support. Government tasks use scripted user events.

**GPU runs also require Bedrock access on the machine running the Sarj runner.** The runner sends agent requests to the model's vLLM endpoint and simulated-user requests to Bedrock. Set `AWS_BEARER_TOKEN_BEDROCK` to your Bedrock API key or use AWS credentials with permission to invoke the simulator's US inference profile. Set `AWS_DEFAULT_REGION` to a supported source region such as `us-east-1`. When evaluating a Bedrock agent, those credentials also need access to that agent's profile.

Supply these settings through the environment or a repository-local `.env`. To use a different env file, set `SARJ_ENV_FILE` to its path.

Start a tool-capable vLLM server for each GPU model, with its chat template and tool-call parser enabled as required by that model. Set the following variables to the respective OpenAI-compatible server URLs, including `/v1`. A model name served by vLLM must match the roster ID after the `vllm/` prefix. For deployment-specific aliases, copy `models.json` into `runs/models.local.json`, edit that copy, and pass its path to `--roster`.

| GPU model | Endpoint variable |
|---|---|
| Jais 3 32B | `SARJ_JAIS_BASE_URL` |
| K2 Horizon 7B | `SARJ_K2_BASE_URL` |
| Fanar-2-27B-Instruct | `SARJ_FANAR_BASE_URL` |
| Qwen3.8-27B | `SARJ_QWEN_BASE_URL` |

## Test endpoints and launch

```sh
roster=configs/benchmark/full500/models.json
.venv/bin/python scripts/full500.py check --roster "$roster"
.venv/bin/python scripts/full500.py smoke --roster "$roster" --output runs/endpoint-smoke
.venv/bin/python scripts/full500.py run --roster "$roster" --output runs/study500
```

`check --roster` initializes the adapters. `smoke` makes live requests for five fixed tasks per model, one per domain. Inspect the saved tool results, user replies, provider errors and browser task before starting `run`. The full study launches one process per model concurrently, each running its 500 tasks sequentially. Smoke results stay separate and those five tasks run again during the full study. For one model, use `--model provider/model` instead of `--roster`; a GPU endpoint also takes `--base-url`.

Each model gets its own output directory. Add `--resume` with the same settings and output root to continue. An interrupted attempt retains its evidence, including the possibility of a committed write.

## Run conditions and results

The assistant uses Arabic controller instructions, native tool calls and a 16,000-token output ceiling. Provider sampling defaults apply. In the four interactive domains, the simulator's reply reaches the assistant as a user message. Government uses authored user events and Arabic tool descriptions. Other domain tools retain their source languages.

The runner saves per-call requests and responses, trial records, evaluations, and OpenTelemetry spans. `summary.json` distinguishes pending semantic reviews and infrastructure interruptions. The saved reference controls from setup completed 494 tasks. Six government controls were interrupted by Chromium startup restrictions in the verification environment. These are execution checks; model accuracy comes from the live trials and their subsequent review.

## Reviewing an archived trial offline

Use the same installed source data and Chromium required for the full run. Set
`record` to the archived attempt's `record.json` and `review_dir` to a new
directory outside that attempt. Run these commands from the repository root.

```sh
.venv/bin/python scripts/sarj.py review-template --config configs/benchmark/full500/ar.json \
  --record "$record" --output "$review_dir/form.json"
# Reviewers complete the form against the original task, trace and saved artifacts.
.venv/bin/python scripts/sarj.py grade --config configs/benchmark/full500/ar.json \
  --record "$record" --reviews "$review_dir/form.json" --output "$review_dir/evaluation.json"
```

For older archives, generate a fresh form from the original record. Forms are
bound to a specific run. The grading command replays its checks offline and
records the grading-code provenance separately. Keep each reviewed evaluation
alongside its submitted form. Original attempt summaries remain historical.

- **Education and healthcare** use two independent, identified reviewers. Each submits decisions in the form's `reviews` array. Cite zero-based indexes in the top-level `trace`. For a consent decision, cite the approval exchange itself and judge whether its text authorized the specific action. One vote or conflicting votes keep a check pending. Educational truthfulness uses the existing evidence-fidelity rubric.
- **Conversational Islamic and commercial services** use the native identified-human rubric. Fill `reviewer`, cite sequence numbers in the named native trace, and complete the applicable ratings. Judgments about disclosure or consent must cite a delivered user reply. Quality uses the original 0–2 scale per criterion. A fidelity judgment supplies the truthfulness check. Blank ratings remain pending. Mechanical failures stay binding.
- **Government services** use the existing government review form, evidence rules and artifact checks.

Report confirmed passes, failures, pending reviews and unscored trials separately. A reviewer cannot resolve an infrastructure interruption.

For a model-level report, place completed forms for that model in a separate
directory, each named `<run_id>.json` using the final attempt's `record.json`.
Use `grade-run` to validate and apply all submissions in that directory at once.

```sh
.venv/bin/python scripts/sarj.py grade-run --config configs/benchmark/full500/ar.json \
  --experiment "$model_run_dir" --submissions "$completed_forms" --output "$review_dir/summary.json"
```

Omit `--submissions` to report the original outcomes. The report counts each
logical trial once, preserves infrastructure exclusions, and includes the
reviewed evaluations and submission digests. It reports the pass rate among
scored trials only after the last pending review is resolved.
