# Current benchmark

[benchmark.current.json](../benchmark.current.json) is the authoritative entry for **330 Arabic agent workflows**.
See [the agent guide](AGENT_BENCHMARK.md) for scope, source fidelity, grading, fair aggregation, inspection and commands.

The active families are HC1 100, HC2 100, HC3 100 and ETW 30. No conversation-only
case enters agent scores. ES2/ET6's 200 cases remain separate
[diagnostics](../configs/diagnostics/conversation/ar.json). Every original sample,
English source/reference, translation and previous result remains preserved.

The 530-case mixed revision is preserved in
[its registry](../configs/archive/capabilities530/benchmark.current.json) and
[inspection](../runs/capability-implementation-20261104/inspection/INDEX.html).
Its previous main guide is [archived](archive/2026-11-04-agent-focus/docs/BENCHMARK.md).
Karnib's native work and candidates retain their existing contracts and scope.

```sh
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-agent-positive
uv run python scripts/sarj.py run --control negative --output runs/my-agent-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-agent-smoke
```

Controls are engineering evidence, not benchmark samples or model scores. API
credentials stay outside files; no local LLM is required. Human validation remains
pending. Source caches follow [preparation](guides/cloning.md).
