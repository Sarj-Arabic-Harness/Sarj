# Integration helper

Wires this release into a [tau²-bench](https://github.com/sierra-research/tau2-bench)
checkout so Stage 3 runs end to end.

## Install

```bash
git clone https://github.com/sierra-research/tau2-bench.git
cd tau2-bench
python3 -m pip install -e . "websockets>=13" python-docx python-pptx openpyxl

python3 /path/to/TeachArena/integration/install.py --tau2 .            # show plan
python3 /path/to/TeachArena/integration/install.py --tau2 . --execute
```

The installer copies `runtime/`, `evaluator/` and the data files into place, registers
the `edu_agent` domain, and adds the enum members and task-model fields the released
code uses. It is idempotent; every edit to a tau² file is marked `# TEACHARENA`.

Check an existing install:

```bash
python3 /path/to/TeachArena/integration/install.py --tau2 . --verify
```

Expected: 16 RewardType members, `edu_agent registered: True`, 137 tasks, 53 tools.

## Run

```bash
export EDU_CANVAS_MODE=mock
export EDU_SEARCH_MODE=live          # required for 9 search-dependent tasks
export OPENAI_API_KEY=...            # your provider key
export OPENAI_BASE_URL=...           # omit for api.openai.com

python -m tau2.cli run --domain edu_agent --agent llm_agent \
  --agent-llm openai/<model> --agent-llm-args '{"temperature":0.0}' \
  --user-llm  openai/<model> --user-llm-args  '{"temperature":0.0}' \
  --max-concurrency 1 --max-steps 60 --save-to my_run --task-ids AD-02
```

Results land in `data/simulations/my_run/results.json`, with a per-component
`reward_breakdown` (ENV_ASSERTION, NL_ASSERTION, GOAL_STATE, CONTENT_QUALITY, PROCESS).

## Notes

- **Model names take a LiteLLM provider prefix** (`openai/…`, `gemini/…`,
  `anthropic/…`). A bare name fails with `LLM Provider NOT provided`.
- **`EDU_CANVAS_MODE=mock`** is the reported configuration; without it the tools look
  for an HTTP backend.
- **Search-dependent tasks:** the current release does not include the offline search
  snapshots/source pack expected by snapshot mode. Set `EDU_SEARCH_MODE=live` for the
  nine tasks that call `search_papers` or `web_search`; those results require network
  access and are not deterministic, consistent with `REPRODUCTION_STAGE3.md`.
- **Custom data directory:** if you set `TAU2_DATA_DIR`, use an absolute path and keep
  the same value exported for installation, verification, and every benchmark run.
- **Artifact isolation:** use `--max-concurrency 1` for score-safe runs. The released
  office tools use shared workspace directories; for a full-corpus run, point
  `EDU_DOCS_WORKSPACE`, `EDU_SLIDES_WORKSPACE`, `EDU_EXCEL_WORKSPACE`, and
  `EDU_CODE_WORKSPACE` to fresh, empty directories so another run's files cannot be
  mistaken for current artifacts.
- **Reasoning/thinking modes**: if your provider requires reasoning content to be
  echoed back, disable it, e.g.
  `--agent-llm-args '{"temperature":0.0,"extra_body":{"thinking":{"type":"disabled"}}}'`.
- **Self-hosted models**: the serving runtime must parse tool calls into structured
  `tool_calls` (e.g. vLLM `--enable-auto-tool-choice --tool-call-parser <name>`,
  SGLang `--tool-call-parser <name>`). Without it the model's tool calls arrive as
  plain text, nothing executes, and every reward is 0.
- **`Optional[...]` tool parameters** emit `anyOf` with no top-level `type`. Gemini
  rejects such a request outright; the installer's schema handling collapses these to
  their non-null branch.
- The evaluator selects its `EvaluationType` from each task's `reward_basis`.
  Half-duplex only — a full-duplex run is refused rather than scored.
- **Dependency note:** current upstream tau² imports `websockets` from its core module
  path but does not list it in the base dependency set. TeachArena's document, slide,
  and spreadsheet tasks also require `python-docx`, `python-pptx`, and `openpyxl`.
  The install command above adds all four explicitly.
