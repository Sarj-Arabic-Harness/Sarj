# Current benchmark

[benchmark.current.json](../benchmark.current.json) selects the original **500 Arabic cases as agent workflows**, 100 each for ES2, ET6, HC1, HC2 and HC3.

[Start with the agent guide](AGENT_BENCHMARK.md). [Education workflow details](EDUCATION_WORKFLOWS.md) distinguish reused source content from Sarj environments and grading. The original 200 education conversations are preserved versions of active cases, not excluded underlying cases. The extra 30 S2 LMS cases remain supplementary.

All English material, Arabic translations, previous results and Karnib's work remain intact. Human translation, task validity, simulator and semantic approvals remain pending. Engineering controls establish software behavior, not model success or pedagogical validity.

```sh
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-agent500-positive
uv run python scripts/sarj.py run --control negative --output runs/my-agent500-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-agent500-smoke
```

Keep credentials outside files and follow [data preparation](guides/cloning.md). Historical configurations stay explicit and never silently change the default.
